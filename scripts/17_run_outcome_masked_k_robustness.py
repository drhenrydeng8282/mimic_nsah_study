#!/usr/bin/env python3
"""Run an outcome-masked K=2-5 structural robustness reassessment.

The BigQuery read is restricted to subject_id and the eight frozen clustering
features. Patient-level rows remain in memory and are never printed or written.
Only aggregate diagnostics are eligible for persistence.
"""

from __future__ import annotations

import argparse
import hashlib
import platform
import sys
from collections.abc import Mapping, Sequence
from pathlib import Path

import numpy as np
import pandas as pd
import sklearn
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    adjusted_rand_score,
    calinski_harabasz_score,
    davies_bouldin_score,
    silhouette_score,
)
from sklearn.preprocessing import StandardScaler

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from scripts.phenotype_stability import (
    align_labels_to_reference,
    run_grouped_pipeline_bootstrap,
)


PLAN_PATH = REPOSITORY_ROOT / "reproducibility" / "k-robustness-outcome-masked-plan.md"
DEFAULT_PROJECT = "mimic-study-505103"
DEFAULT_DATASET = "non_traumatic_sah_study"
DEFAULT_INPUT_TABLE = f"{DEFAULT_PROJECT}.{DEFAULT_DATASET}.physiology_features_48h"
COHORT_PREDICATE = "eligible_primary_analysis = 1"
SUBJECT_COLUMN = "subject_id"
FEATURES = (
    "hb_min_48h_all",
    "gcs_motor_min_48h",
    "map_min_48h",
    "shock_index_max_48h",
    "spo2_min_48h",
    "creatinine_max_48h",
    "inr_max_48h",
    "platelet_min_48h",
)
LOG_FEATURES = ("creatinine_max_48h", "inr_max_48h")
SEVERITY_DIRECTIONS: Mapping[str, int] = {
    "hb_min_48h_all": -1,
    "gcs_motor_min_48h": -1,
    "map_min_48h": -1,
    "shock_index_max_48h": 1,
    "spo2_min_48h": -1,
    "creatinine_max_48h": 1,
    "inr_max_48h": 1,
    "platelet_min_48h": -1,
}
CANDIDATE_K = (2, 3, 4, 5)
REFERENCE_SEED = 42
PCA_COMPONENTS = 3
DEFAULT_BOOTSTRAP_ITERATIONS = 200
DEFAULT_SEED_REPEATS = 100
MIN_CLUSTER_FRACTION = 0.05
ARI_THRESHOLD = 0.70
JACCARD_THRESHOLD = 0.75
FORBIDDEN_INPUT_TERMS = (
    "mortality",
    "death",
    "los",
    "anemia",
    "transfusion",
    "rbc",
    "sofa",
    "saps",
    "oasis",
    "lods",
    "apache",
    "treatment",
    "procedure",
    "aneurysm",
)
OUTPUT_TABLE_SUFFIXES = {
    "metrics": "phenotype_k_robustness_metrics",
    "overall_stability": "phenotype_k_robustness_overall_stability",
    "cluster_stability": "phenotype_k_robustness_cluster_stability",
    "multiseed": "phenotype_k_robustness_multiseed",
    "assignment_margin": "phenotype_k_robustness_assignment_margin",
    "centers": "phenotype_k_robustness_centers",
    "metadata": "phenotype_k_robustness_metadata",
}
DISCLOSURE_COUNT_COLUMNS = ("n", "subjects_n", "min_cluster_n", "min_cluster_n_min")
MIN_PUBLIC_CELL_N = 10


def sha256_path(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_table_id(table_id: str) -> str:
    parts = table_id.split(".")
    if len(parts) != 3 or any(not part.replace("-", "_").replace("_", "").isalnum() for part in parts):
        raise ValueError("BigQuery table ID must be project.dataset.table.")
    return table_id


def build_outcome_masked_query(table_id: str) -> str:
    table_id = validate_table_id(table_id)
    selected_columns = ",\n      ".join((SUBJECT_COLUMN, *FEATURES))
    query = f"""
    SELECT
      {selected_columns}
    FROM `{table_id}`
    WHERE {COHORT_PREDICATE}
    """
    validate_query_boundary(query)
    return query


def validate_query_boundary(query: str) -> None:
    lowered = query.lower()
    for term in FORBIDDEN_INPUT_TERMS:
        if term in lowered:
            raise ValueError(f"Outcome-masked query contains prohibited term: {term}")
    if "select *" in lowered:
        raise ValueError("Outcome-masked query must never use SELECT *.")


def validate_frame_boundary(frame: pd.DataFrame) -> None:
    expected = {SUBJECT_COLUMN, *FEATURES}
    observed = set(frame.columns)
    if observed != expected:
        unexpected = sorted(observed - expected)
        missing = sorted(expected - observed)
        raise ValueError(
            f"Outcome-masked frame boundary failed; unexpected={unexpected}, missing={missing}"
        )
    for column in frame.columns:
        lowered = column.lower()
        if any(term in lowered for term in FORBIDDEN_INPUT_TERMS):
            raise ValueError(f"Outcome-masked frame contains prohibited column: {column}")
    if frame.empty:
        raise ValueError("Outcome-masked analysis frame is empty.")
    if frame[SUBJECT_COLUMN].isna().any():
        raise ValueError("subject_id must be complete for grouped resampling.")


def validate_aggregate_disclosure(outputs: Mapping[str, pd.DataFrame]) -> None:
    """Fail closed if an aggregate table would disclose a nonzero cell below 10."""
    for output_name, frame in outputs.items():
        if SUBJECT_COLUMN in frame.columns:
            raise ValueError(f"Patient identifier found in aggregate output: {output_name}")
        for column in DISCLOSURE_COUNT_COLUMNS:
            if column not in frame.columns:
                continue
            values = pd.to_numeric(frame[column], errors="coerce")
            unsafe = values.notna() & values.gt(0) & values.lt(MIN_PUBLIC_CELL_N)
            if unsafe.any():
                raise ValueError(
                    f"Aggregate disclosure gate failed for {output_name}.{column}: "
                    f"nonzero count below {MIN_PUBLIC_CELL_N}."
                )


def transform_features(frame: pd.DataFrame) -> pd.DataFrame:
    transformed = frame[list(FEATURES)].apply(pd.to_numeric, errors="coerce").copy()
    for feature in LOG_FEATURES:
        transformed[feature] = np.log1p(transformed[feature].clip(lower=0))
    return transformed


def fit_preprocessing(
    frame: pd.DataFrame,
) -> tuple[np.ndarray, np.ndarray, SimpleImputer, StandardScaler, PCA]:
    transformed = transform_features(frame)
    imputer = SimpleImputer(strategy="median")
    scaler = StandardScaler()
    imputed = imputer.fit_transform(transformed)
    scaled = scaler.fit_transform(imputed)
    projector = PCA(n_components=PCA_COMPONENTS, random_state=REFERENCE_SEED)
    pc_scores = projector.fit_transform(scaled)
    return scaled, pc_scores, imputer, scaler, projector


def order_labels_by_severity(
    scaled_features: np.ndarray,
    raw_labels: np.ndarray,
    features: Sequence[str] = FEATURES,
) -> tuple[np.ndarray, dict[int, int], pd.DataFrame]:
    directions = np.array([SEVERITY_DIRECTIONS[feature] for feature in features])
    raw_clusters = sorted(int(label) for label in np.unique(raw_labels))
    centers = np.vstack(
        [scaled_features[raw_labels == raw_label].mean(axis=0) for raw_label in raw_clusters]
    )
    severity_scores = centers @ directions
    ordered_raw = [
        raw_label
        for raw_label, _score in sorted(
            zip(raw_clusters, severity_scores, strict=True),
            key=lambda item: item[1],
        )
    ]
    label_map = {raw_label: rank for rank, raw_label in enumerate(ordered_raw, start=1)}
    ordered = np.array([label_map[int(label)] for label in raw_labels], dtype=int)
    centers_frame = pd.DataFrame(centers, columns=features)
    centers_frame.insert(0, "raw_cluster", raw_clusters)
    centers_frame["severity_score"] = severity_scores
    centers_frame["phenotype"] = centers_frame["raw_cluster"].map(label_map)
    return ordered, label_map, centers_frame.sort_values("phenotype").reset_index(drop=True)


def summarize_bootstrap(
    bootstrap: pd.DataFrame,
    *,
    k: int,
    total_n: int,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    overall = pd.DataFrame(
        [
            {
                "k": k,
                "bootstrap_iterations": int(len(bootstrap)),
                "ari_mean": float(bootstrap["adjusted_rand_index_vs_primary"].mean()),
                "ari_median": float(bootstrap["adjusted_rand_index_vs_primary"].median()),
                "ari_q1": float(bootstrap["adjusted_rand_index_vs_primary"].quantile(0.25)),
                "ari_q3": float(bootstrap["adjusted_rand_index_vs_primary"].quantile(0.75)),
                "ari_min": float(bootstrap["adjusted_rand_index_vs_primary"].min()),
                "oob_ari_mean": float(
                    bootstrap["oob_adjusted_rand_index_vs_primary"].mean()
                ),
                "same_aligned_label_rate_mean": float(
                    bootstrap["same_aligned_label_rate"].mean()
                ),
                "same_ordered_label_rate_mean": float(
                    bootstrap["same_ordered_label_rate"].mean()
                ),
                "min_cluster_n_median": float(bootstrap["min_cluster_n"].median()),
                "min_cluster_n_min": int(bootstrap["min_cluster_n"].min()),
                "min_cluster_fraction_median": float(
                    bootstrap["min_cluster_n"].median() / total_n
                ),
                "meets_median_ari_threshold": bool(
                    bootstrap["adjusted_rand_index_vs_primary"].median() >= ARI_THRESHOLD
                ),
            }
        ]
    )
    cluster_rows = []
    for phenotype in range(1, k + 1):
        values = bootstrap[f"cluster_jaccard_p{phenotype}"]
        cluster_rows.append(
            {
                "k": k,
                "phenotype": phenotype,
                "jaccard_mean": float(values.mean()),
                "jaccard_median": float(values.median()),
                "jaccard_q1": float(values.quantile(0.25)),
                "jaccard_q3": float(values.quantile(0.75)),
                "jaccard_min": float(values.min()),
                "meets_median_jaccard_threshold": bool(
                    values.median() >= JACCARD_THRESHOLD
                ),
            }
        )
    return overall, pd.DataFrame(cluster_rows)


def summarize_assignment_margins(
    *,
    k: int,
    ordered_labels: np.ndarray,
    model: KMeans,
    pc_scores: np.ndarray,
) -> pd.DataFrame:
    distances = model.transform(pc_scores)
    sorted_distances = np.sort(distances, axis=1)
    margins = sorted_distances[:, 1] - sorted_distances[:, 0]
    rows = []
    for phenotype in (0, *range(1, k + 1)):
        mask = np.ones(len(margins), dtype=bool) if phenotype == 0 else ordered_labels == phenotype
        values = margins[mask]
        rows.append(
            {
                "k": k,
                "phenotype": phenotype,
                "scope": "overall" if phenotype == 0 else "phenotype",
                "n": int(mask.sum()),
                "margin_median": float(np.median(values)),
                "margin_q1": float(np.quantile(values, 0.25)),
                "margin_q3": float(np.quantile(values, 0.75)),
                "low_margin_lt_0_10_fraction": float(np.mean(values < 0.10)),
                "low_margin_lt_0_25_fraction": float(np.mean(values < 0.25)),
            }
        )
    return pd.DataFrame(rows)


def summarize_multiseed(
    *,
    k: int,
    scaled_features: np.ndarray,
    pc_scores: np.ndarray,
    reference_labels: np.ndarray,
    seed_repeats: int,
) -> pd.DataFrame:
    rows = []
    for offset in range(1, seed_repeats + 1):
        seed = REFERENCE_SEED + offset
        model = KMeans(n_clusters=k, random_state=seed, n_init=100).fit(pc_scores)
        ordered, _mapping, _centers = order_labels_by_severity(
            scaled_features,
            model.labels_,
        )
        aligned = align_labels_to_reference(reference_labels, ordered)
        counts = pd.Series(ordered).value_counts()
        rows.append(
            {
                "seed": seed,
                "ari": float(adjusted_rand_score(reference_labels, ordered)),
                "same_aligned_label_rate": float(np.mean(reference_labels == aligned)),
                "same_ordered_label_rate": float(np.mean(reference_labels == ordered)),
                "min_cluster_n": int(counts.min()),
            }
        )
    runs = pd.DataFrame(rows)
    return pd.DataFrame(
        [
            {
                "k": k,
                "seed_repeats": seed_repeats,
                "ari_mean": float(runs["ari"].mean()),
                "ari_min": float(runs["ari"].min()),
                "same_aligned_label_rate_mean": float(
                    runs["same_aligned_label_rate"].mean()
                ),
                "same_aligned_label_rate_min": float(
                    runs["same_aligned_label_rate"].min()
                ),
                "same_ordered_label_rate_mean": float(
                    runs["same_ordered_label_rate"].mean()
                ),
                "min_cluster_n_min": int(runs["min_cluster_n"].min()),
                "material_multiseed_disagreement": bool(runs["ari"].min() < ARI_THRESHOLD),
            }
        ]
    )


def run_reassessment(
    frame: pd.DataFrame,
    *,
    bootstrap_iterations: int,
    seed_repeats: int,
) -> dict[str, pd.DataFrame]:
    validate_frame_boundary(frame)
    scaled, pc_scores, _imputer, _scaler, projector = fit_preprocessing(frame)
    total_n = len(frame)
    subjects_n = int(frame[SUBJECT_COLUMN].nunique())

    metrics_frames = []
    overall_frames = []
    cluster_frames = []
    multiseed_frames = []
    margin_frames = []
    center_frames = []

    for k in CANDIDATE_K:
        if k >= total_n:
            raise ValueError(f"K={k} is not valid for n={total_n}.")
        model = KMeans(n_clusters=k, random_state=REFERENCE_SEED, n_init=100).fit(pc_scores)
        ordered_labels, _label_map, centers = order_labels_by_severity(
            scaled,
            model.labels_,
        )
        counts = pd.Series(ordered_labels).value_counts().sort_index()
        min_cluster_n = int(counts.min())
        min_cluster_fraction = float(min_cluster_n / total_n)
        metrics_frames.append(
            pd.DataFrame(
                [
                    {
                        "k": k,
                        "n": total_n,
                        "subjects_n": subjects_n,
                        "inertia": float(model.inertia_),
                        "silhouette": float(silhouette_score(pc_scores, model.labels_)),
                        "calinski_harabasz": float(
                            calinski_harabasz_score(pc_scores, model.labels_)
                        ),
                        "davies_bouldin": float(
                            davies_bouldin_score(pc_scores, model.labels_)
                        ),
                        "min_cluster_n": min_cluster_n,
                        "min_cluster_fraction": min_cluster_fraction,
                        "passes_min_cluster_fraction": bool(
                            min_cluster_fraction >= MIN_CLUSTER_FRACTION
                        ),
                        "pca_explained_variance_total": float(
                            projector.explained_variance_ratio_.sum()
                        ),
                    }
                ]
            )
        )

        bootstrap = run_grouped_pipeline_bootstrap(
            frame,
            features=FEATURES,
            reference_phenotype=pd.Series(ordered_labels),
            subject_column=SUBJECT_COLUMN,
            k=k,
            random_seed=REFERENCE_SEED,
            n_bootstrap=bootstrap_iterations,
            severity_directions=SEVERITY_DIRECTIONS,
            log_features=LOG_FEATURES,
            pca_components=PCA_COMPONENTS,
            kmeans_n_init=100,
        )
        overall, cluster = summarize_bootstrap(bootstrap, k=k, total_n=total_n)
        overall_frames.append(overall)
        cluster_frames.append(cluster)
        multiseed_frames.append(
            summarize_multiseed(
                k=k,
                scaled_features=scaled,
                pc_scores=pc_scores,
                reference_labels=ordered_labels,
                seed_repeats=seed_repeats,
            )
        )
        margin_frames.append(
            summarize_assignment_margins(
                k=k,
                ordered_labels=ordered_labels,
                model=model,
                pc_scores=pc_scores,
            )
        )
        centers = centers.drop(columns=["raw_cluster"]).copy()
        centers.insert(0, "k", k)
        centers.insert(
            2,
            "n",
            centers["phenotype"].map({int(label): int(count) for label, count in counts.items()}),
        )
        center_frames.append(centers)

    metrics = pd.concat(metrics_frames, ignore_index=True)
    overall_stability = pd.concat(overall_frames, ignore_index=True)
    cluster_stability = pd.concat(cluster_frames, ignore_index=True)
    multiseed = pd.concat(multiseed_frames, ignore_index=True)
    assignment_margin = pd.concat(margin_frames, ignore_index=True)
    centers = pd.concat(center_frames, ignore_index=True)

    cluster_pass = (
        cluster_stability.groupby("k")["meets_median_jaccard_threshold"].all().rename(
            "all_clusters_meet_jaccard_threshold"
        )
    )
    metrics = metrics.merge(
        overall_stability[["k", "meets_median_ari_threshold"]],
        on="k",
        how="left",
    ).merge(cluster_pass, on="k", how="left")
    metrics["structurally_admissible"] = (
        metrics["passes_min_cluster_fraction"]
        & metrics["meets_median_ari_threshold"]
        & metrics["all_clusters_meet_jaccard_threshold"]
    )

    return {
        "metrics": metrics,
        "overall_stability": overall_stability,
        "cluster_stability": cluster_stability,
        "multiseed": multiseed,
        "assignment_margin": assignment_margin,
        "centers": centers,
    }


def read_bigquery_frame(
    *,
    project: str,
    input_table: str,
    location: str,
    dry_run: bool,
) -> tuple[pd.DataFrame | None, str | None, int | None]:
    try:
        from google.cloud import bigquery
    except ImportError as exc:
        raise RuntimeError(
            "google-cloud-bigquery is required; run in the locked BigQuery environment."
        ) from exc

    client = bigquery.Client(project=project, location=location)
    query = build_outcome_masked_query(input_table)
    if dry_run:
        config = bigquery.QueryJobConfig(dry_run=True, use_query_cache=False)
        job = client.query(query, job_config=config, location=location)
        return None, None, int(job.total_bytes_processed)

    job = client.query(query, location=location)
    frame = job.to_dataframe()
    validate_frame_boundary(frame)
    return frame, str(job.job_id), None


def write_aggregate_tables(
    *,
    project: str,
    dataset: str,
    location: str,
    outputs: Mapping[str, pd.DataFrame],
) -> dict[str, str]:
    try:
        from google.cloud import bigquery
    except ImportError as exc:
        raise RuntimeError(
            "google-cloud-bigquery is required; run in the locked BigQuery environment."
        ) from exc

    validate_aggregate_disclosure(outputs)
    client = bigquery.Client(project=project, location=location)
    job_ids: dict[str, str] = {}
    for name, frame in outputs.items():
        table_id = f"{project}.{dataset}.{OUTPUT_TABLE_SUFFIXES[name]}"
        config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
        job = client.load_table_from_dataframe(frame, table_id, job_config=config)
        job.result()
        job_ids[name] = str(job.job_id)
        print(f"Aggregate write: {table_id}; rows={len(frame)}; job={job.job_id}")
    return job_ids


def build_metadata(
    *,
    input_table: str,
    read_job_id: str,
    bootstrap_iterations: int,
    seed_repeats: int,
) -> pd.DataFrame:
    script_path = Path(__file__).resolve()
    records = {
        "analysis_status": "post_outcome_access_outcome_masked_computational_reassessment",
        "independent_analyst": "false",
        "input_table": input_table,
        "cohort_predicate": COHORT_PREDICATE,
        "allowed_columns": ",".join((SUBJECT_COLUMN, *FEATURES)),
        "read_job_id": read_job_id,
        "plan_sha256": sha256_path(PLAN_PATH),
        "script_sha256": sha256_path(script_path),
        "reference_seed": str(REFERENCE_SEED),
        "bootstrap_iterations_per_k": str(bootstrap_iterations),
        "seed_repeats_per_k": str(seed_repeats),
        "python_version": platform.python_version(),
        "numpy_version": np.__version__,
        "pandas_version": pd.__version__,
        "scikit_learn_version": sklearn.__version__,
    }
    return pd.DataFrame([{"key": key, "value": value} for key, value in records.items()])


def print_aggregate_outputs(outputs: Mapping[str, pd.DataFrame]) -> None:
    """Print only disclosure-checked aggregate results for an auditable no-write run."""
    validate_aggregate_disclosure(outputs)
    for name in (
        "metrics",
        "overall_stability",
        "cluster_stability",
        "multiseed",
        "assignment_margin",
        "centers",
        "metadata",
    ):
        print(f"Aggregate output [{name}]:")
        print(outputs[name].to_string(index=False))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run outcome-masked K=2-5 structural robustness reassessment."
    )
    parser.add_argument("--project", default=DEFAULT_PROJECT)
    parser.add_argument("--dataset", default=DEFAULT_DATASET)
    parser.add_argument("--input-table", default=DEFAULT_INPUT_TABLE)
    parser.add_argument("--location", default="US")
    parser.add_argument("--bootstrap-iterations", type=int, default=DEFAULT_BOOTSTRAP_ITERATIONS)
    parser.add_argument("--seed-repeats", type=int, default=DEFAULT_SEED_REPEATS)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument(
        "--no-write",
        action="store_true",
        help="Run the reassessment without writing aggregate BigQuery tables.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.bootstrap_iterations < 1 or args.seed_repeats < 1:
        raise ValueError("Bootstrap iterations and seed repeats must be positive.")
    if args.project != args.input_table.split(".", 1)[0]:
        raise ValueError("--project must match the project in --input-table.")

    frame, read_job_id, estimated_bytes = read_bigquery_frame(
        project=args.project,
        input_table=args.input_table,
        location=args.location,
        dry_run=args.dry_run,
    )
    if args.dry_run:
        print(f"Outcome-masked BigQuery dry-run passed; estimated_bytes={estimated_bytes}")
        return
    if frame is None or read_job_id is None:
        raise RuntimeError("BigQuery read did not return an analysis frame and job ID.")

    print(
        "Outcome-masked read passed; "
        f"rows={len(frame)}; subjects={frame[SUBJECT_COLUMN].nunique()}; job={read_job_id}"
    )
    outputs = run_reassessment(
        frame,
        bootstrap_iterations=args.bootstrap_iterations,
        seed_repeats=args.seed_repeats,
    )
    metadata = build_metadata(
        input_table=args.input_table,
        read_job_id=read_job_id,
        bootstrap_iterations=args.bootstrap_iterations,
        seed_repeats=args.seed_repeats,
    )
    outputs["metadata"] = metadata

    print_aggregate_outputs(outputs)
    if not args.no_write:
        write_aggregate_tables(
            project=args.project,
            dataset=args.dataset,
            location=args.location,
            outputs=outputs,
        )


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"K robustness reassessment failed: {exc}", file=sys.stderr)
        raise

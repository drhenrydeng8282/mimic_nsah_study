import csv
import hashlib
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
ESM_PATH = ROOT / "dist/electronic_supplementary_material.md"


def read_text(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def test_esm_has_submission_metadata_and_consecutive_supplement_numbering() -> None:
    esm = ESM_PATH.read_text(encoding="utf-8")

    for field in (
        "Journal: Intensive Care Medicine",
        "Authors:",
        "Affiliations:",
        "Corresponding author:",
        "Email:",
    ):
        assert field in esm

    table_numbers = [
        int(number)
        for number in re.findall(r"^### Table S(\d+)\.", esm, flags=re.MULTILINE)
    ]
    figure_numbers = [
        int(number)
        for number in re.findall(r"^\*\*Fig\. S(\d+)\*\*", esm, flags=re.MULTILINE)
    ]
    assert table_numbers == list(range(1, 17))
    assert figure_numbers == list(range(1, 6))
    assert "ESM Table" not in esm
    assert "ESM Fig." not in esm


def test_esm_crosswalk_and_codebook_are_operationally_reproducible() -> None:
    esm = ESM_PATH.read_text(encoding="utf-8")

    for required in (
        "`physionet-data.mimiciv_3_1_derived.gcs`",
        "`physionet-data.mimiciv_3_1_derived.vitalsign`",
        "`physionet-data.mimiciv_3_1_derived.chemistry`",
        "`physionet-data.mimiciv_3_1_derived.complete_blood_count`",
        "`physionet-data.eicu_crd.nursecharting`",
        "`physionet-data.eicu_crd.vitalperiodic`",
        "`physionet-data.eicu_crd.vitalaperiodic`",
        "`physionet-data.eicu_crd.lab`",
        "225795",
        "226368",
        "maximum 15-min",
        "maximum 30-min",
        "not formally harmonized",
        "measurement-count distributions were not retained",
    ):
        assert required in esm


def test_eicu_early_anemia_uses_observed_hemoglobin_denominators() -> None:
    esm = ESM_PATH.read_text(encoding="utf-8")
    figure_script = read_text("scripts/generate_manuscript_figures.py")
    validation_script = read_text("scripts/15_run_eicu_external_validation.py")

    assert (
        "| Early anemia (0-48 h), n/N (%) | 183/828 (22.1%) | "
        "59/527 (11.2%) | 77/220 (35.0%) | 47/81 (58.0%) |"
    ) in esm
    assert "early_anemia_denominator" in figure_script
    assert "early_anemia_denominator" in validation_script


def test_corrected_apache_results_are_version_specific_and_upstream_rule_is_unique() -> None:
    esm = ESM_PATH.read_text(encoding="utf-8")
    english = read_text("dist/manuscript_non_traumatic_sah_phenotypes_cited.md")
    chinese = read_text("dist/manuscript_non_traumatic_sah_phenotypes_cn_cited.md")
    cohort_sql = read_text("14_create_eicu_external_validation_cohort.sql")

    assert "APACHE IVa score, median [IQR]" in esm
    assert "median APACHE IVa score increased" in english
    assert "APACHE IVa 评分中位数" in chinese
    assert "not independent evidence that phenotype boundaries replicated" in esm
    assert "WHERE apacheversion = 'IVa'" in cohort_sql
    assert "PARTITION BY patientunitstayid" in cohort_sql
    assert "ORDER BY apachepatientresultsid DESC" in cohort_sql


def test_statistical_labels_and_sparse_cell_handling_are_not_misleading() -> None:
    esm = ESM_PATH.read_text(encoding="utf-8")

    assert "Unadjusted p-value" not in esm
    assert "Wald P value" in esm
    assert "not adjusted for multiplicity" in esm
    assert "| CRRT, n (%) | 10 (0.8%) | 0 (0%) | <10 | <10 | Not reported |" in esm
    assert "| RBC transfusion (0-48 h), n (%) | 24 (2.02%) | <10 | 13 (3.39%) | <10 | Not reported |" in esm
    assert "sparse expected cell counts" in esm


def test_sensitivity_table_preserves_unfavorable_and_alternative_results() -> None:
    esm = ESM_PATH.read_text(encoding="utf-8")

    for required in (
        "MIMIC 0-24 h log-PCA",
        "MIMIC raw standardized 8-variable K-means",
        "MIMIC total-GCS-only alternative",
        "MIMIC GCS-grade alternative",
        "MIMIC hierarchical clustering comparison",
        "MIMIC GMM/LPA approximation",
        "eICU low-missing frozen assignment",
        "eICU complete-case frozen assignment",
        "eICU de novo K-means structural sensitivity",
        "0.6053",
        "patientunitstayid",
    ):
        assert required in esm


def test_supplementary_figure_captions_define_population_metric_and_direction() -> None:
    esm = ESM_PATH.read_text(encoding="utf-8")

    for required in (
        "Silhouette coefficients",
        "N=1,186 MIMIC ICU stays",
        "higher values indicate",
        "imputation, transformation, scaling, PCA, and K-means were refitted",
        "maximum-overlap label alignment",
        "full-cohort ARI",
        "subset ARI",
        "K=4 failed the minimum-size rule and one cluster-specific Jaccard rule",
        "legacy cross-tabulation is not displayed",
        "creatinine and INR were log1p transformed",
        "PCA loading signs are arbitrary",
    ):
        assert required in esm


def test_esm_hash_is_current_in_public_provenance_register() -> None:
    expected = hashlib.sha256(ESM_PATH.read_bytes()).hexdigest()
    with (ROOT / "reproducibility/artifact-provenance.csv").open(
        encoding="utf-8", newline=""
    ) as handle:
        rows = list(csv.DictReader(handle))
    matching = [
        row
        for row in rows
        if row.get("artifact_path") == "dist/electronic_supplementary_material.md"
    ]
    assert matching
    assert matching[-1]["sha256"] == expected

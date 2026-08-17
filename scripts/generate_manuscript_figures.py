#!/usr/bin/env python3
"""
Generate manuscript figures for the non-traumatic SAH phenotype manuscript.

All analytical values are read from frozen aggregate BigQuery tables. Public
figure annotations suppress non-zero counts below 10.
Output is written to dist/figures/.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

if __package__:
    from .artifact_cli import accept_legacy_date_arg
else:
    from artifact_cli import accept_legacy_date_arg

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import yaml
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyBboxPatch
from PIL import Image


figures_dir = "dist/figures"
flow_data_path = "dist/figures/fig1_cohort_flowchart_data.json"
fig3_data_path = "dist/figures/fig3_outcomes_anemia_data.json"
k_robustness_path = "reproducibility/k-robustness-results.yaml"

P1_COLOR = "#4477AA"
P2_COLOR = "#EE7733"
P3_COLOR = "#AA3377"
P4_COLOR = "#228833"

PHENOTYPES = ["P1\nStable", "P2\nNeuro-circulatory", "P3\nMultisystem"]
COLORS = [P1_COLOR, P2_COLOR, P3_COLOR]
HATCHES = ["///", "\\\\\\", "..."]

MIMIC_FLOW_SQL = """
SELECT step, rows_count, patients, admissions
FROM `mimic-study-505103.non_traumatic_sah_study.cohort_flowchart_counts`
ORDER BY step
"""

EICU_FLOW_SQL = """
SELECT step, unit_stays, patients, definition
FROM `mimic-study-505103.eicu_sah_validation.eicu_cohort_flowchart_counts`
ORDER BY step
"""

SENSITIVITY_ARI_SQL = """
SELECT 1 AS display_order, 'Raw K-means' AS label, MAX(ari_vs_raw_8d_kmeans_reference) AS ari
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_log_pca_kmeans_sensitivity`
UNION ALL
SELECT 2, 'Complete case', MAX(ari_vs_primary_log_pca_subset)
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_log_pca_complete_case_sensitivity`
UNION ALL
SELECT 3, 'Hb-free', MAX(ari_vs_primary_log_pca)
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_hb_free_sensitivity`
UNION ALL
SELECT 4, 'INR-free', MAX(ari_vs_primary_log_pca)
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_inr_free_sensitivity`
UNION ALL
SELECT 5, 'No RBC', MAX(ari_vs_primary_subset)
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_sensitivity_cohort_summary`
WHERE analysis = 'no_rbc_48h'
UNION ALL
SELECT 6, 'ICU LOS >=48 h', MAX(ari_vs_primary_subset)
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_sensitivity_cohort_summary`
WHERE analysis = 'icu_los_ge_48h'
UNION ALL
SELECT 7, '0-24 h', MAX(ari_vs_primary_log_pca)
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_24h_window_sensitivity`
ORDER BY display_order
"""

EICU_OUTCOME_SQL = """
SELECT phenotype, n, hospital_deaths, hospital_mortality_rate,
       icu_deaths, icu_mortality_rate,
       early_anemia_n, early_anemia_denominator, early_anemia_rate,
       any_rbc_transfusion_48h_n, any_rbc_transfusion_48h_rate
FROM `mimic-study-505103.eicu_sah_validation.eicu_external_outcome_summary_by_phenotype`
ORDER BY phenotype
"""

MIMIC_CENTERS_SQL = """
SELECT phenotype, hb_min_48h_all, gcs_motor_min_48h, map_min_48h,
       shock_index_max_48h, spo2_min_48h, creatinine_max_48h,
       inr_max_48h, platelet_min_48h
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_cluster_centers_zscore`
ORDER BY phenotype
"""

MIMIC_OUTCOME_SQL = """
SELECT phenotype, n, hospital_mortality_rate, icu_mortality_rate,
       early_anemia_rate, any_rbc_transfusion_48h_rate
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_outcome_summary`
ORDER BY phenotype
"""

MIMIC_SEVERITY_SQL = """
SELECT validation_score, phenotype, median
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_external_severity_validation`
ORDER BY validation_score, phenotype
"""

PREDICTION_SQL = """
SELECT model, auroc, brier_score
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_prediction_metrics`
"""

K_SELECTION_SQL = """
SELECT analysis, k, silhouette
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_k_selection_metrics`
ORDER BY analysis, k
"""

PCA_LOADINGS_SQL = """
SELECT principal_component, feature, loading, explained_variance_ratio
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_log_pca_kmeans_loadings`
ORDER BY principal_component, feature
"""

FOREST_SQL = """
SELECT 1 AS display_order,
       CASE term WHEN 'C(phenotype)[T.2.0]' THEN 'P2 vs P1' WHEN 'C(phenotype)[T.3.0]' THEN 'P3 vs P1' ELSE 'Early anemia' END AS label,
       odds_ratio, ci_lower, ci_upper
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_regression_models`
WHERE model = 'adjusted_main_effect'
  AND term IN ('C(phenotype)[T.2.0]', 'C(phenotype)[T.3.0]', 'early_anemia_all')
UNION ALL
SELECT 2,
       CASE term WHEN 'C(phenotype)[T.2.0]' THEN 'P2 vs P1 + SOFA' ELSE 'P3 vs P1 + SOFA' END,
       odds_ratio, ci_lower, ci_upper
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_severity_score_adjusted_models`
WHERE model = 'phenotype_plus_sofa' AND term LIKE 'C(phenotype)%'
UNION ALL
SELECT 3,
       CASE term WHEN 'C(phenotype)[T.2.0]' THEN 'P2 vs P1 + SOFA + clinical' ELSE 'P3 vs P1 + SOFA + clinical' END,
       odds_ratio, ci_lower, ci_upper
FROM `mimic-study-505103.non_traumatic_sah_study.phenotype_severity_score_adjusted_models`
WHERE model = 'phenotype_plus_sofa_clinical' AND term LIKE 'C(phenotype)%'
ORDER BY display_order, label
"""

MIMIC_STEP_LABELS = {
    "01_source_sah_admissions": "SAH-coded hospital admissions",
    "02_adult_source_sah": "Adult SAH admissions",
    "03_adult_nontraumatic_sah_no_extra_aneurysm_required": "Non-traumatic SAH\n(no aneurysm evidence required)",
    "04_first_icu_nsah_stays": "First ICU stay",
    "05_icu_los_ge_24h": "ICU LOS >=24 h",
    "06_core_missing_le_2": "8 core features\n<=2 missing",
    "07_primary_analysis_no_massive_transfusion": "Primary analysis\n(no massive early transfusion)",
    "08_sensitivity_icu_los_ge_48h": "ICU LOS >=48 h",
    "09_sensitivity_no_rbc_48h": "No RBC 0-48 h",
}

EICU_STEP_LABELS = {
    "01_sah_candidate_unit_stays": "SAH evidence from\ndiagnosis/admissionDx",
    "02_adult": "Adult unit stays",
    "03_non_traumatic": "Non-traumatic SAH",
    "04_first_icu_stay": "First ICU stay",
    "05_icu_los_ge_24h": "ICU LOS >=24 h",
    "06_core_features_le_2_missing": "Transport eligible\n(<=2 missing core features)",
    "07_icu_los_ge_48h_sensitivity": "ICU LOS >=48 h",
    "08_no_rbc_sensitivity": "No recorded RBC 0-48 h",
    "09_strict_sah_sensitivity": "Strict SAH evidence",
    "10_low_missing_sensitivity": "<=1 missing feature",
    "11_complete_case_sensitivity": "Complete case",
}


def savefig(name: str, *, include_eps: bool = True) -> None:
    base_name, extension = os.path.splitext(name)
    if extension.lower() != ".png":
        raise ValueError("Manuscript figure names must use the .png extension")
    png_path = f"{figures_dir}/{name}"
    pdf_path = f"{figures_dir}/{base_name}.pdf"
    eps_path = f"{figures_dir}/{base_name}.eps"
    plt.savefig(png_path, dpi=600)
    with Image.open(png_path) as image:
        image.convert("RGB").save(png_path, dpi=(600, 600))
    plt.savefig(pdf_path)
    saved_names = [name, f"{base_name}.pdf"]
    if include_eps:
        plt.savefig(eps_path, format="eps")
        saved_names.append(f"{base_name}.eps")
    plt.close()
    print(f"{', '.join(saved_names)} saved")


def _run_bq_json(sql: str) -> list[dict[str, object]]:
    result = subprocess.run(
        ["bq", "--format=json", "query", "--use_legacy_sql=false", sql],
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)


def _as_int(value: object) -> int:
    return int(value) if value is not None else 0


def _as_float(value: object) -> float:
    return float(value) if value is not None else float("nan")


def _load_cohort_flow_data() -> dict[str, object]:
    """Load disclosure-safe flow aggregates, querying only when no artifact exists."""
    if os.path.isfile(flow_data_path):
        with open(flow_data_path, encoding="utf-8") as handle:
            return json.load(handle)
    mimic_rows = _run_bq_json(MIMIC_FLOW_SQL)
    eicu_rows = _run_bq_json(EICU_FLOW_SQL)
    data = {"mimic": mimic_rows, "eicu": eicu_rows}
    public_data = {
        "mimic": _redact_small_transition_rows(mimic_rows, ("rows_count", "patients", "admissions")),
        "eicu": _redact_small_transition_rows(eicu_rows, ("unit_stays", "patients")),
    }
    with open(flow_data_path, "w", encoding="utf-8") as handle:
        json.dump(public_data, handle, ensure_ascii=False, indent=2)
    return data


def _load_fig3_data() -> dict[str, list[dict[str, object]]]:
    """Load the disclosure-safe frozen aggregate used by the submission figure."""
    if os.path.isfile(fig3_data_path):
        with open(fig3_data_path, encoding="utf-8") as handle:
            return json.load(handle)
    return {
        "mimic": _run_bq_json(MIMIC_OUTCOME_SQL),
        "eicu": _run_bq_json(EICU_OUTCOME_SQL),
    }


def _format_n(value: int) -> str:
    return f"{value:,}"


def _format_public_count(value: int) -> str:
    return "<10" if 0 < value < 10 else _format_n(value)


def _wilson_interval_percent(events: int, total: int, z: float = 1.96) -> tuple[float, float]:
    if total <= 0:
        return float("nan"), float("nan")
    proportion = events / total
    denominator = 1 + z**2 / total
    center = (proportion + z**2 / (2 * total)) / denominator
    half_width = (
        z
        * np.sqrt(proportion * (1 - proportion) / total + z**2 / (4 * total**2))
        / denominator
    )
    return 100 * (center - half_width), 100 * (center + half_width)


def _complementary_suppression_mask(data: np.ndarray) -> np.ndarray:
    values = np.asarray(data)
    positive = values > 0
    mask = positive & (values < 10)

    changed = True
    while changed:
        changed = False
        for row_index in range(values.shape[0]):
            row_mask = mask[row_index] & positive[row_index]
            candidates = np.flatnonzero(positive[row_index] & ~mask[row_index])
            if row_mask.sum() == 1 and candidates.size:
                selected = candidates[np.argmin(values[row_index, candidates])]
                mask[row_index, selected] = True
                changed = True
        for column_index in range(values.shape[1]):
            column_mask = mask[:, column_index] & positive[:, column_index]
            candidates = np.flatnonzero(positive[:, column_index] & ~mask[:, column_index])
            if column_mask.sum() == 1 and candidates.size:
                selected = candidates[np.argmin(values[candidates, column_index])]
                mask[selected, column_index] = True
                changed = True
    return mask


def _add_panel_label(ax: plt.Axes, label: str) -> None:
    ax.text(
        -0.10,
        1.03,
        label,
        transform=ax.transAxes,
        ha="left",
        va="bottom",
        fontsize=10,
        fontweight="bold",
    )


def _draw_binomial_panel(
    ax: plt.Axes,
    *,
    rates: np.ndarray,
    events: np.ndarray,
    totals: np.ndarray,
    panel_label: str,
    y_limit: float,
    suppress_small_cells: bool = False,
    forced_suppressed: np.ndarray | None = None,
) -> None:
    values = 100 * rates
    suppressed = suppress_small_cells & (events > 0) & (events < 10)
    if forced_suppressed is not None:
        suppressed = suppressed | forced_suppressed
    bars = ax.bar(
        ["P1", "P2", "P3"],
        np.where(suppressed, 0, values),
        color=COLORS,
        edgecolor="black",
        linewidth=0.7,
    )
    for bar, hatch in zip(bars, HATCHES):
        bar.set_hatch(hatch)
    ax.set_ylim(0, y_limit)
    ax.grid(axis="y", alpha=0.2, linewidth=0.6)
    _add_panel_label(ax, panel_label)
    for index, (bar, value, event_count, total, is_suppressed) in enumerate(
        zip(bars, values, events, totals, suppressed)
    ):
        x_position = bar.get_x() + bar.get_width() / 2
        if is_suppressed:
            bar.set_facecolor("#D9D9D9")
            bar.set_height(0.04 * y_limit)
            ax.text(
                x_position,
                0.08 * y_limit,
                f"<10/{total}\nrate suppressed",
                ha="center",
                va="bottom",
                fontsize=8,
            )
            continue
        lower, upper = _wilson_interval_percent(int(event_count), int(total))
        ax.errorbar(
            index,
            value,
            yerr=[[value - lower], [upper - value]],
            fmt="none",
            ecolor="black",
            elinewidth=0.8,
            capsize=2.5,
            zorder=3,
        )
        ax.text(
            x_position,
            min(upper + 0.035 * y_limit, 0.95 * y_limit),
            f"{event_count}/{total} ({value:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=8,
        )


def _redact_small_transition_rows(
    rows: list[dict[str, object]], numeric_keys: tuple[str, ...]
) -> list[dict[str, object]]:
    public_rows: list[dict[str, object]] = []
    previous: dict[str, object] | None = None
    for row in rows:
        public_row = dict(row)
        if previous is not None and any(
            0 < _as_int(previous[key]) - _as_int(row[key]) < 10
            for key in numeric_keys
            if key in previous and key in row
        ):
            for key in numeric_keys:
                if key in public_row:
                    public_row[key] = "suppressed (<10 transition)"
        public_rows.append(public_row)
        previous = row
    return public_rows


def _draw_flow_box(
    ax: plt.Axes,
    x: float,
    y: float,
    width: float,
    height: float,
    label: str,
    count_label: str,
    face: str,
    edge: str,
    text_color: str = "#151515",
    count_color: str = "#151515",
    alpha: float = 1.0,
    linewidth: float = 1.1,
) -> None:
    rect = FancyBboxPatch(
        (x - width / 2, y - height / 2),
        width,
        height,
        boxstyle="round,pad=0.025,rounding_size=0.06",
        facecolor=face,
        edgecolor=edge,
        linewidth=linewidth,
        alpha=alpha,
    )
    ax.add_patch(rect)
    ax.text(x, y + 0.13, label, ha="center", va="center", fontsize=8.7, color=text_color, linespacing=1.15)
    ax.text(x, y - 0.22, count_label, ha="center", va="center", fontsize=10.2, color=count_color, fontweight="bold")


def _draw_panel_header(ax: plt.Axes, x: float, title: str, subtitle: str, color: str) -> None:
    ax.text(x, 8.72, title, ha="center", va="center", fontsize=13.2, color=color, fontweight="bold")
    ax.text(x, 8.38, subtitle, ha="center", va="center", fontsize=8.4, color="#555555")
    ax.plot([x - 2.45, x + 2.45], [8.18, 8.18], color=color, linewidth=2.0, solid_capstyle="round")


def _draw_sensitivity_chip(ax: plt.Axes, x: float, y: float, label: str, count_label: str, color: str) -> None:
    rect = FancyBboxPatch(
        (x - 0.78, y - 0.27),
        1.56,
        0.54,
        boxstyle="round,pad=0.02,rounding_size=0.05",
        facecolor="#FFFFFF",
        edgecolor=color,
        linewidth=1.0,
    )
    ax.add_patch(rect)
    ax.text(x, y + 0.08, label, ha="center", va="center", fontsize=6.7, color="#303030")
    ax.text(x, y - 0.13, count_label, ha="center", va="center", fontsize=8.0, color=color, fontweight="bold")


def fig1_cohort_flowchart() -> None:
    flow_data = _load_cohort_flow_data()
    mimic_by_step = {str(row["step"]): row for row in flow_data["mimic"]}
    eicu_by_step = {str(row["step"]): row for row in flow_data["eicu"]}

    fig, ax = plt.subplots(figsize=(6.8, 6.2))
    ax.set_xlim(0, 10)
    ax.set_ylim(0.75, 7.2)
    ax.axis("off")

    mimic_color = "#1F5A85"
    eicu_color = "#7B3294"
    neutral = "#5A5A5A"
    light_blue = "#EAF2F7"
    light_purple = "#F3ECF7"
    light_gray = "#F7F7F7"

    def box(
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        body: str,
        edge: str,
        face: str,
        title_color: str | None = None,
        title_size: float = 9.3,
        body_size: float = 8.2,
        title_y: float = 0.24,
        body_y: float = -0.18,
        body_linespacing: float = 1.18,
        lw: float = 1.1,
    ) -> None:
        rect = FancyBboxPatch(
            (x - w / 2, y - h / 2),
            w,
            h,
            boxstyle="round,pad=0.035,rounding_size=0.07",
            facecolor=face,
            edgecolor=edge,
            linewidth=lw,
        )
        ax.add_patch(rect)
        ax.text(x, y + h * title_y, title, ha="center", va="center", fontsize=title_size, color=title_color or edge, fontweight="bold")
        ax.text(x, y + h * body_y, body, ha="center", va="center", fontsize=body_size, color="#222222", linespacing=body_linespacing)

    def down_arrow(x: float, y0: float, y1: float, color: str) -> None:
        ax.annotate("", xy=(x, y1), xytext=(x, y0), arrowprops={"arrowstyle": "-|>", "lw": 1.2, "color": color, "mutation_scale": 10})

    def right_arrow(x0: float, x1: float, y: float, color: str) -> None:
        ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops={"arrowstyle": "-|>", "lw": 1.25, "color": color, "mutation_scale": 10})

    mimic_start = _as_int(mimic_by_step["01_source_sah_admissions"]["admissions"])
    mimic_start_patients = _as_int(mimic_by_step["01_source_sah_admissions"]["patients"])
    mimic_final = _as_int(mimic_by_step["07_primary_analysis_no_massive_transfusion"]["admissions"])
    mimic_final_patients = _as_int(mimic_by_step["07_primary_analysis_no_massive_transfusion"]["patients"])
    eicu_start = _as_int(eicu_by_step["01_sah_candidate_unit_stays"]["unit_stays"])
    eicu_start_patients = _as_int(eicu_by_step["01_sah_candidate_unit_stays"]["patients"])
    eicu_final = _as_int(eicu_by_step["06_core_features_le_2_missing"]["unit_stays"])

    def exclusion_text(items: list[tuple[str, int]]) -> str:
        return "\n".join(
            f"{label}: n<10" if 0 < n < 10 else f"{label}: n={_format_public_count(n)}"
            for label, n in items
        )

    stored_exclusions = flow_data.get("figure_exclusions")
    if stored_exclusions:
        mimic_exclusion_text = "\n".join(str(line) for line in stored_exclusions["mimic"])
        eicu_exclusion_text = "\n".join(str(line) for line in stored_exclusions["eicu"])
    else:
        mimic_exclusions = [
            ("Age <18 years", 0),
            ("Traumatic SAH", _as_int(mimic_by_step["02_adult_source_sah"]["admissions"]) - _as_int(mimic_by_step["03_adult_nontraumatic_sah_no_extra_aneurysm_required"]["admissions"])),
            ("Non-first ICU stay", _as_int(mimic_by_step["03_adult_nontraumatic_sah_no_extra_aneurysm_required"]["admissions"]) - _as_int(mimic_by_step["04_first_icu_nsah_stays"]["admissions"])),
            ("ICU LOS <24 h", _as_int(mimic_by_step["04_first_icu_nsah_stays"]["admissions"]) - _as_int(mimic_by_step["05_icu_los_ge_24h"]["admissions"])),
            (">2 missing core variables", _as_int(mimic_by_step["05_icu_los_ge_24h"]["admissions"]) - _as_int(mimic_by_step["06_core_missing_le_2"]["admissions"])),
            ("Massive transfusion <24 h", _as_int(mimic_by_step["06_core_missing_le_2"]["admissions"]) - mimic_final),
        ]
        eicu_exclusions = [
            ("Age <18 years", eicu_start - _as_int(eicu_by_step["02_adult"]["unit_stays"])),
            ("Traumatic SAH", _as_int(eicu_by_step["02_adult"]["unit_stays"]) - _as_int(eicu_by_step["03_non_traumatic"]["unit_stays"])),
            ("Non-first ICU stay", _as_int(eicu_by_step["03_non_traumatic"]["unit_stays"]) - _as_int(eicu_by_step["04_first_icu_stay"]["unit_stays"])),
            ("ICU LOS <24 h", _as_int(eicu_by_step["04_first_icu_stay"]["unit_stays"]) - _as_int(eicu_by_step["05_icu_los_ge_24h"]["unit_stays"])),
            (">2 missing core variables", _as_int(eicu_by_step["05_icu_los_ge_24h"]["unit_stays"]) - eicu_final),
        ]
        mimic_exclusion_text = exclusion_text(mimic_exclusions)
        eicu_exclusion_text = exclusion_text(eicu_exclusions)

    left_x, right_x = 2.65, 7.35
    y_top, y_mid, y_final = 5.98, 4.65, 3.43
    cohort_w = 3.85

    box(left_x, 6.75, cohort_w, 0.42, "MIMIC-IV 3.1", "Development cohort (2008-2022)", mimic_color, "#FFFFFF", body_size=8.0, lw=0)
    box(right_x, 6.75, cohort_w, 0.42, "eICU-CRD", "Exploratory transport cohort (2014-2015)", eicu_color, "#FFFFFF", body_size=8.0, lw=0)
    ax.plot([0.75, 4.55], [6.47, 6.47], color=mimic_color, linewidth=2.0, solid_capstyle="round")
    ax.plot([5.45, 9.25], [6.47, 6.47], color=eicu_color, linewidth=2.0, solid_capstyle="round")

    box(
        left_x,
        y_top,
        cohort_w,
        0.92,
        "Initial SAH screen",
        f"ICD-9/ICD-10 SAH codes\nN={_format_n(mimic_start)} admissions\n{_format_n(mimic_start_patients)} patients",
        mimic_color,
        light_blue,
        body_size=8.0,
        title_y=0.27,
        body_y=-0.18,
        body_linespacing=1.32,
    )
    box(
        right_x,
        y_top,
        cohort_w,
        0.92,
        "Initial SAH screen",
        f"Diagnosis / ICD-9 430 / admissionDx\nN={_format_n(eicu_start)} unit stays\n{_format_n(eicu_start_patients)} patients",
        eicu_color,
        light_purple,
        body_size=8.0,
        title_y=0.27,
        body_y=-0.18,
        body_linespacing=1.32,
    )
    box(
        left_x,
        y_mid,
        cohort_w,
        1.34,
        "Combined exclusions",
        mimic_exclusion_text,
        mimic_color,
        "#FFFFFF",
        body_size=8.0,
        title_y=0.30,
        body_y=-0.11,
        body_linespacing=1.25,
    )
    box(
        right_x,
        y_mid,
        cohort_w,
        1.34,
        "Combined exclusions",
        eicu_exclusion_text,
        eicu_color,
        "#FFFFFF",
        body_size=8.0,
        title_y=0.30,
        body_y=-0.11,
        body_linespacing=1.28,
    )
    box(
        left_x,
        y_final,
        cohort_w,
        0.78,
        "Final MIMIC-IV cohort",
        "",
        mimic_color,
        mimic_color,
        title_color="white",
        body_size=8.4,
        lw=1.2,
    )
    ax.text(left_x, y_final - 0.16, f"N={_format_n(mimic_final)} stays; {_format_n(mimic_final_patients)} patients", ha="center", va="center", fontsize=8.0, color="white", fontweight="bold")
    box(
        right_x,
        y_final,
        cohort_w,
        0.78,
        "Final eICU transport cohort",
        "",
        eicu_color,
        eicu_color,
        title_color="white",
        body_size=8.4,
        lw=1.2,
    )
    ax.text(right_x, y_final - 0.16, f"N={_format_n(eicu_final)} unit stays", ha="center", va="center", fontsize=8.4, color="white", fontweight="bold")

    for x, color in [(left_x, mimic_color), (right_x, eicu_color)]:
        down_arrow(x, y_top - 0.49, y_mid + 0.70, color)
        down_arrow(x, y_mid - 0.73, y_final + 0.42, color)

    workflow_title_y = 2.58
    workflow_rule_y = 2.38
    ax.text(5.0, workflow_title_y, "Analysis workflow", ha="center", va="center", fontsize=11.5, fontweight="bold", color="#222222")
    ax.plot([1.0, 9.0], [workflow_rule_y, workflow_rule_y], color="#BDBDBD", linewidth=1.0)

    analysis_y = 1.48
    a_w = 2.65
    box(
        2.0,
        analysis_y,
        a_w,
        0.86,
        "Phenotype discovery",
        "0-48 h physiology\nimputation + log1p + PCA",
        neutral,
        light_gray,
        title_size=8.2,
        body_size=8.0,
    )
    box(
        5.0,
        analysis_y,
        a_w,
        0.86,
        "Log-PCA K-means",
        "K=3: P1 / P2 / P3\nDescriptive associations",
        neutral,
        light_gray,
        title_size=8.2,
        body_size=8.0,
    )
    box(
        8.0,
        analysis_y,
        a_w,
        0.86,
        "Frozen transport",
        "exploratory eICU assignment\nmortality + robustness checks",
        eicu_color,
        light_purple,
        title_size=8.2,
        body_size=8.0,
    )
    right_arrow(3.35, 3.65, analysis_y, neutral)
    right_arrow(6.35, 6.65, analysis_y, neutral)
    down_arrow(left_x, y_final - 0.48, 2.04, mimic_color)
    ax.annotate("", xy=(7.75, 2.02), xytext=(right_x, y_final - 0.48), arrowprops={"arrowstyle": "-|>", "lw": 1.1, "color": eicu_color, "mutation_scale": 10})

    fig.tight_layout(rect=(0, 0.02, 1, 1))
    savefig("fig1_cohort_flowchart.png")


def fig2_primary_log_pca_heatmap() -> None:
    features = ["Hb min", "GCS motor\nmin", "MAP min", "Shock index\nmax", "SpO2 min", "Creatinine\nmax", "INR max", "Platelet\nmin"]
    rows = _run_bq_json(MIMIC_CENTERS_SQL)
    value_columns = ["hb_min_48h_all", "gcs_motor_min_48h", "map_min_48h", "shock_index_max_48h", "spo2_min_48h", "creatinine_max_48h", "inr_max_48h", "platelet_min_48h"]
    z = np.array([[_as_float(row[column]) for column in value_columns] for row in rows])
    outcome_rows = _run_bq_json(MIMIC_OUTCOME_SQL)
    labels = [f"{name}\nn={_as_int(row['n'])}" for name, row in zip(["P1 stable", "P2 neuro-circulatory", "P3 multisystem"], outcome_rows)]
    fig, ax = plt.subplots(figsize=(6.85, 3.4))
    cmap = LinearSegmentedColormap.from_list(
        "zmap", [P1_COLOR, "#F7F7F7", P3_COLOR], N=256
    )
    im = ax.imshow(z, cmap=cmap, vmin=-2, vmax=2, aspect="auto")
    for i in range(z.shape[0]):
        for j in range(z.shape[1]):
            ax.text(j, i, f"{z[i, j]:.2f}", ha="center", va="center", fontsize=8.5, color="white" if abs(z[i, j]) > 1.1 else "black")
    ax.set_xticks(range(len(features)))
    ax.set_xticklabels(features, fontsize=8)
    ax.set_yticks(range(3))
    ax.set_yticklabels(labels, fontsize=8)
    cbar = fig.colorbar(im, ax=ax, shrink=0.84, pad=0.02)
    cbar.set_label("Z-score center")
    fig.tight_layout()
    savefig("fig2_primary_log_pca_heatmap.png")


def fig3_outcomes_anemia() -> None:
    figure_data = _load_fig3_data()
    mimic_rows = figure_data["mimic"]
    eicu_rows = figure_data["eicu"]
    mimic_totals = np.array([_as_int(row["n"]) for row in mimic_rows])
    eicu_totals = np.array([_as_int(row["n"]) for row in eicu_rows])
    metric_rows = [
        ("Hospital mortality (%)", "hospital_mortality_rate", "hospital_deaths", "n"),
        ("ICU mortality (%)", "icu_mortality_rate", "icu_deaths", "n"),
        ("Early anemia (%)", "early_anemia_rate", "early_anemia_n", "early_anemia_denominator"),
    ]
    fig, axes = plt.subplots(4, 2, figsize=(6.85, 8.35))
    fig.text(0.27, 0.995, "MIMIC derivation", ha="center", va="top", fontsize=10, fontweight="bold")
    fig.text(0.76, 0.995, "eICU frozen assignment", ha="center", va="top", fontsize=10, fontweight="bold")

    for row_index, (label, rate_key, eicu_event_key, eicu_total_key) in enumerate(metric_rows):
        mimic_rates = np.array([_as_float(row[rate_key]) for row in mimic_rows])
        mimic_events = np.rint(mimic_rates * mimic_totals).astype(int)
        _draw_binomial_panel(
            axes[row_index, 0],
            rates=mimic_rates,
            events=mimic_events,
            totals=mimic_totals,
            panel_label="abcdefgh"[2 * row_index],
            y_limit=85 if row_index == 2 else 80,
        )
        eicu_rates = np.array([_as_float(row[rate_key]) for row in eicu_rows])
        eicu_events = np.array([_as_int(row[eicu_event_key]) for row in eicu_rows])
        metric_eicu_totals = np.array([_as_int(row[eicu_total_key]) for row in eicu_rows])
        _draw_binomial_panel(
            axes[row_index, 1],
            rates=eicu_rates,
            events=eicu_events,
            totals=metric_eicu_totals,
            panel_label="abcdefgh"[2 * row_index + 1],
            y_limit=85 if row_index == 2 else 80,
        )
        axes[row_index, 0].set_ylabel(label)

    mimic_rbc_rates = np.array(
        [_as_float(row["any_rbc_transfusion_48h_rate"]) for row in mimic_rows]
    )
    mimic_rbc_forced_suppressed = np.isnan(mimic_rbc_rates)
    mimic_rbc_events = np.where(
        mimic_rbc_forced_suppressed,
        0,
        np.rint(mimic_rbc_rates * mimic_totals),
    ).astype(int)
    _draw_binomial_panel(
        axes[3, 0],
        rates=mimic_rbc_rates,
        events=mimic_rbc_events,
        totals=mimic_totals,
        panel_label="g",
        y_limit=12,
        suppress_small_cells=True,
        forced_suppressed=mimic_rbc_forced_suppressed,
    )
    axes[3, 0].set_ylabel("RBC transfusion (%)")

    eicu_rbc_rates = np.array(
        [_as_float(row["any_rbc_transfusion_48h_rate"]) for row in eicu_rows]
    )
    eicu_rbc_forced_suppressed = np.isnan(eicu_rbc_rates)
    eicu_rbc_events = np.array(
        [_as_int(row["any_rbc_transfusion_48h_n"]) for row in eicu_rows]
    )
    _draw_binomial_panel(
        axes[3, 1],
        rates=eicu_rbc_rates,
        events=eicu_rbc_events,
        totals=eicu_totals,
        panel_label="h",
        y_limit=12,
        suppress_small_cells=True,
        forced_suppressed=eicu_rbc_forced_suppressed,
    )
    fig.tight_layout(rect=(0.02, 0.01, 1, 0.975), h_pad=1.25, w_pad=1.6)
    savefig("fig3_outcomes_anemia.png")


def fig4_external_severity_validation() -> None:
    rows = _run_bq_json(MIMIC_SEVERITY_SQL)
    score_order = ["SOFA", "SAPS II", "OASIS", "LODS"]
    scores = {
        score: [_as_float(row["median"]) for row in rows if row["validation_score"] == score]
        for score in score_order
        if any(row["validation_score"] == score for row in rows)
    }
    fig, ax = plt.subplots(figsize=(7.6, 4.5))
    x = np.arange(3)
    for name, vals in scores.items():
        ax.plot(x, vals, marker="o", linewidth=2, label=name)
    ax.set_xticks(x)
    ax.set_xticklabels(PHENOTYPES)
    ax.set_ylabel("Median score")
    ax.set_title("MIMIC severity-score comparison (not clustering inputs)", fontweight="bold", loc="left")
    ax.legend(frameon=False)
    ax.grid(axis="y", alpha=0.25)
    savefig("fig4_external_severity_validation.png", include_eps=False)


def fig5_prediction_performance() -> None:
    rows_by_model = {str(row["model"]): row for row in _run_bq_json(PREDICTION_SQL)}
    model_order = ["gcs_only", "phenotype_only", "phenotype_anemia_covariates", "features_8"]
    models = ["GCS only", "Phenotype\nonly", "Phenotype +\ncovariates", "8 raw\nfeatures"]
    auroc = [_as_float(rows_by_model[model]["auroc"]) for model in model_order]
    brier = [_as_float(rows_by_model[model]["brier_score"]) for model in model_order]
    x = np.arange(len(models))
    width = 0.36
    fig, ax = plt.subplots(figsize=(8, 4.4))
    b1 = ax.bar(x - width / 2, auroc, width, label="AUROC", color=P1_COLOR, edgecolor="black", linewidth=0.6)
    b2 = ax.bar(x + width / 2, brier, width, label="Brier score", color=P2_COLOR, edgecolor="black", linewidth=0.6)
    for bars in (b1, b2):
        for bar in bars:
            val = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, val + 0.015, f"{val:.3f}", ha="center", fontsize=8.5)
    ax.set_xticks(x)
    ax.set_xticklabels(models)
    ax.set_ylim(0, 0.92)
    ax.set_ylabel("Cross-validated score")
    ax.set_title("Figure 6. Hospital mortality prediction performance", fontweight="bold", loc="left")
    ax.legend(frameon=False, loc="upper left")
    savefig("fig5_prediction_performance.png", include_eps=False)


def fig_s1_k_selection() -> None:
    rows = _run_bq_json(K_SELECTION_SQL)
    k = np.array(sorted({_as_int(row["k"]) for row in rows}))
    log_pca = [_as_float(row["silhouette"]) for row in rows if row["analysis"] == "primary_log1p_creatinine_inr_pca_kmeans"]
    raw = [_as_float(row["silhouette"]) for row in rows if row["analysis"] == "raw_standardized_8_variable_kmeans"]
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    ax.plot(k, log_pca, marker="o", linewidth=2, label="log1p + PCA")
    ax.plot(k, raw, marker="s", linewidth=2, label="raw standardized")
    ax.axvline(3, color="#555555", linestyle=":", linewidth=1.2)
    ax.set_xticks(k)
    ax.set_xlabel("K")
    ax.set_ylabel("Silhouette")
    ax.legend(frameon=False)
    ax.grid(axis="y", alpha=0.25)
    savefig("fig_s1_k_selection.png")


def fig_s2_bootstrap() -> None:
    with Path(k_robustness_path).open(encoding="utf-8") as handle:
        results = yaml.safe_load(handle)
    k3 = results["candidate_results"]["K3"]
    bootstrap = k3["bootstrap_ari"]
    jaccard = np.asarray(k3["aligned_cluster_jaccard_medians"], dtype=float)

    fig, axes = plt.subplots(1, 2, figsize=(6.85, 3.5))
    median = float(bootstrap["median"])
    q1 = float(bootstrap["q1"])
    q3 = float(bootstrap["q3"])
    axes[0].errorbar(
        median,
        0,
        xerr=[[median - q1], [q3 - median]],
        fmt="o",
        color=P1_COLOR,
        capsize=4,
        label="Bootstrap median (IQR)",
    )
    axes[0].scatter(
        [float(bootstrap["mean"]), float(bootstrap["mean_oob"])],
        [1, 2],
        marker="s",
        color=[P2_COLOR, P3_COLOR],
        zorder=3,
    )
    axes[0].set_yticks([0, 1, 2])
    axes[0].set_yticklabels(["Bootstrap median", "Bootstrap mean", "Mean out-of-bootstrap"])
    axes[0].axvline(0.70, color="#555555", linestyle=":", linewidth=1.2)
    axes[0].set_xlim(0.55, 1.01)
    axes[0].set_xlabel("Adjusted Rand index")
    axes[0].text(
        0.03,
        0.96,
        "200 grouped resamples",
        transform=axes[0].transAxes,
        fontsize=8,
        va="top",
    )
    _add_panel_label(axes[0], "a")

    axes[1].barh(["P1", "P2", "P3"], jaccard, color=COLORS, edgecolor="black", linewidth=0.5)
    axes[1].axvline(0.75, color="#555555", linestyle=":", linewidth=1.2)
    axes[1].set_xlim(0.55, 1.01)
    axes[1].set_xlabel("Aligned cluster Jaccard")
    for index, value in enumerate(jaccard):
        axes[1].text(value - 0.01, index, f"{value:.3f}", ha="right", va="center", color="white", fontsize=8)
    _add_panel_label(axes[1], "b")
    fig.tight_layout()
    savefig("fig_s2_bootstrap.png")


def fig_s3_sensitivity_summary() -> None:
    rows = _run_bq_json(SENSITIVITY_ARI_SQL)
    analyses = [str(row["label"]).replace(">=", "≥").replace("0-24", "0–24") for row in rows]
    ari = [_as_float(row["ari"]) for row in rows]
    fig, ax = plt.subplots(figsize=(6.85, 4.2))
    bars = ax.barh(analyses, ari, color="#7FB3D5", edgecolor="black", linewidth=0.6)
    ax.set_xlim(0, 1.05)
    ax.set_xlabel("ARI or subset ARI vs primary")
    for bar, val in zip(bars, ari):
        ax.text(
            min(val + 0.02, 1.01),
            bar.get_y() + bar.get_height() / 2,
            f"{val:.3f}",
            ha="left",
            va="center",
            fontsize=8.5,
        )
    fig.tight_layout()
    savefig("fig_s3_sensitivity_summary.png")


def fig_s4_k4_refinement() -> None:
    with Path(k_robustness_path).open(encoding="utf-8") as handle:
        results = yaml.safe_load(handle)
    k4 = results["candidate_results"]["K4"]
    minimum_cluster = k4["minimum_cluster"]
    jaccard = np.asarray(k4["aligned_cluster_jaccard_medians"], dtype=float)

    fig, axes = plt.subplots(1, 2, figsize=(6.85, 3.5))
    cluster_percent = 100 * float(minimum_cluster["fraction"])
    axes[0].bar(["Smallest K=4\ncluster"], [cluster_percent], color=P4_COLOR, edgecolor="black", linewidth=0.6)
    axes[0].axhline(5.0, color="#555555", linestyle=":", linewidth=1.2)
    axes[0].set_ylim(0, 6.5)
    axes[0].set_ylabel("Cluster size (%)")
    axes[0].text(0, cluster_percent + 0.2, f"{int(minimum_cluster['n'])} ({cluster_percent:.1f}%)", ha="center", fontsize=8)
    _add_panel_label(axes[0], "a")

    axes[1].barh(["K4-P1", "K4-P2", "K4-P3", "K4-P4"], jaccard, color=P4_COLOR, edgecolor="black", linewidth=0.5)
    axes[1].axvline(0.75, color="#555555", linestyle=":", linewidth=1.2)
    axes[1].set_xlim(0.60, 1.01)
    axes[1].set_xlabel("Aligned cluster Jaccard median")
    for index, value in enumerate(jaccard):
        axes[1].text(value - 0.01, index, f"{value:.3f}", ha="right", va="center", color="white", fontsize=8)
    axes[1].text(
        0.03,
        0.04,
        "Failed frozen rules:\nsize <5%; one Jaccard <0.75",
        transform=axes[1].transAxes,
        fontsize=7.5,
        va="bottom",
        bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5},
    )
    _add_panel_label(axes[1], "b")
    fig.tight_layout()
    savefig("fig_s4_k4_refinement.png")


def fig_s5_pca_loadings() -> None:
    features = ["Hb", "GCS motor", "MAP", "Shock index", "SpO2", "Creatinine", "INR", "Platelet"]
    rows = _run_bq_json(PCA_LOADINGS_SQL)
    feature_order = ["hb_min_48h_all", "gcs_motor_min_48h", "map_min_48h", "shock_index_max_48h", "spo2_min_48h", "creatinine_max_48h", "inr_max_48h", "platelet_min_48h"]
    by_key = {(str(row["principal_component"]), str(row["feature"])): row for row in rows}
    loadings = np.array([[_as_float(by_key[(pc, feature)]["loading"]) for feature in feature_order] for pc in ["PC1", "PC2", "PC3"]])
    variance = [_as_float(by_key[(pc, feature_order[0])]["explained_variance_ratio"]) for pc in ["PC1", "PC2", "PC3"]]
    fig, ax = plt.subplots(figsize=(6.85, 4.1))
    im = ax.imshow(loadings, cmap="RdBu_r", vmin=-0.7, vmax=0.7, aspect="auto")
    for i in range(loadings.shape[0]):
        for j in range(loadings.shape[1]):
            ax.text(j, i, f"{loadings[i, j]:.2f}", ha="center", va="center", fontsize=8.5)
    ax.set_xticks(range(len(features)))
    ax.set_xticklabels(features, rotation=25, ha="right")
    ax.set_yticks(range(3))
    ax.set_yticklabels([f"PC{i + 1} ({100 * value:.1f}%)" for i, value in enumerate(variance)])
    fig.colorbar(im, ax=ax, shrink=0.82, label="Loading")
    fig.tight_layout()
    savefig("fig_s5_pca_loadings.png")


def fig_s6_forest_plot() -> None:
    rows = _run_bq_json(FOREST_SQL)
    terms = [str(row["label"]) for row in rows]
    ors = [_as_float(row["odds_ratio"]) for row in rows]
    lo = [_as_float(row["ci_lower"]) for row in rows]
    hi = [_as_float(row["ci_upper"]) for row in rows]
    y = np.arange(len(terms))
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    ax.errorbar(ors, y, xerr=[np.array(ors) - np.array(lo), np.array(hi) - np.array(ors)], fmt="o", color=P3_COLOR, ecolor="#555555", capsize=3)
    ax.axvline(1, color="black", linewidth=1)
    ax.set_xscale("log")
    ax.set_yticks(y)
    ax.set_yticklabels(terms)
    ax.invert_yaxis()
    ax.set_xlabel("Odds ratio for hospital mortality (95% CI)")
    ax.set_title("Figure S6. Adjusted mortality odds ratios", fontweight="bold", loc="left")
    for i, (o, l, h) in enumerate(zip(ors, lo, hi)):
        ax.text(h * 1.08, i, f"{o:.2f} ({l:.2f}-{h:.2f})", va="center", fontsize=8)
    ax.set_xlim(0.45, 55)
    savefig("fig_s6_forest_plot.png", include_eps=False)


def fig_s7_eicu_external_validation() -> None:
    phenotype_ticks = ["P1", "P2", "P3"]
    outcome_rows = _load_fig3_data()["eicu"]
    metrics = [
        ("Hospital mortality", [100 * _as_float(row["hospital_mortality_rate"]) for row in outcome_rows], "%"),
        ("ICU mortality", [100 * _as_float(row["icu_mortality_rate"]) for row in outcome_rows], "%"),
        ("Early anemia", [100 * _as_float(row["early_anemia_rate"]) for row in outcome_rows], "%"),
        ("Recorded RBC\ntransfusion", [100 * _as_float(row["any_rbc_transfusion_48h_rate"]) for row in outcome_rows], "%"),
    ]
    fig, axes = plt.subplots(1, 4, figsize=(13, 3.9))
    for ax, (title, values, suffix) in zip(axes, metrics):
        finite_values = np.asarray(values, dtype=float)
        suppressed = ~np.isfinite(finite_values)
        plotted_values = np.where(suppressed, 0.0, finite_values)
        bars = ax.bar(phenotype_ticks, plotted_values, color=COLORS, edgecolor="black", linewidth=0.7)
        ax.set_title(title, fontweight="bold", fontsize=10)
        finite_max = float(np.nanmax(finite_values)) if np.any(~suppressed) else 0.0
        ax.set_ylim(0, finite_max * 1.25 + 2)
        ax.set_ylabel("Percent")
        for bar, val, is_suppressed in zip(bars, finite_values, suppressed):
            label = "<10 events" if is_suppressed else f"{val:.1f}{suffix}"
            label_y = 1.0 if is_suppressed else float(val) + 1
            ax.text(bar.get_x() + bar.get_width() / 2, label_y, label, ha="center", fontsize=8.5, fontweight="bold")
    fig.suptitle("eICU exploratory fixed transport", fontweight="bold", x=0.01, ha="left")
    fig.tight_layout()
    savefig("fig_s7_eicu_external_validation.png", include_eps=False)


def _configure_plot_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"],
            "font.size": 9,
            "axes.titlesize": 10,
            "axes.labelsize": 9,
            "xtick.labelsize": 8,
            "ytick.labelsize": 8,
            "legend.fontsize": 8,
            "figure.dpi": 300,
            "savefig.dpi": 600,
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.12,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def main(argv: list[str] | None = None) -> None:
    accept_legacy_date_arg(
        sys.argv[1:] if argv is None else argv,
        "generate_manuscript_figures.py",
    )
    os.makedirs(figures_dir, exist_ok=True)
    _configure_plot_style()
    fig1_cohort_flowchart()
    fig2_primary_log_pca_heatmap()
    fig3_outcomes_anemia()
    fig4_external_severity_validation()
    fig5_prediction_performance()
    fig_s1_k_selection()
    fig_s2_bootstrap()
    fig_s3_sensitivity_summary()
    fig_s4_k4_refinement()
    fig_s5_pca_loadings()
    fig_s6_forest_plot()
    # Figures S6-S7 are retained as exploratory development artifacts only and
    # are intentionally excluded from the submitted five-figure ESM sequence.
    print(f"\nAll figures saved to {figures_dir}/")


if __name__ == "__main__":
    main()

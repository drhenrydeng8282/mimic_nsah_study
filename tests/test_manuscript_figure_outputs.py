from pathlib import Path
import re

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
import pytest

from scripts import generate_manuscript_figures as figures


def test_savefig_writes_600_dpi_png_and_vector_pdf_and_eps(
    tmp_path: Path, monkeypatch
) -> None:
    monkeypatch.setattr(figures, "figures_dir", str(tmp_path))
    plt.figure(figsize=(1, 1))
    plt.plot([0, 1], [0, 1])

    figures.savefig("test_figure.png")

    png_path = tmp_path / "test_figure.png"
    pdf_path = tmp_path / "test_figure.pdf"
    eps_path = tmp_path / "test_figure.eps"
    assert png_path.is_file()
    assert pdf_path.is_file()
    assert eps_path.is_file()
    with Image.open(png_path) as image:
        assert image.mode == "RGB"
        dpi_x, dpi_y = image.info["dpi"]
    assert dpi_x >= 599
    assert dpi_y >= 599


def test_savefig_can_skip_eps_for_excluded_figures(
    tmp_path: Path, monkeypatch
) -> None:
    monkeypatch.setattr(figures, "figures_dir", str(tmp_path))
    plt.figure(figsize=(1, 1))
    plt.plot([0, 1], [0, 1])

    figures.savefig("excluded_figure.png", include_eps=False)

    assert (tmp_path / "excluded_figure.png").is_file()
    assert (tmp_path / "excluded_figure.pdf").is_file()
    assert not (tmp_path / "excluded_figure.eps").exists()


def test_submission_figures_have_no_embedded_titles_and_use_panel_labels(monkeypatch) -> None:
    captured_titles: list[str] = []
    captured_text: list[str] = []

    def capture_and_close(_name: str, **_kwargs: object) -> None:
        figure = plt.gcf()
        if figure._suptitle is not None:
            captured_titles.append(figure._suptitle.get_text())
        captured_titles.extend(ax.get_title() for ax in figure.axes if ax.get_title())
        captured_text.extend(text.get_text() for ax in figure.axes for text in ax.texts)
        plt.close(figure)

    mimic_rows = [
        {"step": step, "admissions": "100", "patients": "90"}
        for step in figures.MIMIC_STEP_LABELS
    ]
    eicu_rows = [
        {"step": step, "unit_stays": "100", "patients": "90"}
        for step in figures.EICU_STEP_LABELS
    ]
    monkeypatch.setattr(
        figures,
        "_load_cohort_flow_data",
        lambda: {"mimic": mimic_rows, "eicu": eicu_rows},
    )
    severity_rows = [
        {"validation_score": score, "phenotype": phenotype, "median": value}
        for score in ("SOFA", "SAPS II", "OASIS", "LODS")
        for phenotype, value in enumerate((1.0, 2.0, 3.0), start=1)
    ]
    center_columns = [
        "hb_min_48h_all",
        "gcs_motor_min_48h",
        "map_min_48h",
        "shock_index_max_48h",
        "spo2_min_48h",
        "creatinine_max_48h",
        "inr_max_48h",
        "platelet_min_48h",
    ]
    center_rows = [
        {column: float(phenotype - 2) for column in center_columns}
        for phenotype in (1, 2, 3)
    ]
    outcome_rows = [
        {
            "n": 100,
            "hospital_mortality_rate": 0.10 * phenotype,
            "icu_mortality_rate": 0.08 * phenotype,
            "early_anemia_rate": 0.12 * phenotype,
            "any_rbc_transfusion_48h_rate": 0.02 * phenotype,
        }
        for phenotype in (1, 2, 3)
    ]
    eicu_outcome_rows = [
        {
            "phenotype": phenotype,
            "n": total,
            "hospital_deaths": hospital_deaths,
            "hospital_mortality_rate": hospital_deaths / total,
            "icu_deaths": icu_deaths,
            "icu_mortality_rate": icu_deaths / total,
            "early_anemia_n": anemia_events,
            "early_anemia_denominator": anemia_denominator,
            "early_anemia_rate": anemia_events / anemia_denominator,
            "any_rbc_transfusion_48h_n": rbc_events,
            "any_rbc_transfusion_48h_rate": (
                None if rbc_events is None else rbc_events / total
            ),
        }
        for phenotype, total, hospital_deaths, icu_deaths, anemia_events, anemia_denominator, rbc_events in (
            (1, 539, 29, 15, 60, 526, None),
            (2, 222, 57, 36, 76, 220, 13),
            (3, 82, 35, 24, 47, 81, None),
        )
    ]

    def query_fixture(sql: str) -> list[dict]:
        if sql == figures.MIMIC_CENTERS_SQL:
            return center_rows
        if sql == figures.MIMIC_OUTCOME_SQL:
            return outcome_rows
        if sql == figures.EICU_OUTCOME_SQL:
            return eicu_outcome_rows
        if sql == figures.MIMIC_SEVERITY_SQL:
            return severity_rows
        if sql == figures.K_SELECTION_SQL:
            return [
                {"analysis": analysis, "k": k, "silhouette": 0.5 + 0.01 * k}
                for analysis in (
                    "primary_log1p_creatinine_inr_pca_kmeans",
                    "raw_standardized_8_variable_kmeans",
                )
                for k in range(2, 6)
            ]
        if sql == figures.SENSITIVITY_ARI_SQL:
            return [
                {"label": label, "ari": 0.80 + index / 100}
                for index, label in enumerate(
                    ("Raw K-means", "Complete case", "Hb-free", "INR-free")
                )
            ]
        if sql == figures.PCA_LOADINGS_SQL:
            feature_order = (
                "hb_min_48h_all",
                "gcs_motor_min_48h",
                "map_min_48h",
                "shock_index_max_48h",
                "spo2_min_48h",
                "creatinine_max_48h",
                "inr_max_48h",
                "platelet_min_48h",
            )
            return [
                {
                    "principal_component": component,
                    "feature": feature,
                    "loading": 0.1 * component_index,
                    "explained_variance_ratio": 0.2,
                }
                for component_index, component in enumerate(("PC1", "PC2", "PC3"), start=1)
                for feature in feature_order
            ]
        raise AssertionError("Unexpected query in figure unit test")

    monkeypatch.setattr(figures, "_run_bq_json", query_fixture)
    monkeypatch.setattr(
        figures,
        "_load_fig3_data",
        lambda: {"mimic": outcome_rows, "eicu": eicu_outcome_rows},
    )
    monkeypatch.setattr(figures, "savefig", capture_and_close)

    figures.fig1_cohort_flowchart()
    figures.fig2_primary_log_pca_heatmap()
    figures.fig3_outcomes_anemia()
    figures.fig_s1_k_selection()
    figures.fig_s2_bootstrap()
    figures.fig_s3_sensitivity_summary()
    figures.fig_s4_k4_refinement()
    figures.fig_s5_pca_loadings()

    assert captured_titles == []
    assert {"a", "b", "c", "d", "e", "f", "g", "h"}.issubset(captured_text)


def test_fig_s2_uses_frozen_aggregate_stability_without_bigquery(monkeypatch) -> None:
    captured: dict[str, object] = {}

    def reject_bigquery(_sql: str) -> list[dict]:
        raise AssertionError("Fig. S2 must not query unavailable resample-level rows")

    def capture_and_close(name: str, **_kwargs: object) -> None:
        figure = plt.gcf()
        captured["name"] = name
        captured["xlabels"] = [axis.get_xlabel() for axis in figure.axes]
        captured["texts"] = [
            text.get_text() for axis in figure.axes for text in axis.texts
        ]
        plt.close(figure)

    monkeypatch.setattr(figures, "_run_bq_json", reject_bigquery)
    monkeypatch.setattr(figures, "savefig", capture_and_close)

    figures.fig_s2_bootstrap()

    assert captured["name"] == "fig_s2_bootstrap.png"
    assert "Adjusted Rand index" in captured["xlabels"]
    assert "200 grouped resamples" in captured["texts"]


def test_fig_s4_uses_frozen_k4_diagnostics_without_unfrozen_crosstab(
    monkeypatch,
) -> None:
    captured: dict[str, object] = {}

    def reject_bigquery(_sql: str) -> list[dict]:
        raise AssertionError("Fig. S4 must not query an unfrozen K3-by-K4 crosstab")

    def capture_and_close(name: str, **_kwargs: object) -> None:
        figure = plt.gcf()
        captured["name"] = name
        captured["ylabels"] = [axis.get_ylabel() for axis in figure.axes]
        captured["texts"] = [
            text.get_text() for axis in figure.axes for text in axis.texts
        ]
        plt.close(figure)

    monkeypatch.setattr(figures, "_run_bq_json", reject_bigquery)
    monkeypatch.setattr(figures, "savefig", capture_and_close)

    figures.fig_s4_k4_refinement()

    assert captured["name"] == "fig_s4_k4_refinement.png"
    assert "Cluster size (%)" in captured["ylabels"]
    assert any(
        text.startswith("Failed frozen rules") for text in captured["texts"]
    )


def test_wilson_interval_matches_known_binomial_example() -> None:
    lower, upper = figures._wilson_interval_percent(events=6, total=100)

    assert lower == pytest.approx(2.78, abs=0.03)
    assert upper == pytest.approx(12.48, abs=0.06)


def test_cohort_flowchart_uses_icm_legible_lettering(monkeypatch) -> None:
    mimic_rows = [
        {"step": step, "admissions": "100", "patients": "90"}
        for step in figures.MIMIC_STEP_LABELS
    ]
    eicu_rows = [
        {"step": step, "unit_stays": "100", "patients": "90"}
        for step in figures.EICU_STEP_LABELS
    ]
    captured_font_sizes: list[float] = []
    captured_text: list[str] = []

    def capture_and_close(_name: str, **_kwargs: object) -> None:
        figure = plt.gcf()
        captured_font_sizes.extend(
            text.get_fontsize() for ax in figure.axes for text in ax.texts
        )
        captured_text.extend(text.get_text() for ax in figure.axes for text in ax.texts)
        plt.close(figure)

    monkeypatch.setattr(
        figures,
        "_load_cohort_flow_data",
        lambda: {"mimic": mimic_rows, "eicu": eicu_rows},
    )
    monkeypatch.setattr(figures, "savefig", capture_and_close)

    figures.fig1_cohort_flowchart()

    assert min(captured_font_sizes) >= 8
    assert not any(text.startswith("Aggregate ICU-stay counts") for text in captured_text)


def test_complementary_suppression_prevents_single_cell_inference() -> None:
    data = np.array(
        [
            [650, 35, 8, 1],
            [20, 340, 15, 9],
            [2, 4, 63, 39],
        ]
    )

    mask = figures._complementary_suppression_mask(data)
    primary = (data > 0) & (data < 10)

    assert np.all(mask[primary])
    assert np.any(mask & ~primary)
    for axis in (0, 1):
        masked_counts = mask.sum(axis=axis)
        assert not np.any(masked_counts == 1)

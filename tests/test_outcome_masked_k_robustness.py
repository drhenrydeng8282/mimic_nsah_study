from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd
import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT_PATH = ROOT / "scripts" / "17_run_outcome_masked_k_robustness.py"
SPEC = importlib.util.spec_from_file_location("outcome_masked_k_robustness", SCRIPT_PATH)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def synthetic_frame() -> pd.DataFrame:
    rng = np.random.default_rng(12)
    n_per_group = 24
    latent = np.repeat(np.arange(5), n_per_group)
    n = len(latent)
    frame = pd.DataFrame({MODULE.SUBJECT_COLUMN: np.arange(n)})
    for index, feature in enumerate(MODULE.FEATURES):
        direction = MODULE.SEVERITY_DIRECTIONS[feature]
        base = 10.0 + direction * latent * (0.6 + index / 20)
        frame[feature] = base + rng.normal(0, 0.25, n)
    frame["creatinine_max_48h"] = frame["creatinine_max_48h"].clip(lower=0.1)
    frame["inr_max_48h"] = frame["inr_max_48h"].clip(lower=0.1)
    return frame


def test_query_selects_only_subject_and_frozen_features() -> None:
    query = MODULE.build_outcome_masked_query(
        "mimic-study-505103.non_traumatic_sah_study.physiology_features_48h"
    )
    lowered = query.lower()
    assert "select *" not in lowered
    assert "hospital_mortality" not in lowered
    assert "icu_mortality" not in lowered
    assert "early_anemia" not in lowered
    assert "transfusion" not in lowered
    assert "subject_id" in lowered
    assert all(feature in query for feature in MODULE.FEATURES)


def test_frame_boundary_rejects_outcome_or_extra_columns() -> None:
    frame = synthetic_frame()
    MODULE.validate_frame_boundary(frame)

    with pytest.raises(ValueError, match="unexpected"):
        MODULE.validate_frame_boundary(frame.assign(hospital_mortality=0))


def test_label_alignment_maximizes_overlap() -> None:
    from scripts.phenotype_stability import align_labels_to_reference

    reference = np.array([1, 1, 2, 2, 3, 3])
    predicted = np.array([3, 3, 1, 1, 2, 2])
    aligned = align_labels_to_reference(reference, predicted)
    assert np.array_equal(aligned, reference)


def test_synthetic_reassessment_emits_only_aggregate_outputs() -> None:
    frame = synthetic_frame()
    outputs = MODULE.run_reassessment(
        frame,
        bootstrap_iterations=2,
        seed_repeats=2,
    )

    assert set(outputs) == {
        "metrics",
        "overall_stability",
        "cluster_stability",
        "multiseed",
        "assignment_margin",
        "centers",
    }
    assert outputs["metrics"]["k"].tolist() == [2, 3, 4, 5]
    for output in outputs.values():
        assert MODULE.SUBJECT_COLUMN not in output.columns
        assert not any(
            forbidden in column.lower()
            for column in output.columns
            for forbidden in MODULE.FORBIDDEN_INPUT_TERMS
        )


def test_reassessment_uses_frozen_kmeans_n_init() -> None:
    source = SCRIPT_PATH.read_text(encoding="utf-8")
    assert "kmeans_n_init=100" in source


def test_aggregate_disclosure_gate_rejects_small_nonzero_cells() -> None:
    MODULE.validate_aggregate_disclosure(
        {"safe": pd.DataFrame({"n": [10, 120], "estimate": [0.1, 0.2]})}
    )
    with pytest.raises(ValueError, match="nonzero count below 10"):
        MODULE.validate_aggregate_disclosure(
            {"unsafe": pd.DataFrame({"n": [9], "estimate": [0.1]})}
        )


def test_frozen_plan_states_non_independence_and_unfavorable_result_rule() -> None:
    plan = MODULE.PLAN_PATH.read_text(encoding="utf-8")
    assert "cannot restore prospective outcome blinding" in plan
    assert "must not be described as independent" in plan
    assert "Results unfavorable to K=3 must be retained and reported." in plan

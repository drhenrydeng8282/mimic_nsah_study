# eICU Exploratory Frozen-Assignment Evaluation Plan and Results

> **Execution status, 2026-08-10:** An authorized analyst exported a versioned,
> access-controlled `DERIVED_SENSITIVE` MIMIC transform bundle and executed the
> fail-closed eICU path without fitting, tuning, or recalibration on eICU. The current
> 539/222/82 results remain unchanged. The private bundle
> is not published, but its SHA-256 hash, source commit/run ID, and BigQuery job
> provenance are recorded in `reproducibility/eicu-validation-results.yaml`.
>
> **APACHE remediation, 2026-08-10:** Historical mixed-IV/IVa summaries remain
> superseded. The corrected APACHE table was verified to restrict to APACHE IVa and
> one result per stay, and the evaluation outputs were rerun. The version-specific aggregate results are now
> reportable as convergent severity characterization, not independent cluster validation.

## Purpose

This document records the exploratory eICU frozen-assignment evaluation for the MIMIC-IV non-traumatic SAH physiological phenotype study:

- what was evaluated;
- why the frozen-assignment design was used;
- how the eICU cohort and variables were built;
- what was improved after the initial evaluation pass;
- what the current assignment-evaluation results show;
- which parts succeeded, which did not, and what still needs improvement.

The reproducible code is:

- `14_create_eicu_external_validation_cohort.sql`
- `scripts/15_run_eicu_external_validation.py`

The BigQuery target dataset is:

- `mimic-study-505103.eicu_sah_validation`

## Why This Validation Strategy

The primary evaluation uses **frozen assignment transport**, not eICU de novo clustering. The 2026-08-10 execution loaded a privately hashed immutable transform artifact and satisfies that computational contract.

In the frozen-assignment evaluation, the MIMIC-IV phenotype model is treated as the development model. The preprocessing rules, imputation medians, transformations, scaling, PCA projection, and phenotype centroids are fixed from MIMIC-IV and then applied directly to eICU. This tests whether an external cohort can be assigned using the MIMIC-derived rule without refitting it on eICU; it does not establish replication of patient-level cluster boundaries.

This is the clinically relevant assignment target. If the model were used prospectively, a clinician would not recluster the entire local database each time a new patient arrived. The patient would be projected into a fixed rule.

De novo clustering in eICU is still useful, but only as a **structural sensitivity analysis**. It asks whether similar physiological groupings emerge when eICU is allowed to define its own cluster boundaries. It does not replace frozen assignment, because it uses the eICU distribution to refit the phenotype geometry.

## Validation Design

### Intended Primary Analysis: Frozen Transport Contract

The transform was exported from the authorized MIMIC derivation run into an access-controlled artifact conforming to `reproducibility/frozen-transform-bundle.schema.json`.

Frozen components:

- MIMIC median imputation;
- `log1p` transformation for creatinine and INR;
- MIMIC StandardScaler mean and SD;
- MIMIC PCA eigenvectors;
- MIMIC phenotype centroids in 3-PC space;
- ordered phenotype labels P1, P2, and P3.

The current evaluation entry point loads those prebuilt parameters and assigns eICU patients to the nearest MIMIC phenotype centroid; it no longer reads MIMIC rows or fits preprocessing during evaluation.

### Sensitivity Robustness

The improved evaluation adds sensitivity analyses that address the main reviewer-facing weaknesses:

- ICU LOS >=48h sensitivity, to reduce concern that a 48-hour feature window is partly unavailable in shorter stays;
- no recorded RBC sensitivity, because eICU transfusion units are heterogeneous and should not be used as a hard primary exclusion;
- strict SAH sensitivity, requiring SAH evidence from diagnosis ICD/text rather than admissionDx-only evidence;
- low-missing and complete-case sensitivity, to test dependence on imputation;
- INR-free transport sensitivity, because INR is the most missing eICU core feature;
- Hb-free anemia sensitivity, because Hb is part of the primary phenotype and anemia adjustment would otherwise be partly circular.
- a 2,000-replicate hospital-cluster bootstrap and leave-one-hospital-out analysis, to assess multicenter dependence and single-hospital influence.

### APACHE Criterion Boundary

The historical workflow attempted to compare transported phenotype order with acute
physiology, APACHE, and predicted-mortality outputs. Audit showed that the extraction
aggregated across APACHE IV and IVa rows, so those historical summaries were superseded.
The 2026-08-10 rerun restricted `apacheversion = 'IVa'` and selected one row per stay by
descending `apachepatientresultsid`. The corrected results are used only as convergent
severity characterization because APACHE shares physiological content and timing with
the clustering features; it is not an independent test of phenotype boundaries.

### De Novo eICU K=3

The eICU cohort is independently imputed, scaled, projected with PCA, and clustered with K-means K=3. These eICU-native labels are compared with frozen transport labels using adjusted Rand index, normalized mutual information, same ordered label rate, silhouette score, and mortality gradient.

This analysis assesses structural reproducibility, not primary external validity.

## eICU Cohort Definition

The eICU evaluation cohort is built from `physionet-data.eicu_crd`.

Inclusion:

- adult patients;
- SAH evidence from eICU `diagnosis` text, ICD-9 code 430, or `apacheadmissiondx`;
- first ICU stay per `uniquepid`;
- ICU length of stay at least 24 hours;
- non-traumatic SAH after excluding trauma/head injury/traumatic diagnosis text;
- no requirement for aneurysm procedure evidence.

Primary feature eligibility:

- eight core features;
- no more than two missing core features.

Massive transfusion is not a hard eICU exclusion because eICU transfusion units are heterogeneous across `infusiondrug` and `intakeoutput`. Recorded RBC exposure is retained for description and sensitivity analysis.

## eICU Feature Mapping

The current eICU extraction uses the same eight core domains as the MIMIC primary model:

| Domain | eICU variable | Source |
| --- | --- | --- |
| Anemia | `hb_min_48h_all` | `lab`, Hgb/hemoglobin |
| Neurologic | `gcs_motor_min_48h` | `nursecharting`, fallback `apacheapsvar.motor` |
| Circulation | `map_min_48h` | `vitalperiodic` and `vitalaperiodic` |
| Circulation | `shock_index_max_48h` | HR matched to nearest periodic/aperiodic SBP within 15 minutes |
| Oxygenation | `spo2_min_48h` | `vitalperiodic.sao2` |
| Renal | `creatinine_max_48h` | `lab.creatinine` |
| Coagulation | `inr_max_48h` | `lab`, `pt - inr` |
| Platelet | `platelet_min_48h` | `lab`, `platelets x 1000` |

All variables use the ICU admission to 48-hour window and clinical range filters.

## Current Frozen-Assignment Evaluation Results

These results were regenerated on August 10, 2026 after dry-running the corrected cohort SQL, aggregate-QC checking its current output tables, and supplying the deterministic private transform bundle to the fail-closed evaluator:

```bash
bq query --use_legacy_sql=false --project_id=mimic-study-505103 --location=US < 14_create_eicu_external_validation_cohort.sql
python scripts/15_run_eicu_external_validation.py --frozen-transform-bundle <authorized-private-bundle>
```

### Cohort Flow

| Step | Unit stays | Patients | Definition |
| --- | ---: | ---: | --- |
| 01 | 2,880 | 2,571 | SAH evidence from diagnosis/admissionDx |
| 02 | 2,863 | 2,554 | age >=18 |
| 03 | 1,314 | 1,158 | exclude traumatic SAH flags |
| 04 | suppressed (patient transition <10) | suppressed (patient transition <10) | first ICU stay per uniquepid |
| 05 | 903 | 903 | ICU LOS >=24h |
| 06 | 843 | 843 | eight core features with <=2 missing |
| 07 | 626 | 626 | frozen assignment + ICU LOS >=48h sensitivity |
| 08 | 819 | 819 | frozen assignment + no recorded RBC 0-48h sensitivity |
| 09 | 605 | 605 | strict SAH sensitivity |
| 10 | 819 | 819 | <=1 missing core feature sensitivity |
| 11 | 428 | 428 | complete-case sensitivity |

### Feature Missingness

The improved shock index extraction reduced shock index missingness from 44.3% in the initial implementation to 1.1%.

| Feature | Total N | Missing N | Missing Rate |
| --- | ---: | ---: | ---: |
| `inr_max_48h` | 903 | 446 | 49.4% |
| `platelet_min_48h` | 903 | 75 | 8.3% |
| `hb_min_48h_all` | 903 | 64 | 7.1% |
| `creatinine_max_48h` | 903 | 31 | 3.4% |
| `shock_index_max_48h` | 903 | 10 | 1.1% |
| `map_min_48h` | 903 | 10 | 1.1% |
| `spo2_min_48h` | 903 | 10 | 1.1% |
| `gcs_motor_min_48h` | 903 | 5 | 0.6% |

Shock index pairing audit:

- 893 patients had at least one matched HR/SBP pair;
- median number of matched pairs was 440;
- mean median pairing gap was 2.83 minutes.

Interpretation: GCS motor and shock index are no longer limiting eICU features. INR remains the dominant measurement limitation.

### Frozen-Transport Outcome Gradient

Pure frozen evaluation assigned all 843 eICU patients from 66 hospitals to one of the three phenotypes.

| Transported phenotype | N | Hospital mortality | ICU mortality | Early anemia, n/N (%) | RBC 0-48h, n/N (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| P1 | 539 | 5.4% | 2.8% | 59/527 (11.2%) | <10/539 (rate suppressed) |
| P2 | 222 | 25.7% | 16.2% | 77/220 (35.0%) | 13/222 (5.9%) |
| P3 | 82 | 42.7% | 29.3% | 47/81 (58.0%) | <10/82 (rate suppressed) |

The mortality gradient is strong and monotonic:

- P1 hospital mortality: 5.4%;
- P2 hospital mortality: 25.7%;
- P3 hospital mortality: 42.7%.

### Transported Phenotype Physiology

| Phenotype | Hb median | GCS motor median | MAP median | Shock index median | SpO2 median | Creatinine median | INR median | Platelet median |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| P1 | 11.9 | 6 | 62.0 | 0.88 | 90.0 | 0.75 | 1.1 | 207.0 |
| P2 | 10.7 | 4 | 51.0 | 1.14 | 92.0 | 0.81 | 1.1 | 202.5 |
| P3 | 9.5 | 4 | 51.5 | 1.26 | 74.5 | 1.54 | 1.5 | 146.0 |

Interpretation: P3 remains a high-risk multisystem phenotype with anemia, hypoxemia, renal dysfunction, higher INR, thrombocytopenia, and high mortality.

### Assignment Quality

| Metric | Value |
| --- | ---: |
| N | 843 |
| Phenotype count | 3 |
| Median nearest-centroid distance | 1.3370 |
| Median assignment margin | 1.0515 |
| Low margin <0.10 | 4.51% |
| Low margin <0.25 | 11.74% |

Interpretation: most eICU assignments are not borderline, although P3 remains the most shifted group.

### Sensitivity Robustness Results

All major transport sensitivities preserved a monotonic hospital mortality gradient.

| Analysis | N | P1 mortality | P2 mortality | P3 mortality | Minimum phenotype N |
| --- | ---: | ---: | ---: | ---: | ---: |
| Primary frozen transport | 843 | 5.4% | 25.7% | 42.7% | 82 |
| ICU LOS >=48h | 626 | 26/378 (6.88%) | 45/186 (24.19%) | 21/62 (33.87%) | 62 |
| No recorded RBC 0-48h | 819 | 29/537 (5.40%) | 54/209 (25.84%) | 29/73 (39.73%) | 73 |
| Strict SAH evidence | 605 | 24/363 (6.61%) | 53/174 (30.46%) | 31/68 (45.59%) | 68 |
| <=1 missing feature | 819 | 28/520 (5.38%) | 57/220 (25.91%) | 32/79 (40.51%) | 79 |
| Complete case | 428 | 18/250 (7.20%) | 40/120 (33.33%) | 25/58 (43.10%) | 58 |
| INR-free transport | 868 | 25/539 (4.64%) | 50/205 (24.39%) | 48/124 (38.71%) | 124 |

Interpretation: all displayed sensitivity analyses preserved crude mortality ordering. The complete-case restriction reduced precision but did not change the direction of the gradient.

### Hospital-Level Robustness

Hospital-clustered percentile intervals used 2,000 replicates in which the 66 hospitals were sampled with replacement and all stays within sampled hospitals were retained.

| Metric | Estimate | Hospital-clustered 95% interval |
| --- | ---: | ---: |
| P1 hospital mortality | 5.38% | 3.68%-7.41% |
| P2 hospital mortality | 25.68% | 20.66%-31.54% |
| P3 hospital mortality | 42.68% | 32.84%-52.44% |
| P2-P1 risk difference | 20.30 percentage points | 14.93-25.91 |
| P3-P1 risk difference | 37.30 percentage points | 26.99-47.39 |

The P1<P2<P3 mortality order was retained in all 66 leave-one-hospital-out analyses. The P2-P1 risk difference ranged from 19.15 to 21.53 percentage points and the P3-P1 difference from 35.13 to 39.42. These analyses address hospital dependence and single-hospital influence without claiming within-hospital replication of phenotype boundaries. Only aggregate robustness outputs were persisted.

### Corrected APACHE IVa Severity Characterization

Of 843 assigned patients, 763 had complete version-specific APACHE IVa outputs. Each
stay contributed one row after the upstream version restriction and deterministic
row selection.

| Measure | P1 (n=495) | P2 (n=197) | P3 (n=71) | Spearman rho |
| --- | ---: | ---: | ---: | ---: |
| Acute physiology score | 27 [21-36] | 49 [32-77] | 67 [46-87] | 0.504 |
| APACHE IVa score | 36 [27-47] | 57 [39-87] | 79 [57-94] | 0.476 |
| Predicted ICU mortality | 3.29% [1.70%-6.28%] | 14.43% [4.01%-45.73%] | 21.83% [8.76%-49.00%] | 0.436 |
| Predicted hospital mortality | 6.37% [3.75%-11.96%] | 23.15% [8.39%-52.76%] | 40.11% [15.93%-58.73%] | 0.440 |

Values are medians [IQR]; all Spearman and Kruskal-Wallis P values were <0.001.
The monotonic pattern provides convergent severity characterization within eICU, not
independent validation of the frozen phenotype boundaries. Historical mixed-version
summaries remain invalid and are not used.

### INR Missingness Audit

| INR missing | N | Primary eligible N | Hospital mortality | Early anemia |
| --- | ---: | ---: | ---: | ---: |
| No | 457 | 453 | 19.0% | 26.6% |
| Yes | 446 | 390 | 9.0% | 16.5% |

Interpretation: INR is not missing completely at random. INR-measured patients are sicker. This is why the INR-free transport sensitivity should remain in the manuscript.

### De Novo eICU Structural Sensitivity

The de novo eICU model was used only to compare patient-level partitions with the
frozen assignments; outcomes were not used to validate, select, or order its clusters.
Rows were aligned by `patientunitstayid` before comparison. Concordance with frozen
transport labels was moderate but incomplete:

| Metric | Value |
| --- | ---: |
| Adjusted Rand Index | 0.6053 |
| Normalized mutual information | 0.5449 |
| Same ordered label rate | 85.5% |
| Silhouette | 0.271 |
| Minimum de novo cluster size | 100 |

Interpretation: the de novo partition showed meaningful structural concordance with the MIMIC-frozen classifier, but agreement was not exact. It remains a structural sensitivity analysis, not validation of or a replacement for the frozen assignment rule.

### Hb-Free Anemia Boundary

Historical eICU Hb-free regression output is not part of the current canonical public
result contract and is not presented as a publication result. The manuscript and ESM
limit anemia-regression inference to the documented MIMIC specification sensitivity.

## What Succeeded

The authorized frozen-transport rerun showed:

- MIMIC-anchored assignment produced a clinically large crude mortality gradient;
- shock index extraction was substantially improved by nearest HR/SBP pairing;
- all prespecified sensitivity analyses preserved the P1-to-P3 mortality ordering;
- hospital-clustered intervals excluded zero for both P2-P1 and P3-P1 differences, and all 66 leave-one-hospital-out analyses retained the mortality order;
- de novo eICU clustering showed moderate agreement with the frozen labels after stay-level alignment;
- corrected APACHE IVa scores and predicted mortality increased across transported phenotypes.

## What Did Not Succeed

The main unsuccessful parts are:

- INR remained highly missing and showed informative missingness;
- complete-case analysis reduced sample size to 428 patients, so complete-case estimates are supportive but less efficient;
- P3 remains a smaller group, so its estimates are directionally strong but less precise;
- de novo agreement was incomplete, and APACHE IVa characterization was available for 763/843 patients rather than the full assigned cohort.

## What Still Needs Improvement

Required reporting and future-analysis steps:

- retain the private bundle under access control and preserve its public hash and execution provenance;
- prespecify hospital-level robustness analyses in a future confirmatory protocol rather than treating the current post-outcome analysis as confirmatory;
- keep INR-free transport as a required sensitivity analysis, not an optional appendix;
- describe de novo clustering as structural sensitivity only, not as successful exact subtype replication;
- report shock index pairing logic explicitly, including the 15-minute HR/SBP window;
- consider a stricter 0-24h version if reviewers focus on post-baseline treatment contamination;
- avoid causal wording for RBC and other process-of-care variables unless time-varying methods are implemented.

## Manuscript Interpretation

Permitted current wording:

> In an authorized pure frozen-assignment execution, eICU data were assigned using a privately hashed MIMIC-derived transform bundle without eICU fitting, tuning, or recalibration. Assigned groups showed monotonic crude hospital mortality. Corrected APACHE IVa severity also increased across groups, providing convergent characterization rather than independent validation of cluster boundaries.

Recommended sensitivity wording:

> The mortality gradient was preserved across LOS >=48h, no-recorded-RBC, strict-SAH, low-missing, complete-case, and INR-free transport analyses. De novo eICU clustering also produced a mortality gradient and showed moderate but incomplete agreement with frozen transport labels; therefore, it was retained as a structural sensitivity analysis rather than used to redefine the phenotypes.

Recommended hospital-robustness wording:

> Hospital-clustered intervals preserved separation between P1 and the higher-risk groups, and the mortality order remained in all 66 leave-one-hospital-out analyses. These analyses address hospital dependence and influence, not within-hospital replication of cluster boundaries.

Recommended limitation:

> INR had substantial and informative eICU missingness, and eICU diagnosis definitions relied partly on diagnosis text and admission diagnosis fields rather than fully harmonized ICD coding. These limitations were addressed using INR-free and strict-SAH sensitivity analyses but should be reported transparently.

## Bottom Line

The eICU results provide a **reproducible exploratory frozen-transport signal, not confirmatory external validation**:

- the frozen MIMIC assignment rule assigned eICU patients into all three phenotypes;
- hospital and ICU mortality increase strongly across transported phenotypes;
- early anemia increased across assigned phenotypes; recorded RBC exposure was sparse and phenotype-specific cells below 10 were suppressed;
- Hb-free sensitivity preserves strong phenotype mortality associations while early anemia remains non-significant;
- multiple robustness analyses preserve the mortality gradient;
- hospital-clustered and leave-one-hospital-out analyses preserve the mortality gradient;
- de novo clustering recovers a risk gradient and moderate partition concordance but does not reproduce exact frozen classifier boundaries;
- APACHE IVa severity provides convergent characterization, not an independent boundary-validation target.

This is best described as a hypothesis-generating cross-database ordering signal. It is not proof of transportable cluster boundaries, a validated classifier, or discrete biological subtype entities.

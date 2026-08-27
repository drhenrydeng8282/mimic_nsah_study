# Electronic Supplementary Material

Journal: Intensive Care Medicine

Article title: Early physiological phenotypes and outcomes in critically ill adults with non-traumatic subarachnoid hemorrhage

Authors: Bin Deng, MD¹†; Muhammad Ehsan²†; Li He, MD¹; Wenwen Wu, PhD³‡; Zhiyong Peng, MD, PhD¹‡

Affiliations: ¹ Department of Critical Care Medicine, Zhongnan Hospital of Wuhan University, 169 Donghu Road, Wuchang District, Wuhan, Hubei 430071, China; ² Department of Neurosurgery, Zhongnan Hospital of Wuhan University, 169 Donghu Road, Wuchang District, Wuhan, Hubei 430071, China; ³ School of Public Health, Hubei University of Medicine, 30 Renmin South Road, Shiyan, Hubei 442000, China.

Author notes: † Bin Deng and Muhammad Ehsan contributed equally and share first authorship. ‡ Co-corresponding authors.

Corresponding author: Zhiyong Peng; co-corresponding author: Wenwen Wu

Email: pengzy5&#64;hotmail.com; wuwenwen108&#64;126.com

The author metadata and order, CRediT roles, institutional ethics approval and informed-consent waiver, funding and competing-interest declarations, and AI-disclosure statements have been confirmed and are recorded in the main manuscript. The author-supplied declarations state that the study received no funding and that the authors have no relevant financial or non-financial interests to disclose. RECORD 1.2/6.2/7.1/22.1 and the local release content are complete, so repository synchronization and tag/release creation can proceed. Journal upload remains pending regeneration of the submission files and independent rereview.

This Electronic Supplementary Material (ESM) accompanies the Intensive Care Medicine-style main manuscript. It provides cohort algorithms, code lists, variable mappings, extended tables, sensitivity analyses, supplementary figures, and reproducibility details.

## ESM 1. Cohort Algorithm and Provenance

### Table S1. MIMIC-IV cohort-flow counts

| Step | Definition | Admissions / index ICU stays | Patients |
|:---|:---|---:|---:|
| 01 | Source SAH admissions | 1,576 | 1,531 |
| 02 | Adult source SAH | 1,576 | 1,531 |
| 03 | Adult non-traumatic SAH; no aneurysm evidence required | suppressed (transition <10) | suppressed (transition <10) |
| 04 | First ICU stay among NSAH hospitalizations | 1,317 | 1,298 |
| 05 | ICU length of stay ≥24 h | 1,212 | 1,197 |
| 06 | Eight core features with ≤2 missing values | 1,186 | 1,173 |
| 07 | Primary analysis after excluding massive early transfusion | 1,186 | 1,173 |
| 08 | Sensitivity cohort: ICU length of stay ≥48 h | 1,005 | 996 |
| 09 | Sensitivity cohort: no recorded RBC transfusion in 0–48 h | 1,162 | 1,149 |

### Table S2. eICU frozen-assignment cohort-flow counts

| Step | Definition | Unit stays | Patients |
|:---|:---|---:|---:|
| 01 | SAH candidate unit stays from diagnosis/admissionDx | 2,880 | 2,571 |
| 02 | Adult patients | 2,863 | 2,554 |
| 03 | Exclude traumatic SAH flags | 1,314 | 1,158 |
| 04 | First ICU stay per unique patient | suppressed (patient transition <10) | suppressed (patient transition <10) |
| 05 | ICU length of stay ≥24 h | 903 | 903 |
| 06 | Eight core features with ≤2 missing values | 843 | 843 |
| 07 | Sensitivity cohort: ICU length of stay ≥48 h | 626 | 626 |
| 08 | Sensitivity cohort: no recorded RBC transfusion in 0–48 h | 819 | 819 |
| 09 | Strict SAH sensitivity definition | 605 | 605 |
| 10 | Low-missing sensitivity: ≤1 missing core feature | 819 | 819 |
| 11 | Complete-case sensitivity | 428 | 428 |

Counts in Tables S1 and S2 are derived from `dist/figures/fig1_cohort_flowchart_data.json`, which was generated from BigQuery intermediate cohort-flow tables. In Table S1, steps 1-3 count hospital admissions and steps 4-9 count the selected first ICU stay within each admission; the same patient may contribute more than one admission. eICU retains one first ICU stay per unique patient.

### Table S3. Cohort, diagnostic, procedure, and transfusion codebook

| Component | MIMIC-IV 3.1 operational rule | eICU-CRD 2.0 operational rule |
|:---|:---|:---|
| SAH candidate | `hosp.diagnoses_icd`: normalized ICD-9 beginning `430` or ICD-10 beginning `I60` | `diagnosis.icd9code` token `430`, `diagnosis.diagnosisstring` containing `subarachnoid`, or `patient.apacheadmissiondx` containing `subarachnoid` |
| Traumatic exclusion | Normalized ICD-10 beginning `S066`, or `d_icd_diagnoses.long_title` containing traumatic SAH after explicitly excluding `nontraumatic` and `non-traumatic` text | `diagnosisstring` or `apacheadmissiondx` containing `traumatic`, `trauma`, `head injury`, or `skull fracture` |
| Adult and ICU rule | Age at least 18 years; one first ICU stay within each SAH hospitalization; ICU length of stay at least 24 h | Parsed age at least 18 years (`> 89` mapped to 90); first `unitvisitnumber`/`patientunitstayid` per `uniquepid`; unit-discharge offset at least 1,440 min |
| MIMIC evidence level 1 | SAH code with no level-2 or level-3 evidence | Not used |
| MIMIC evidence level 2 | ICD-9 `430` or ICD-10 `I60.0`-`I60.6`, without level-3 procedure evidence | Not used |
| MIMIC evidence level 3 | SAH code plus a procedure whose MIMIC-IV 3.1 dictionary title contains `aneurysm` and `clip`, `coil`, `embol`, or `repair`, or contains both `endovascular` and `embol` | Not used |
| Higher-specificity etiologic-evidence sensitivity | MIMIC evidence level at least 2, ruptured-aneurysmal SAH flag, or aneurysm-securing procedure evidence; N=763 | Traumatic flag absent and SAH evidence from diagnosis ICD or diagnosis-table text rather than admission-diagnosis text alone; N=605 |
| Aneurysm diagnosis descriptor | Normalized ICD-9 `4373` or ICD-10 beginning `I671`; these identify unruptured aneurysm and were descriptors, not required evidence for primary NSAH inclusion | Not available as a harmonized descriptor |
| RBC exposure, 0-48 h | `icu.inputevents` itemids `225795` or `226368`, positive amount, status other than `Rewritten`; massive early transfusion was at least 5 recorded events or units in 0-24 h | Text search `\brbc\b|red blood|packed red|prbc` across `infusiondrug.drugname` and `intakeoutput` path/label/value; amounts and units were not harmonized, so only recorded any/none exposure was used |

The primary NSAH algorithms intentionally did not require aneurysm diagnosis or aneurysm-securing procedure evidence. The MIMIC procedure rule was reproducible against the versioned dictionary but dynamically selected matching codes; the emitted code list was not retained in the public aggregate bundle and should not be represented as an enumerated frozen list. Neither database-specific cohort algorithm underwent manual chart-review validation. The MIMIC higher-specificity etiologic-evidence subset includes ICD-9 `430`, which is not aneurysm-specific; this subset is therefore an etiologic sensitivity analysis, not a validated aSAH phenotype.

## ESM 2. Variable Mapping and Preprocessing

### Table S4. MIMIC-IV core physiological feature extraction

| Feature | Versioned source and raw field(s) | Valid-value rule | Stay-level aggregation and unit | Primary preprocessing |
|:---|:---|:---|:---|:---|
| `gcs_motor_min_48h` | `physionet-data.mimiciv_3_1_derived.gcs`; `gcs_motor` | 1-6; a row was retained if total GCS was 3-15 or motor was 1-6 | Minimum in [0,48) h; score | Z-score |
| `map_min_48h` | `physionet-data.mimiciv_3_1_derived.vitalsign`; `COALESCE(mbp, mbp_ni)` | 30-200 mmHg | Minimum in [0,48) h; mmHg | Z-score |
| `shock_index_max_48h` | Same `vitalsign`; heart rate 30-220/min and `COALESCE(sbp, sbp_ni)` 50-260 mmHg | HR/SBP retained from the nearest SBP within a maximum 30-min absolute gap; ratio 0.1-5 | Maximum in [0,48) h; dimensionless | Z-score |
| `spo2_min_48h` | Same `vitalsign`; `spo2` | 50%-100% | Minimum in [0,48) h; % | Z-score |
| `creatinine_max_48h` | `physionet-data.mimiciv_3_1_derived.chemistry`; `creatinine` | 0.1-20 mg/dL | Maximum in [0,48) h; mg/dL | log1p, then Z-score |
| `inr_max_48h` | `hosp.labevents` joined to `hosp.d_labitems` labels containing `inr` in blood | 0.5-20 | Maximum in [0,48) h; dimensionless | log1p, then Z-score |
| `hb_min_48h_all` | `physionet-data.mimiciv_3_1_derived.complete_blood_count`; `hemoglobin` | >3 and <25 g/dL | Minimum in [0,48) h; g/dL | Z-score |
| `platelet_min_48h` | Same `complete_blood_count`; `platelet` | 10-1,000 x10^3/µL | Minimum in [0,48) h; x10^3/µL | Z-score |

### Table S5. eICU-to-MIMIC feature crosswalk and known measurement differences

| Feature | eICU source and field(s) | eICU extraction rule | Difference from MIMIC contract |
|:---|:---|:---|:---|
| `gcs_motor_min_48h` | `physionet-data.eicu_crd.nursecharting`; motor numeric/text mappings, with `apacheapsvar.motor` fallback | Minimum charted motor in [0,48) h; text mapped to 1-6 | APACHE fallback has no event offset in this extraction and represents first-day summary data rather than a directly time-stamped observation |
| `map_min_48h` | `physionet-data.eicu_crd.vitalperiodic` (`systemicmean`) and `physionet-data.eicu_crd.vitalaperiodic` (`noninvasivemean`) | Minimum across periodic and aperiodic values in [0,48) h; 20-200 mmHg | Lower validity bound was 20 rather than 30 mmHg; source mix differs |
| `shock_index_max_48h` | Periodic heart rate plus nearest periodic or aperiodic systolic pressure | HR 20-250/min, SBP 40-300 mmHg; nearest SBP within a maximum 15-min gap; maximum ratio | Pairing tolerance was 15 min rather than the MIMIC maximum 30-min gap |
| `spo2_min_48h` | `physionet-data.eicu_crd.vitalperiodic` (`sao2`) | Minimum in [0,48) h; 40%-100% | Lower validity bound was 40% rather than 50%; periodic interface only |
| `creatinine_max_48h` | `physionet-data.eicu_crd.lab`; `labname='creatinine'` | Maximum in [0,48) h; 0.1-20 | Numeric units were assumed from the named eICU lab interface and were not formally harmonized against MIMIC assay/unit metadata |
| `inr_max_48h` | Same `lab`; `labname='pt - inr'` | Maximum in [0,48) h; 0.5-20 | High pre-eligibility missingness (49.4%) and site-dependent interface availability |
| `hb_min_48h_all` | Same `lab`; `labname` equal to `hgb` or `hemoglobin` | Minimum in [0,48) h; 3-25 | Units were assumed to be g/dL and were not formally harmonized against MIMIC assay/unit metadata |
| `platelet_min_48h` | Same `lab`; `platelets`, `platelet x 1000`, or `platelets x 1000` | Minimum in [0,48) h; 5-1,500 | Wider validity range than MIMIC; numeric units were not formally harmonized |

The crosswalk records the implemented source interfaces and range rules, but measurement-count distributions were not retained in the public aggregate artifact set. Consequently, differences in within-stay sampling intensity between databases or phenotypes could not be quantified from the preserved review artifacts and remain a source of measurement non-equivalence.

All feature windows were anchored at ICU admission/unit admission and used a half-open [0,48 h) interval. MIMIC-derived imputation medians, means/standard deviations, log1p transformations, PCA loadings, and centroids were applied unchanged in eICU. Feature-level valid measurement counts were computed upstream, but their distributions were not retained in the public aggregate contract; consequently, measurement-frequency comparability is not reported and remains a limitation rather than an assumed equivalence.

Missing values were imputed using MIMIC-IV derivation-cohort medians. Before eICU evaluation, MIMIC-IV medians, scaler parameters, PCA loadings, and K-means centroids were exported to a versioned `DERIVED_SENSITIVE` transform bundle. The fail-closed evaluation entry point loaded this bundle without fitting, tuning, or recalibration on eICU. The private bundle is not distributed publicly; its SHA-256 hash and execution provenance are recorded in the reproducibility metadata.

### Table S6. Feature availability and data quality

| Feature | MIMIC missing N (N=1,186) | MIMIC missing % | eICU missing N (N=903 before feature-completeness eligibility) | eICU missing % |
|:---|---:|---:|---:|---:|
| `inr_max_48h` | 65 | 5.48% | 446 | 49.4% |
| `creatinine_max_48h` | 1 | 0.08% | 31 | 3.4% |
| `platelet_min_48h` | 0 | 0.00% | 75 | 8.3% |
| `hb_min_48h_all` | 0 | 0.00% | 64 | 7.1% |
| `shock_index_max_48h` | 0 | 0.00% | 10 | 1.1% |
| `map_min_48h` | 0 | 0.00% | 10 | 1.1% |
| `spo2_min_48h` | 0 | 0.00% | 10 | 1.1% |
| `gcs_motor_min_48h` | 0 | 0.00% | 5 | 0.6% |

Among the 843 patients who passed eICU feature-completeness eligibility, 390 (46.3%) had missing INR and received the frozen MIMIC-derived median. The INR-free sensitivity expanded eligibility to 868 patients.

### Table S7. Principal component loadings for the standardized feature space

| Physiological feature | PC1 loading | PC2 loading | PC3 loading |
|:----------------------|------------:|------------:|------------:|
| Hemoglobin min        |      -0.340 |      -0.430 |      -0.100 |
| GCS motor min         |      -0.370 |       0.020 |      -0.490 |
| MAP min               |      -0.300 |       0.410 |      -0.250 |
| Shock index max       |       0.410 |      -0.390 |       0.260 |
| SpO2 min              |      -0.190 |       0.510 |       0.670 |
| Creatinine max        |       0.410 |       0.080 |      -0.190 |
| INR max               |       0.420 |       0.170 |      -0.290 |
| Platelets min         |      -0.310 |      -0.450 |       0.230 |

## ESM 3. Extended Tables

Cohort characteristics, physiological profiles, adjusted associations, external frozen-assignment summaries, sensitivity analyses, and stability metrics are presented sequentially in Tables S8-S16.

### Table S8. MIMIC-IV cohort characteristics, early interventions, and outcomes

| Characteristic | Overall (N=1,186) | P1 (n=694) | P2 (n=384) | P3 (n=108) | Global P value |
|:---|:--:|:--:|:--:|:--:|:--:|
| **Demographics** |  |  |  |  |  |
| Age, median [IQR], years | 61.0 [50.0–71.0] | 59.5 [49.0–70.0] | 62.0 [52.0–75.0] | 62.5 [48.0–70.0] | 0.026 |
| Female sex, n (%) | 665 (56.1%) | 393 (56.6%) | 234 (60.9%) | 38 (35.2%) | <0.001 |
| White race, n (%) | 696 (58.7%) | 449 (64.7%) | 191 (49.7%) | 56 (51.9%) | <0.001 |
| Black race, n (%) | 89 (7.5%) | 50 (7.2%) | 29 (7.6%) | 10 (9.3%) |  |
| Other race, n (%) | 173 (14.6%) | 95 (13.7%) | 56 (14.6%) | 22 (20.4%) |  |
| Unknown race, n (%) | 228 (19.2%) | 100 (14.4%) | 108 (28.1%) | 20 (18.5%) |  |
| **Admission details** |  |  |  |  |  |
| Emergency admission, n (%) | 830 (70.0%) | 469 (67.6%) | 307 (79.9%) | 54 (50.0%) | <0.001 |
| Observation admission, n (%) | 190 (16.0%) | 140 (20.2%) | 35 (9.1%) | 15 (13.9%) |  |
| Urgent admission, n (%) | 121 (10.2%) | 66 (9.5%) | 26 (6.8%) | 29 (26.9%) |  |
| Other admission types, n (%) | 45 (3.8%) | 19 (2.7%) | 16 (4.2%) | 10 (9.3%) |  |
| **Etiology and evidence** |  |  |  |  |  |
| NSAH evidence level 1, n (%) | 423 (35.7%) | 252 (36.3%) | 99 (25.8%) | 72 (66.7%) | <0.001 |
| NSAH evidence levels 2-3, n (%) | 763 (64.3%) | 442 (63.7%) | 285 (74.2%) | 36 (33.3%) |  |
| Aneurysm diagnosis, n (%) | 87 (7.3%) | Not shown | Not shown | Not shown | 0.157 |
| Aneurysm-securing procedure, n (%) | 234 (19.7%) | Not shown | Not shown | Not shown | <0.001 |
| **ICU interventions (0–48 h)** |  |  |  |  |  |
| Nimodipine, n (%) | 675 (56.9%) | 432 (62.2%) | 226 (58.9%) | 17 (15.7%) | <0.001 |
| EVD or ICP monitoring, n (%) | 322 (27.2%) | 119 (17.1%) | 188 (49.0%) | 15 (13.9%) | <0.001 |
| Vasopressor use, n (%) | 252 (21.2%) | 43 (6.2%) | 154 (40.1%) | 55 (50.9%) | <0.001 |
| Mechanical ventilation, n (%) | 431 (36.3%) | 120 (17.3%) | 249 (64.8%) | 62 (57.4%) | <0.001 |
| Fluid balance, median [IQR], L | 1.38 [-0.45–2.96] | 0.94 [-0.65–2.26] | 2.26 [0.22–3.79] | 2.41 [-0.04–6.19] | <0.001 |
| CRRT, n (%) | 10 (0.8%) | 0 (0%) | <10 | <10 | Not reported |
| **Outcomes** |  |  |  |  |  |
| In-hospital mortality, n (%) | 235 (19.81%) | 44 (6.34%) | 125 (32.55%) | 66 (61.11%) | <0.001 |
| ICU mortality, n (%) | 182 (15.35%) | 25 (3.60%) | 102 (26.56%) | 55 (50.93%) | <0.001 |
| Early anemia (0–48 h), n (%) | 315 (26.56%) | 84 (12.10%) | 159 (41.41%) | 72 (66.67%) | <0.001 |
| RBC transfusion (0-48 h), n (%) | 24 (2.02%) | <10 | 13 (3.39%) | <10 | Not reported |
| ICU LOS, median [IQR], days | 6.96 [2.88–13.41] | 6.38 [2.71–10.50] | 10.56 [3.83–17.50] | 5.38 [2.10–12.19] | <0.001 |
| Hospital LOS, median [IQR], days | 11.60 [6.42–19.91] | 9.94 [6.51–15.24] | 15.85 [6.70–24.79] | 13.31 [3.46–28.29] | <0.001 |

Values are median [IQR] or n (%). Continuous variables were compared with the Kruskal-Wallis test. Categorical variables were compared with the chi-square test when expected cell counts were adequate. P values are two-sided, global, not adjusted for multiplicity, and displayed once per variable. P values for CRRT and RBC transfusion are not reported because of sparse expected cell counts; no exact or Monte Carlo replacement test was performed. Sparse admission and NSAH-evidence categories were combined. Phenotype-specific aneurysm cells were not shown because publishing the overall and remaining cells would permit recovery of a count below 10. This is a descriptive cohort table spanning demographics, etiology, same-window interventions, and outcomes; it is not a pretreatment baseline table. CRRT, continuous renal replacement therapy; EVD, external ventricular drain; ICP, intracranial pressure; ICU, intensive care unit; IQR, interquartile range; LOS, length of stay; NSAH, non-traumatic subarachnoid hemorrhage; RBC, red blood cell.

### Table S9. Early physiological profiles of identified phenotypes

| Physiological variable (0–48 h) | Overall (N=1,186) | P1 (n=694) | P2 (n=384) | P3 (n=108) | Global P value |
|:---|:--:|:--:|:--:|:--:|:--:|
| Hemoglobin min, g/dL | 11.10 [9.80–12.40] | 11.70 [10.80–12.80] | 10.25 [9.10–11.50] | 8.85 [7.38–10.43] | <0.001 |
| GCS motor min | 5.00 [1.00–6.00] | 6.00 [5.00–6.00] | 1.00 [1.00–4.00] | 1.00 [1.00–5.00] | <0.001 |
| MAP min, mmHg | 61.00 [54.00–67.00] | 64.00 [58.00–70.00] | 58.00 [51.00–63.00] | 55.00 [47.50–61.00] | <0.001 |
| Shock index max | 0.88 [0.77–1.05] | 0.82 [0.73–0.92] | 1.00 [0.87–1.17] | 1.16 [0.93–1.42] | <0.001 |
| SpO2 min, % | 92.00 [90.00–94.00] | 92.00 [90.00–94.00] | 93.50 [92.00–96.00] | 88.50 [78.00–92.00] | <0.001 |
| Creatinine max, mg/dL | 0.80 [0.70–1.10] | 0.80 [0.60–0.90] | 0.90 [0.70–1.10] | 1.90 [1.18–3.20] | <0.001 |
| INR max | 1.20 [1.10–1.30] | 1.10 [1.10–1.20] | 1.20 [1.10–1.30] | 1.80 [1.40–2.30] | <0.001 |
| Platelets min, ×10³/µL | 188.0 [150.0–232.0] | 204.0 [169.25–245.0] | 174.0 [140.0–213.5] | 92.0 [40.75–160.25] | <0.001 |

Values are available-case medians [IQR] before imputation. P values are two-sided Kruskal-Wallis tests, are global across the three phenotypes, and were not adjusted for multiplicity. Because these eight variables constructed the clusters, the displayed group differences are construct-induced descriptions of the fitted solution and are not independent validation. GCS, Glasgow Coma Scale; INR, international normalized ratio; IQR, interquartile range; MAP, mean arterial pressure; SpO2, peripheral oxygen saturation.

### Table S10. Implemented exploratory logistic regression for in-hospital mortality

| Variable              |    aOR (95% CI)     | Wald P value |
|:----------------------|:-------------------:|:------------:|
| Phenotype 2 vs P1     |  7.59 (5.07–11.36)  |   <0.001    |
| Phenotype 3 vs P1     | 21.21 (12.08–37.26) |   <0.001    |
| Early anemia          |  0.99 (0.68–1.44)   |    0.955     |
| Age, per year         |  1.03 (1.02–1.04)   |   <0.001    |
| Male sex              |  1.21 (0.86–1.70)   |    0.274     |
| Aneurysm diagnosis    |  0.52 (0.24–1.14)   |    0.101     |
| NSAH evidence level 2 |  0.88 (0.60–1.29)   |    0.499     |
| NSAH evidence level 3 |  0.65 (0.38–1.09)   |    0.102     |
| Emergency admission   |  2.13 (0.75–6.06)   |    0.156     |
| Observation admission |  1.81 (0.59–5.54)   |    0.298     |
| Urgent admission      |  3.38 (1.11–10.33)  |    0.033     |

aOR denotes adjusted odds ratio; CI, confidence interval; NSAH, non-traumatic subarachnoid hemorrhage. Reference categories were P1, female sex, elective or surgical admission, NSAH evidence level 1, no aneurysm diagnosis, and no early anemia. The implemented model included phenotype, age, sex, admission type, NSAH evidence level, aneurysm diagnosis, and early anemia. The formula was documented after outcome access. Reported p-values were two-sided and not adjusted for multiplicity, and confidence intervals used stay-level model covariance rather than `subject_id`-clustered covariance. A frozen process-of-care model is retained in the reproducibility output but is not presented as an inferential result: it included same-window treatment variables, NSAH evidence level, and an aneurysm-securing indicator that exactly duplicated evidence level 3, leaving those etiology coefficients non-estimable.

### Supplementary Note 1. Time-to-event analysis boundary

Cox estimates are not reported because phenotype assignment uses measurements collected during 0-48 h while deaths can occur during that same interval. Starting follow-up at ICU admission would therefore use future-informed phenotype assignments, and treating live discharge as non-informative censoring would not address the competing-event structure. The submitted analysis is limited to descriptive associations with in-hospital mortality. A future survival analysis would require a fixed landmark after phenotype ascertainment and an explicitly defined competing-risk estimand.

### Table S11. Exploratory eICU frozen-assignment cohort characteristics and outcomes

| Characteristic | Overall (N=843) | P1 (n=539) | P2 (n=222) | P3 (n=82) |
|:---|:--:|:--:|:--:|:--:|
| Age, median [IQR], years | 58.0 [48.0–69.0] | 57.0 [48.0–68.0] | 59.5 [49.0–71.8] | 60.5 [51.3–71.8] |
| Hemoglobin min, median [IQR], g/dL (available n) | 11.4 [10.2–12.6] (828) | 11.9 [10.9–13.1] (527) | 10.7 [9.4–11.7] (220) | 9.5 [7.9–11.3] (81) |
| GCS motor min | 6.0 [4.0–6.0] | 6.0 [6.0–6.0] | 4.0 [1.0–6.0] | 4.0 [1.0–6.0] |
| MAP min, mmHg | 58.0 [51.0–66.0] | 62.0 [56.0–69.0] | 51.0 [40.3–58.0] | 51.5 [38.3–61.0] |
| Shock index max | 0.95 [0.81–1.14] | 0.88 [0.77–1.01] | 1.14 [0.98–1.37] | 1.26 [0.97–1.66] |
| SpO2 min, % | 90.0 [85.0–93.0] | 90.0 [85.0–93.0] | 92.0 [87.0–95.0] | 74.5 [58.3–84.8] |
| Creatinine max, mg/dL | 0.80 [0.63–1.02] | 0.75 [0.60–0.94] | 0.82 [0.65–1.10] | 1.54 [1.05–2.54] |
| INR max | 1.10 [1.00–1.20] | 1.10 [1.00–1.12] | 1.10 [1.00–1.20] | 1.50 [1.20–1.74] |
| Platelets min, ×10³/µL | 202.0 [163.0–241.0] | 207.0 [175.8–248.0] | 202.5 [163.8–233.3] | 146.0 [96.0–202.0] |
| Acute physiology score, median [IQR] (available n) | 33.0 [23.0–50.5] (763) | 27.0 [21.0–36.0] (495) | 49.0 [32.0–77.0] (197) | 67.0 [46.0–87.0] (71) |
| APACHE IVa score, median [IQR] (available n) | 42.0 [30.0–60.0] (763) | 36.0 [27.0–47.0] (495) | 57.0 [39.0–87.0] (197) | 79.0 [57.0–94.0] (71) |
| APACHE IVa predicted ICU mortality, %, median [IQR] (available n) | 4.60 [2.14–16.00] (763) | 3.29 [1.70–6.28] (495) | 14.43 [4.01–45.73] (197) | 21.83 [8.76–49.00] (71) |
| APACHE IVa predicted hospital mortality, %, median [IQR] (available n) | 8.68 [4.40–24.80] (763) | 6.37 [3.75–11.96] (495) | 23.15 [8.39–52.76] (197) | 40.11 [15.93–58.73] (71) |
| Early anemia (0-48 h), n/N (%) | 183/828 (22.1%) | 59/527 (11.2%) | 77/220 (35.0%) | 47/81 (58.0%) |
| RBC transfusion (0-48 h), n/N (%) | 24/843 (2.8%) | <10/539 (rate suppressed) | 13/222 (5.9%) | <10/82 (rate suppressed) |
| Hospital mortality, n/N (%) | 121/843 (14.35%) | 29/539 (5.38%) | 57/222 (25.68%) | 35/82 (42.68%) |
| ICU mortality, n/N (%) | 75/843 (8.90%) | 15/539 (2.78%) | 36/222 (16.22%) | 24/82 (29.27%) |

Continuous values are available-case medians [IQR] before frozen MIMIC-derived median imputation. Early-anemia percentages use patients with an observed hemoglobin value as the denominator; 15/843 patients had no observed hemoglobin and were not classified for this descriptive anemia outcome. INR was available for 453 patients. Phenotype-specific RBC event counts below 10 and their rates are suppressed. APACHE-related rows use one APACHE IVa result per stay, selected upstream by the latest `apachepatientresultsid` after restricting `apacheversion = 'IVa'`; 763/843 assigned stays had all four displayed outputs. APACHE IVa score increased across P1–P3 (Spearman rho=0.476), as did acute physiology score (rho=0.504), predicted ICU mortality (rho=0.436), and predicted hospital mortality (rho=0.440); all Spearman and Kruskal-Wallis P values were <0.001. These are convergent severity characterizations within the eICU assignment cohort, not independent evidence that phenotype boundaries replicated. Historical mixed-IV/IVa summaries are superseded. APACHE, Acute Physiology and Chronic Health Evaluation; GCS, Glasgow Coma Scale; ICU, intensive care unit; INR, international normalized ratio; IQR, interquartile range; MAP, mean arterial pressure; RBC, red blood cell; SpO2, peripheral oxygen saturation.

### Table S12. eICU hospital-level robustness

| Metric | Estimate | Hospital-clustered 95% percentile interval |
|:---|---:|:--:|
| P1 hospital mortality | 5.38% | 3.68%-7.41% |
| P2 hospital mortality | 25.68% | 20.66%-31.54% |
| P3 hospital mortality | 42.68% | 32.84%-52.44% |
| P2-P1 risk difference | 20.30 percentage points | 14.93-25.91 |
| P3-P1 risk difference | 37.30 percentage points | 26.99-47.39 |

Intervals used 2,000 bootstrap replicates with hospitals sampled with replacement and all stays in sampled hospitals retained (`random_seed=42`). In leave-one-hospital-out analysis, the P1<P2<P3 mortality order was retained after every hospital omission (66/66); P2-P1 ranged from 19.15 to 21.53 percentage points and P3-P1 from 35.13 to 39.42. Only aggregate results were retained.

### Table S13. Complete sensitivity and structural-replication summary

| Analysis | N | Hospital deaths/group n (%) | ARI versus working primary partition | Status or limitation |
|:---|---:|:---|:--:|:---|
| MIMIC primary log-PCA K=3 | 1,186 | P1 44/694 (6.34%); P2 125/384 (32.55%); P3 66/108 (61.11%) | Reference | Working exploratory resolution |
| MIMIC raw standardized 8-variable K-means | 1,186 | P1 49/742 (6.60%); P2 147/385 (38.18%); P3 39/59 (66.10%) | 0.7407, full cohort | Sensitivity pipeline without log-PCA |
| MIMIC hierarchical clustering comparison | 1,186 | Not separately summarized | 0.6847, full cohort | Agreement of primary log-PCA K-means with agglomerative clustering; outcome summaries were not retained separately |
| MIMIC add-total-GCS alternative | 1,186 | P1 42/700 (6.00%); P2 154/426 (36.15%); P3 39/60 (65.00%) | 0.6139, full cohort | Added total GCS to motor GCS and the other seven variables |
| MIMIC total-GCS-only alternative | 1,186 | P1 67/661 (10.14%); P2 126/459 (27.45%); P3 42/66 (63.64%) | 0.3813, full cohort | Replaced motor GCS with total GCS |
| MIMIC GCS-grade alternative | 1,186 | P1 80/718 (11.14%); P2 80/338 (23.67%); P3 75/130 (57.69%) | 0.2631, full cohort | Replaced motor GCS with the derived GCS grade |
| MIMIC log-PCA complete case | 1,120 | P1 43/658 (6.53%); P2 118/351 (33.62%); P3 67/111 (60.36%) | 0.9415, subset | Primary transform family refitted without median imputation |
| MIMIC raw standardized complete case | 1,120 | P1 45/689 (6.53%); P2 142/368 (38.59%); P3 41/63 (65.08%) | 0.7492, subset | Raw-space sensitivity without median imputation |
| MIMIC higher-specificity etiologic-evidence subgroup | 763 | P1 25/436 (5.73%); P2 86/279 (30.82%); P3 25/48 (52.08%) | 0.8235, subset | Etiologic-evidence sensitivity; includes nonspecific ICD-9 `430` and is not a validated aSAH phenotype |
| MIMIC ICU LOS at least 48 h | 1,005 | P1 35/587 (5.96%); P2 95/325 (29.23%); P3 54/93 (58.06%) | 0.8604, subset | Full preprocessing and clustering pipeline refitted in the subset |
| MIMIC no RBC 0-48 h | 1,162 | P1 42/675 (6.22%); P2 117/374 (31.28%); P3 70/113 (61.95%) | 0.9268, subset | Full preprocessing and clustering pipeline refitted in the subset |
| MIMIC include massive transfusion | 1,186 | P1 44/694 (6.34%); P2 125/384 (32.55%); P3 66/108 (61.11%) | 1.0000, subset | Added no otherwise eligible stays |
| MIMIC Hb-free clustering | 1,186 | P1 50/772 (6.48%); P2 136/337 (40.36%); P3 49/77 (63.64%) | 0.6202, full cohort | Post hoc; hemoglobin became a downstream descriptor only |
| MIMIC INR-free clustering | 1,186 | P1 43/712 (6.04%); P2 136/387 (35.14%); P3 56/87 (64.37%) | 0.7229, full cohort | INR became a downstream descriptor only |
| MIMIC 0-24 h log-PCA | 1,186 | P1 49/713 (6.87%); P2 124/355 (34.93%); P3 62/118 (52.54%) | 0.6974, full cohort | Same domains and transform family over [0,24) h |
| MIMIC K=4 exploratory resolution | 1,186 | P1 45/729 (6.17%); P2 144/379 (37.99%); P3 24/39 (61.54%); P4 22/39 (56.41%) | Not directly comparable across K | Exploratory higher resolution; two 39-stay groups |
| MIMIC GMM/LPA approximation | 1,186 | P1 40/690 (5.80%); P2 108/327 (33.03%); P3 87/169 (51.48%) | 0.6958, full cohort | K=3 full-covariance GMM entropy 0.724; best BIC favored K=4, so the upgrade rule was not met |
| eICU primary frozen assignment | 843 | P1 29/539 (5.38%); P2 57/222 (25.68%); P3 35/82 (42.68%) | Not an ARI comparison | Pure application of frozen MIMIC preprocessing and centroids; no eICU fitting |
| eICU ICU LOS at least 48 h | 626 | P1 26/378 (6.88%); P2 45/186 (24.19%); P3 21/62 (33.87%) | Not an ARI comparison | Frozen transport restricted to ICU stays observed for at least 48 h |
| eICU no recorded RBC 0-48 h | 819 | P1 29/537 (5.40%); P2 54/209 (25.84%); P3 29/73 (39.73%) | Not an ARI comparison | Frozen transport excluding recorded 0-48 h RBC exposure |
| eICU strict SAH | 605 | P1 24/363 (6.61%); P2 53/174 (30.46%); P3 31/68 (45.59%) | Not an ARI comparison | Requires diagnosis ICD/text evidence rather than admission-diagnosis text alone |
| eICU INR-free frozen assignment | 868 | P1 25/539 (4.64%); P2 50/205 (24.39%); P3 48/124 (38.71%) | Not an ARI comparison | Used the separate frozen MIMIC INR-free transform |
| eICU low-missing frozen assignment | 819 | P1 28/520 (5.38%); P2 57/220 (25.91%); P3 32/79 (40.51%) | Not an ARI comparison | Eight-feature frozen transport restricted to ≤1 missing feature |
| eICU complete-case frozen assignment | 428 | P1 18/250 (7.20%); P2 40/120 (33.33%); P3 25/58 (43.10%) | Not an ARI comparison | Eight-feature frozen transport restricted to complete cases |
| eICU de novo K-means structural sensitivity | 843 | P1 26/455 (5.71%); P2 53/288 (18.40%); P3 42/100 (42.00%) | 0.6053, full eICU cohort | Moderate partition concordance with frozen assignments (NMI 0.5449; same ordered label 85.5%); not exact boundary replication and not a replacement for frozen transport |

ARI is the adjusted Rand index and is invariant to label permutations. “Full cohort” compares partitions across all 1,186 MIMIC stays; “subset” compares only overlapping eligible stays. The eICU de novo comparison was joined by `patientunitstayid` before ARI/NMI calculation; mortality was not used to select K, fit clusters, or order labels. LOS, length of stay; NMI, normalized mutual information; RBC, red blood cell.

### Table S14. Sensitivity of the adjusted anemia-mortality association to phenotype specification

| Phenotype specification used for adjustment | Early-anemia aOR (95% CI) | Wald P value | Interpretation |
|:---|:--:|:--:|:---|
| Primary phenotypes including minimum hemoglobin | 0.99 (0.68–1.44) | 0.955 | Potential overadjustment because hemoglobin informed both phenotype assignment and anemia status |
| Phenotypes re-derived without hemoglobin | 1.54 (1.06–2.22) | 0.022 | Association differed after removal of hemoglobin from phenotype derivation |

Both models included early anemia and adjusted for phenotype, age, sex, admission type, NSAH evidence level, and aneurysm diagnosis; phenotype assignment differed as shown in the first column. These post-outcome exploratory estimates used stay-level model covariance, and p-values were not adjusted for multiplicity. The differing estimates indicate sensitivity to phenotype specification and do not establish an independent prognostic or causal effect of anemia.

### Table S15. Outcome-masked structural reassessment across candidate K

| K | Silhouette | Smallest cluster, n (%) | Bootstrap ARI, median | Aligned cluster Jaccard medians | Minimum ARI across 100 alternative seeds | Structurally admissible under frozen rules |
|---:|---:|---:|---:|:---|---:|:--:|
| 2 | 0.446 | 257 (21.7%) | 0.925 | 0.979, 0.924 | 0.989 | Yes |
| 3 | 0.333 | 108 (9.1%) | 0.866 | 0.947, 0.870, 0.864 | 1.000 | Yes |
| 4 | 0.341 | 57 (4.8%) | 0.826 | 0.927, 0.817, 0.669, 0.791 | 0.976 | No |
| 5 | 0.252 | 44 (3.7%) | 0.482 | 0.651, 0.127, 0.647, 0.595, 0.704 | 0.994 | No |

The reassessment was frozen before execution and restricted its input to `subject_id` and the eight clustering features. Each K used 200 patient-grouped full-pipeline bootstrap resamples. Structural admissibility required a smallest reference cluster of at least 5%, median bootstrap ARI ≥0.70, and median aligned Jaccard ≥0.75 for every cluster. These were diagnostic rules, not an automatic selector. K=2 and K=3 both passed; K=2 had the higher silhouette and bootstrap ARI, whereas K=3 provided the working clinically interpretable resolution reported in the manuscript. Because the analysis team had accessed outcomes before this outcome-masked rerun, it does not restore prospective outcome blinding and is not an independent reassessment.

### Table S16. Detailed stability and assignment diagnostics for the working K=3 resolution

| Metric | Estimate |
|:---|---:|
| Bootstrap ARI, mean | 0.856 |
| Bootstrap ARI, median (Q1–Q3) | 0.866 (0.813–0.907) |
| Out-of-bootstrap ARI, mean | 0.858 |
| Aligned label agreement, mean | 94.94% |
| P1 aligned Jaccard, median (Q1–Q3) | 0.947 (0.924–0.965) |
| P2 aligned Jaccard, median (Q1–Q3) | 0.870 (0.819–0.907) |
| P3 aligned Jaccard, median (Q1–Q3) | 0.864 (0.804–0.904) |
| Minimum cluster size across bootstrap resamples | 51 |
| ARI across 100 alternative seeds, mean (minimum) | 1.000 (1.000) |
| Nearest-versus-second-centroid distance margin, median (Q1–Q3) | 1.188 (0.653–1.687) |
| Assignment margin <0.25 | 9.36% |

ARI denotes adjusted Rand Index. Cluster labels in bootstrap samples were aligned to the reference solution by maximum overlap before cluster-specific Jaccard calculation. Assignment margins are distances in the three-component PCA space and are descriptive rather than calibrated probabilities.

## ESM 4. Supplementary Figures

Diagnostic and sensitivity illustrations are cited in sequence as Figs. S1-S5.

![K-selection metrics](figures/fig_s1_k_selection.png)

**Fig. S1** Silhouette coefficients across K=2 to K=5 in N=1,186 MIMIC ICU stays for the raw standardized and primary log1p-plus-PCA pipelines; higher values indicate greater within-cluster cohesion relative to between-cluster separation. The vertical marker identifies the working K=3 resolution. The later frozen composite structural rules (minimum reference-cluster size, grouped-bootstrap ARI, and aligned Jaccard) were evaluated for the primary log1p-plus-PCA pipeline, not inferred from the raw-pipeline silhouette line. K=2 and K=3 passed those rules; K=3 was retained as a clinically interpretable working resolution, not because it uniquely optimized silhouette

![Bootstrap ARI distribution](figures/fig_s2_bootstrap.png)

**Fig. S2** Frozen aggregate stability diagnostics for the working K=3 solution in N=1,186 MIMIC ICU stays. The underlying analysis used 200 subject-grouped resamples; within each resample, imputation, transformation, scaling, PCA, and K-means were refitted. Panel (a) reports the bootstrap adjusted Rand index (ARI) median with interquartile range, bootstrap mean, and mean out-of-bootstrap ARI; the dotted line marks the prespecified 0.70 diagnostic threshold. Panel (b) reports phenotype-specific median Jaccard indices after maximum-overlap label alignment; the dotted line marks the prespecified 0.75 threshold. Higher values indicate greater assignment stability. Resample-level values were not retained in the public aggregate contract, so the figure does not display a distribution histogram

![Sensitivity summaries](figures/fig_s3_sensitivity_summary.png)

**Fig. S3** Selected MIMIC sensitivity-analysis assignment similarities to the working primary log-PCA K=3 partition; the complete set, including unfavorable GCS, hierarchical, GMM/LPA, and eICU de novo results, is reported in Table S13. Bars for raw K-means (N=1,186), Hb-free (N=1,186), INR-free (N=1,186), and 0-24 h (N=1,186) show full-cohort ARI. Bars for complete case (N=1,120), no RBC (N=1,162), and ICU LOS at least 48 h (N=1,005) show subset ARI on overlapping stays after maximum-overlap label alignment for display; ARI itself is invariant to label permutation. Higher values indicate closer assignment agreement. Hb, hemoglobin; INR, international normalized ratio; LOS, length of stay; RBC, red blood cell

![K3 to K4 refinement crosstab](figures/fig_s4_k4_refinement.png)

**Fig. S4** Outcome-masked structural admissibility diagnostics for the exploratory K=4 solution in N=1,186 MIMIC ICU stays. Panel (a) shows the smallest K=4 group, 57/1,186 stays (4.8%); the dotted line marks the frozen 5% minimum-size rule. Panel (b) shows the four aligned cluster Jaccard medians (0.927, 0.817, 0.669, and 0.791); the dotted line marks the frozen 0.75 threshold, with higher values indicating greater membership stability. K=4 failed the minimum-size rule and one cluster-specific Jaccard rule. Because a final K=3-by-K=4 cell matrix was not retained in the canonical public aggregate contract, the legacy cross-tabulation is not displayed

![PCA loadings](figures/fig_s5_pca_loadings.png)

**Fig. S5** Loadings of the eight standardized MIMIC physiological variables on the first three principal components (N=1,186); creatinine and INR were log1p transformed before standardization and PCA. Percentages in the row labels are component-specific explained-variance ratios (PC1 30.3%, PC2 13.8%, PC3 12.4%; total 56.4%). PCA loading signs are arbitrary, so direction should be interpreted jointly within each component rather than as an intrinsic positive/negative clinical effect. Hb, hemoglobin; GCS, Glasgow Coma Scale; MAP, mean arterial pressure; SpO2, peripheral oxygen saturation; INR, international normalized ratio; PC, principal component

## ESM 5. Reproducibility Notes

### Analysis scripts

| Step | Script or artifact | Purpose |
|:---|:---|:---|
| Cohort SQL execution | `scripts/10_run_non_traumatic_sah_cohort_sql.py` | Runs `10_create_non_traumatic_sah_cohort.sql` in BigQuery |
| Phenotype analysis | `scripts/11_run_non_traumatic_sah_analysis.py` | Executes `11_bigquery_notebook_non_traumatic_sah_analysis.py` locally |
| eICU cohort extraction | `14_create_eicu_external_validation_cohort.sql` | Builds the eICU cohort, version-specific APACHE IVa table, features, and eligibility flags |
| eICU frozen transport | `scripts/15_run_eicu_external_validation.py` | Applies the private frozen MIMIC transform, evaluates hospital robustness and APACHE IVa severity ordering, and runs de novo structural sensitivity |
| Outcome-masked K robustness | `scripts/17_run_outcome_masked_k_robustness.py` | Compares K=2–5 using only `subject_id` and the eight clustering features; emits aggregate diagnostics only |
| Figure generation | `scripts/generate_manuscript_figures.py` | Regenerates 600 dpi PNG, vector PDF, and editable EPS versions of the submitted main and ESM figures; excluded development figures remain outside the ESM sequence |
| PDF rendering | `scripts/convert_manuscript_to_pdf.py` | Converts manuscript and ESM markdown files to PDF |
| Cohort-flow counts | `dist/figures/fig1_cohort_flowchart_data.json` | Stores BigQuery-derived MIMIC and eICU flow counts |

### Key reproducibility parameters

| Component | Value |
|:---|:---|
| Primary physiology window | 0–48 h after ICU admission |
| Primary feature count | 8 variables |
| Missing-data rule | ≤2 missing core features |
| Imputation | Frozen MIMIC-IV derivation-cohort medians loaded from the private transform bundle |
| Skewed-feature transform | log1p for creatinine and INR |
| Standardization | MIMIC-IV derivation-cohort mean and standard deviation |
| PCA components retained | 3 |
| Variance explained | 56.41% |
| K-means K | 3 as the working resolution; K=2 also structurally admissible |
| K-means random state | 42 |
| K-means n_init | 100 |
| Bootstrap iterations | 200 |
| K-robustness seed repeats | 100 per K in addition to reference seed 42 |
| External transport assessment | Pure frozen evaluation from a versioned, privately hashed `DERIVED_SENSITIVE` transform bundle; no eICU fitting, tuning, or recalibration |

### BigQuery provenance

The project-level BigQuery dataset for the current non-traumatic SAH study is `mimic-study-505103.non_traumatic_sah_study`; eICU outputs were written to `mimic-study-505103.eicu_sah_validation`. MIMIC-IV source tables were drawn from PhysioNet MIMIC-IV 3.1 datasets, and eICU evaluation used PhysioNet eICU-CRD 2.0 source tables. On 2026-08-10, the corrected cohort SQL passed a BigQuery dry run, the current APACHE table passed aggregate version/uniqueness QC, and the frozen-transport outputs were rerun. The deterministic private transform bundle used for that execution had SHA-256 `2c66f0542876ddcced9f233c8c03c98d40f204b7993a2e6d766b63333e80d959`; the bundle remains `DERIVED_SENSITIVE` and is not published. The outcome-masked K reassessment read job `b0f4cecf-253f-4454-900f-dec92f8c5348` completed on 2026-07-25 in the exact locked environment. Its aggregate BigQuery writes were rejected because billing was disabled and the dataset did not satisfy sandbox default-expiration requirements; the successful no-write run retained no patient-level local export, and its aggregate results are preserved in `reproducibility/k-robustness-results.yaml`. The public aggregate result contract, private-bundle hash, and job identifiers provide the persistent audit record.

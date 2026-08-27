---
bibliography: references.bib
csl: journal.csl
link-citations: true
reference-section-title: References
---

# Early physiological phenotypes and outcomes in critically ill adults with non-traumatic subarachnoid hemorrhage

**Authors:** Bin Deng, MD¹†; Muhammad Ehsan²†; Li He, MD¹; Wenwen Wu, PhD³‡; Zhiyong Peng, MD, PhD¹‡

¹ Department of Critical Care Medicine, Zhongnan Hospital of Wuhan University, 169 Donghu Road, Wuchang District, Wuhan, Hubei 430071, China

² Department of Neurosurgery, Zhongnan Hospital of Wuhan University, 169 Donghu Road, Wuchang District, Wuhan, Hubei 430071, China

³ School of Public Health, Hubei University of Medicine, 30 Renmin South Road, Shiyan, Hubei 442000, China

† Bin Deng and Muhammad Ehsan contributed equally and share first authorship.

‡ Co-corresponding authors.

**Correspondence:** Zhiyong Peng, Department of Critical Care Medicine, Zhongnan Hospital of Wuhan University, 169 Donghu Road, Wuchang District, Wuhan, Hubei 430071, China; email: pengzy5&#64;hotmail.com. Wenwen Wu, School of Public Health, Hubei University of Medicine, 30 Renmin South Road, Shiyan, Hubei 442000, China; email: wuwenwen108&#64;126.com.

**ORCID iDs:** Bin Deng, [0000-0002-6110-399X](https://orcid.org/0000-0002-6110-399X); Muhammad Ehsan, [0009-0007-1379-2536](https://orcid.org/0009-0007-1379-2536); Li He, [0000-0002-6155-5195](https://orcid.org/0000-0002-6155-5195); Wenwen Wu, [0000-0002-7465-6606](https://orcid.org/0000-0002-7465-6606); Zhiyong Peng, [0000-0002-3873-9607](https://orcid.org/0000-0002-3873-9607).

**Author contributions:** Bin Deng: Conceptualization, Methodology, Software, Formal analysis, Data curation, Visualization, Writing - original draft, Project administration. Muhammad Ehsan: Methodology, Validation, Investigation, Writing - original draft, Writing - review & editing. Li He: Validation, Investigation, Writing - review & editing. Wenwen Wu: Methodology, Validation, Supervision, Writing - review & editing. Zhiyong Peng: Conceptualization, Methodology, Resources, Supervision, Project administration, Writing - review & editing.

**Acknowledgements:** None.

## Take-home message

Among eligible ICU stays with non-traumatic subarachnoid hemorrhage, a stable working three-cluster resolution of eight 0-48 h physiological measures yielded groups with stepwise observed hospital mortality. Frozen MIMIC assignment in eICU preserved crude mortality ordering; de novo eICU clustering showed moderate, not exact, partition agreement. The adjusted anemia-mortality association depended on whether clustering included hemoglobin.

## Structured abstract

### Purpose

To derive data-driven 0-48 h neuro-systemic physiological phenotypes in critically ill adults with non-traumatic subarachnoid hemorrhage (NSAH), describe same-hospital mortality associations, assess anemia-estimate sensitivity to phenotype specification, and explore frozen eICU assignment.

### Methods

This post-outcome exploratory analysis included 1,186 MIMIC-IV 3.1 ICU stays from 1,173 patients (United States, 2008-2022) and 843 eICU-CRD 2.0 patients (United States, 2014-2015). Eight 0-48 h variables underwent transformation, imputation, standardization, PCA, and K-means. A post-outcome-access, outcome-masked reassessment compared K=2-5 using metrics, cluster size, grouped bootstrap, and seed stability. K=3 was retained as a working, non-unique resolution; mortality was neither an input nor a label-ordering variable. Logistic and hemoglobin-free analyses were exploratory. Deaths during ascertainment precluded landmark prediction. Frozen MIMIC rules assigned eICU phenotypes.

### Results

P1 (n=694) was relatively preserved, P2 (n=384) had severe neurological dysfunction, and P3 (n=108) had neurological and multisystem dysfunction. Hospital mortality was 6.34%, 32.55%, and 61.11%. Adjusted odds ratios versus P1 were 7.59 (95% CI 5.07-11.36) and 21.21 (12.08-37.26). K=2 and K=3 met frozen structural rules; K=3 bootstrap ARI was 0.856 mean and 0.866 median. Adjusted anemia odds ratios were 0.99 (0.68-1.44) with hemoglobin-containing phenotypes and 1.54 (1.06-2.22) after hemoglobin-free re-derivation. Frozen eICU assignment gave mortality of 5.4%/25.7%/42.7%; de novo agreement was moderate (ARI=0.605).

### Conclusion

The working K=3 resolution formed groups with stepwise observed mortality; K=2 remained admissible. Frozen eICU assignment preserved crude ordering, with moderate but incomplete de novo partition agreement. Anemia-mortality estimates were specification-sensitive. Prospective time-anchored validation is needed; these data support neither bedside prediction nor treatment-effect estimation.

**Keywords:** subarachnoid hemorrhage; critical care; phenotyping; unsupervised learning; transportability.

## Introduction

Non-traumatic subarachnoid hemorrhage (NSAH) is a high-acuity neurological emergency with substantial mortality and long-term disability [@macdonald2017sah]. Clinical severity in SAH is commonly described using the Hunt-Hess and WFNS grades, together with the Glasgow Coma Scale (GCS) for level of consciousness [@hunt1968surgicalrisk; @teasdale1988wfns; @teasdale1974gcs]. These long-established scales remain represented in contemporary aneurysmal SAH guidance [@vergouwen2026esoeansesmint], but they primarily describe clinical neurological status rather than the broader systemic physiology routinely measured in the ICU.

Studies of aneurysmal SAH describe systemic inflammation that may contribute to intracranial and extracranial injury [@chai2023inflammation] and frequent anemia during acute care [@rosenberg2013anemia]. We therefore examined neurological measurements together with renal, hematologic, circulatory, respiratory, and coagulation variables in NSAH. APACHE and SOFA were developed as general critical-care severity and organ-dysfunction scores, respectively, rather than as NSAH-specific phenotyping tools [@knaus1985apacheii; @vincent1996sofa].

Unsupervised analyses have identified clinically distinct subgroups in sepsis and acute respiratory distress syndrome [@seymour2019sepsisphenotypes; @calfee2014ardssubphenotypes]. We applied this approach to early multimodal physiology in neurocritical care. We examined whether data-driven early physiological phenotypes in NSAH differed in observed in-hospital mortality and explored whether applying the frozen MIMIC-IV phenotype-assignment rule to another ICU database preserved the crude mortality ordering. We also examined whether the adjusted estimate of the association between early anemia and in-hospital mortality varied by phenotype specification.

## Methods

### Study design and data sources

We performed a retrospective cohort study using two de-identified, credentialed-access ICU databases: MIMIC-IV version 3.1, covering admissions during 2008-2022 [@johnson2023mimiciv; @johnson2024mimiciv31], and eICU-CRD version 2.0, covering 2014-2015 [@pollard2018eicu; @pollard2019eicu20]. Both versioned resources are distributed through PhysioNet [@johnson2024mimiciv31; @pollard2019eicu20]. MIMIC-IV was the derivation cohort; eICU-CRD was used for exploratory frozen transport of the MIMIC-derived phenotype-assignment rule. Database access followed the required training and data-use agreements. The protocol and statistical analysis plan were reconstructed after outcome access, so all analyses are exploratory. Reporting was structured with reference to STROBE and RECORD guidance [@vonelm2007strobe; @benchimol2015record], with separate checklist mappings.

### Cohort

Adults admitted to an ICU with NSAH were eligible if ICU length of stay was at least 24 h and no more than two of eight core physiological variables were missing. In MIMIC, the analysis unit was one ICU stay per hospital admission; a patient could contribute more than one admission, and resampling was grouped by `subject_id`. MIMIC patients were identified using ICD-9 code 430 or ICD-10 I60.x codes. For each eligible admission, only the first ICU stay was retained. Admissions with traumatic subarachnoid hemorrhage evidence or at least 5 units of red blood cells recorded within 24 h of ICU admission were excluded. The transfusion threshold was study specific rather than a validated definition; an include-all MIMIC sensitivity analysis added no otherwise eligible cases. In eICU, ICD-9 code 430, admission diagnosis text, or diagnosis table entries identified candidate NSAH, and only the first ICU stay per unique patient was retained. Traumatic cases were excluded, but no red-cell threshold was applied because eICU transfusion units were heterogeneous. Published validation evidence shows that the accuracy of ICD-9/ICD-10 SAH codes varies across settings and diagnosis positions, and that location-specific ICD-10-CM codes require caution for active aneurysmal SAH or aneurysm-location inference [@mccormick2015strokecodes; @hsieh2021hemorrhagiccodes; @sonne2019sahcodes; @roark2021sahcodes]. These codes therefore served as candidate-identification rules rather than a database-specific diagnostic reference standard. Neither database-specific identification algorithm was formally validated against manual chart review.

### Variables and preprocessing

The final feature set comprised minimum GCS motor score, minimum mean arterial pressure, maximum shock index, minimum oxygen saturation, maximum creatinine, maximum international normalized ratio, minimum hemoglobin, and minimum platelet count. These variables were chosen for clinical relevance and routine availability, then frozen after outcome access. Mortality was not a clustering input or used to order phenotype labels. Measurements were summarized over the first 48 h after ICU admission; treatment during this period could alter them. Values outside study-defined clinical ranges were removed. Missing values were imputed with derivation-cohort medians, creatinine and international normalized ratio were log1p transformed, and all variables were standardized with derivation-cohort means and standard deviations.

### Phenotype derivation and transport assessment

Principal component analysis reduced the standardized feature space before K-means clustering. Three retained components explained 56.41% of total variance. K-means used `random_state = 42` and `n_init = 100` in this three-component space. After outcome access, a computational reassessment restricted its input to `subject_id` and the eight clustering features; mortality, other outcomes, treatments, and severity scores were unavailable to that run. Before execution, the comparison was frozen for K=2 to K=5: silhouette, Calinski-Harabasz and Davies-Bouldin indices; a 5% minimum-cluster warning threshold; 200 patient-grouped full-pipeline bootstrap resamples with overall ARI and aligned cluster Jaccard; 100 seed repeats; and assignment margins. Median ARI <0.70 or any cluster median Jaccard <0.75 precluded a structural-stability claim. These criteria were diagnostic rather than an automatic selection rule. K=3 was retained post hoc as the exploratory working resolution because it met the size and stability criteria and separated neurologically predominant from multisystem-abnormal profiles, while avoiding the small clusters at K=4-5. K=2 was also structurally admissible and had better silhouette and bootstrap stability, so K=3 is not presented as uniquely optimal. Restricting the reassessment inputs does not restore prospective outcome blinding or make it an independent analysis. After clustering, a direction-weighted physiological severity score calculated from standardized cluster centers ordered the labels P1 to P3. Mortality was not included in PCA or K-means and was not used to order the labels. Original variables were used to describe the groups.

The exploratory eICU assessment followed a frozen-transport design. MIMIC-derived imputation medians, transformations, scaling parameters, PCA projection, and phenotype centroids were exported to a versioned, access-controlled transform bundle before eICU evaluation. The evaluation program loaded that bundle and applied it without fitting, tuning, or recalibration on eICU data. The derived-sensitive bundle is not distributed publicly, but its SHA-256 hash, source commit, run identifier, and BigQuery job provenance were recorded to support authorized audit and exact replay of this execution. Because unsupervised clusters are data-dependent, interpretation focused on crude outcome and descriptive ordering rather than exact replication of patient-level cluster membership. De novo eICU clustering was only a structural sensitivity analysis; labels were joined to frozen assignments by `patientunitstayid` before partition metrics were calculated. For convergent severity characterization, one APACHE IVa result per stay was selected after version restriction, and acute physiology score, APACHE IVa score, and predicted ICU and hospital mortality were summarized across assigned phenotypes. These APACHE outputs were not clustering inputs and were not treated as independent validation of phenotype boundaries.

### Outcomes and statistical analysis

The primary outcome was in-hospital mortality. Secondary outcomes included ICU mortality and length of stay. Participants were observed from ICU admission until hospital discharge or in-hospital death; no post-discharge follow-up was available. Early anemia, defined as a hemoglobin nadir <10 g/dL during 0-48 h, and red blood cell transfusion were exploratory variables. Because death or discharge could occur during the feature window, mortality analyses are descriptive associations rather than prognosis from a 48 h landmark.

The implemented exploratory logistic model included phenotype, age, sex, admission type, NSAH evidence level, aneurysm diagnosis, and early anemia. This formula was frozen after outcome access. A separate process-of-care model added same-window treatment variables and two etiology indicators that encoded the same information; it was retained for audit and not interpreted. Because minimum hemoglobin informed both phenotype assignment and anemia status, a post hoc exploratory sensitivity analysis re-derived phenotypes without hemoglobin and repeated the anemia model. Tests were two-sided and P values were unadjusted for multiplicity; interpretation emphasized estimates and confidence intervals. Regression confidence intervals used stay-level model covariance and were not clustered by `subject_id`. Other sensitivity analyses included complete-case, a higher-specificity etiologic-evidence subgroup, ICU stay >=48 h, 0-24 h, INR-free, K=4, and 200 subject-grouped bootstrap analyses. The etiologic-evidence subgroup included nonspecific ICD-9 code 430 and was not a validated aSAH phenotype. Hospital dependence in eICU was assessed with a 2,000-replicate cluster bootstrap and leave-one-hospital-out analysis.

### Use of artificial intelligence-assisted tools

Google Gemini and OpenAI Codex were used as assistive tools during study and manuscript preparation. Gemini assisted with the initial analysis and manuscript-drafting workflow. Codex assisted with development and review of analytical and reproducibility code and documentation, execution orchestration, editorial revision, citation-metadata cross-checking, and formatting. All study-design, analytical, interpretive, and reporting decisions were made or explicitly approved by the authors. The authors reviewed and revised every AI-assisted code change, numerical result, citation, interpretation, and passage incorporated into this work and accept full responsibility for the work's accuracy, originality, and integrity. AI tools were not listed as authors or used as sources of scientific evidence. For the governed analyses reported here, restricted patient-level processing remained within the authorized environment; the external AI-assisted workflow used non-restricted code and documentation and aggregate, non-patient-level results, and did not receive clinical notes, credentials, or the derived-sensitive transform bundle. No generative AI was used to create or alter submitted figures; figures were generated from aggregate, non-patient-level results using deterministic Python/Matplotlib code.

## Results

### Cohort and phenotype structure

The MIMIC derivation cohort included 1,186 ICU stays from 1,173 unique patients and demonstrated substantial heterogeneity in neurological severity and systemic physiology. Overall in-hospital mortality was 19.81%, early anemia occurred in 26.56%, and red blood cell transfusion within 48 h occurred in 2.02%. Missingness was low in the derivation cohort: maximum INR was missing in 5.48%, and all other core features were missing in <=0.08%.

The derivation and transport cohort flows are shown in Fig. 1.

![Cohort flowchart and analysis design](figures/fig1_cohort_flowchart.png)\
**Fig. 1** Cohort selection and analysis design. Counts were derived from BigQuery intermediate cohort-flow tables. The lower panel summarizes MIMIC phenotype derivation, descriptive association analyses, and exploratory eICU frozen transport. The eICU analysis assessed crude outcome ordering after frozen assignment and structural concordance in a de novo sensitivity analysis; it is not confirmatory external validation and does not establish exact boundary replication. ICU, intensive care unit; LOS, length of stay; RBC, red blood cell; SAH, subarachnoid hemorrhage

The three retained principal components explained 56.41% of total variance. Internal indices did not identify a unique K. K=2 had the highest silhouette (0.446) and Calinski-Harabasz value (592.4). Compared with K=3, K=4 had a slightly higher silhouette (0.341 vs 0.333) and lower Davies-Bouldin value (1.126 vs 1.155), but its smallest cluster contained 57 stays (4.8%), below the frozen 5% warning threshold; K=5 had a lower silhouette (0.252) and a smallest cluster of 44 stays (3.7%). K=3 retained a smallest group of 108 stays (9.1%). Under the frozen composite structural rules, only K=2 and K=3 were admissible; K=4 failed the minimum-size and cluster-Jaccard criteria, and K=5 failed size, ARI, and Jaccard criteria.

The working K=3 solution identified three clinically interpretable phenotypes (Fig. 2). P1 included 694 stays (58.5%) and had mild neurological and systemic impairment. P2 included 384 stays (32.4%) and had severe neurological impairment with relatively preserved systemic physiology. P3 included 108 stays (9.1%) and combined severe neurological impairment with hypotension, elevated shock index, hypoxemia, renal dysfunction, coagulopathy, thrombocytopenia, and lower hemoglobin. In 200 patient-grouped full-pipeline bootstrap resamples, mean and median ARI were 0.856 and 0.866; median aligned Jaccard values were 0.947, 0.870, and 0.864 for P1-P3. All 100 alternative seeds reproduced the reference K=3 partition (ARI=1.000).

![Phenotype heatmap](figures/fig2_primary_log_pca_heatmap.png)\
**Fig. 2** Early physiological profiles of the three MIMIC-derived phenotypes. Cell values are standardized cluster centers; negative and positive values indicate measurements below and above the MIMIC derivation-cohort mean, respectively. Raw medians and interquartile ranges are reported in Table S9. Hb, hemoglobin; GCS, Glasgow Coma Scale; MAP, mean arterial pressure; SpO2, peripheral oxygen saturation; INR, international normalized ratio; P, phenotype

### Outcomes and anemia

Mortality increased across phenotypes (Fig. 3). In-hospital mortality was 6.34% in P1, 32.55% in P2, and 61.11% in P3. ICU mortality followed the same order: 3.60%, 26.56%, and 50.93%, respectively.

![MIMIC and eICU outcome and anemia patterns](figures/fig3_outcomes_anemia.png)\
**Fig. 3** MIMIC/eICU phenotype patterns. Left panels show MIMIC hospital mortality (a), ICU mortality (c), early anemia (e), and 0-48 h RBC transfusion (g); right panels show exploratory eICU frozen-assignment hospital mortality (b), ICU mortality (d), early anemia (f), and 0-48 h RBC transfusion (h). Reportable proportions (a-f; g-h, P2 only) are n/N (%); black error bars show 95% Wilson confidence intervals. Early-anemia denominators are patients with observed hemoglobin; RBC counts and rates in P1 and P3 are suppressed in both databases (<10 events). RBC is descriptive; eICU shows crude ordering, not confirmatory validation or cluster-boundary replication. ICU, intensive care unit; RBC, red blood cell

In the implemented exploratory logistic model, the adjusted odds ratios versus P1 were 7.59 (95% CI 5.07-11.36) for P2 and 21.21 (95% CI 12.08-37.26) for P3. Early anemia was more frequent in P2 and P3. The anemia odds ratio was 0.99 (95% CI 0.68-1.44; Wald P = 0.955) when the model included the hemoglobin-containing phenotypes. After phenotypes were re-derived without hemoglobin, the anemia odds ratio was 1.54 (95% CI 1.06-2.22; Wald P = 0.022). P values were not adjusted for multiplicity. The process-of-care model was rank deficient and was not interpreted.

### Exploratory external transport assessment

The eICU transport cohort included 843 patients from 66 hospitals. Frozen assignment placed 539 patients in P1, 222 in P2, and 82 in P3 (Fig. 3). Observed hospital mortality was 5.4%, 25.7%, and 42.7%, respectively. Before feature-completeness eligibility, INR was missing in 446 of 903 patients (49.4%); 390 of 843 transported patients (46.3%) required a MIMIC-derived median. ICU mortality, early anemia, and recorded red blood cell transfusion followed the same crude order. Early anemia was evaluable in 828 patients and occurred in 59/527 (11.2%), 77/220 (35.0%), and 47/81 (58.0%) across P1-P3.

Hospital-clustered 95% intervals preserved separation (P2-P1 risk difference, 20.3 percentage points [14.9-25.9]; P3-P1, 37.3 [27.0-47.4]), and mortality ordering remained in all 66 leave-one-hospital-out analyses (Table S12). Among 763 assigned patients with complete APACHE IVa outputs, median APACHE IVa score increased from 36 [IQR 27-47] in P1 to 57 [39-87] in P2 and 79 [57-94] in P3 (Spearman rho=0.476; P<0.001); predicted hospital mortality showed the same order (6.4% [3.8%-12.0%], 23.2% [8.4%-52.8%], and 40.1% [15.9%-58.7%]).

Independent de novo K-means clustering in eICU recovered ordered mortality differences and had moderate, incomplete agreement with transported labels (adjusted Rand index 0.605; normalized mutual information 0.545). The external results therefore support a crude mortality ordering under frozen assignment and partial structural concordance, not exact replication of cluster boundaries across databases.

### Robustness

Sensitivity analyses generally retained a crude mortality gradient but showed material assignment variation under alternative GCS definitions, raw-space clustering, hierarchical clustering, and GMM/LPA (Table S13). The outcome-masked reassessment supported overall partition stability and reproducibility of the working K=3 solution across grouped resampling and seeds, but also showed that K=2 was an admissible, more compact resolution with higher silhouette (0.446) and median bootstrap ARI (0.925). For K=3, 9.4% of stays had a nearest-versus-second-centroid distance margin <0.25, indicating non-negligible assignment uncertainty near boundaries. INR-free eICU assignment yielded mortality of 4.6%, 24.4%, and 38.7% across P1 to P3. Hemoglobin-free clustering retained phenotype-mortality separation, but the anemia estimate changed from 0.99 to 1.54; the anemia result was not robust to phenotype specification.

## Discussion

Eight routine ICU measurements separated eligible stays into three early-course NSAH groups. Observed mortality increased from P1 to P3 in MIMIC, and frozen assignment produced the same crude order in eICU. P2 and P3 both had severe neurological impairment, whereas P3 also had more extensive multisystem physiological abnormalities.

Hunt-Hess and WFNS are SAH clinical grading systems, whereas GCS describes level of consciousness [@hunt1968surgicalrisk; @teasdale1988wfns; @teasdale1974gcs]; the clinical grading systems remain represented in contemporary aneurysmal SAH guidance [@vergouwen2026esoeansesmint]. APACHE and SOFA were developed to summarize general critical-care severity and organ dysfunction [@knaus1985apacheii; @vincent1996sofa]. The present groups combine neurological and systemic measurements. Whether they are useful for cohort enrichment or trial stratification remains unknown.

Early anemia was common in P2 and P3, but its adjusted estimate depended on phenotype specification. The odds ratio was 0.99 when the model included phenotypes constructed partly from minimum hemoglobin and 1.54 after hemoglobin was removed from phenotype derivation. The first estimate may be overadjusted because the same-window hemoglobin value informed both variables. The second was post hoc and does not remove residual confounding. Neither model establishes independent prognostic information or a causal effect. In the SAHARA trial, a liberal transfusion strategy did not significantly reduce unfavorable neurological outcome at 12 months compared with a restrictive strategy [@english2025sahara]. Our study does not estimate transfusion effects and should not guide transfusion thresholds.

Frozen eICU assignment produced ordered crude mortality, and de novo eICU clusters showed moderate patient-level partition agreement with the assigned labels. The agreement was incomplete, and differences in measurement, missingness, and documentation may contribute, although we did not test those mechanisms. APACHE IVa scores and predicted mortality also increased across assigned groups, providing convergent severity characterization rather than independent validation of the cluster geometry. This remains an exploratory assignment evaluation, not proof that the same discrete cluster boundaries replicated.

The assignment rule uses eight routinely recorded variables and fixed preprocessing parameters. This makes the rule reproducible, but the small feature set omits imaging and several neurosurgical factors that may define clinically important SAH subgroups.

This study has limitations. The protocol and SAP were reconstructed after outcome access, so the feature set, K=3 choice, and regression models are exploratory rather than prespecified. Although the later computational reassessment withheld outcomes from its input, it was conducted by an analysis team with prior outcome access and cannot restore prospective blinding or constitute independent outcome-blind selection. K=2 also met the frozen structural criteria and outperformed K=3 on silhouette and bootstrap ARI; phenotype-outcome estimates therefore condition on a clinically interpretable working resolution and do not incorporate model-selection uncertainty. Residual confounding and cohort misclassification remain possible, and the NSAH identification algorithm was not validated against manual chart review. The analysis lacked Fisher grade, hemorrhage volume, aneurysm location, hydrocephalus, and procedure timing. The 0-48 h window may include measurements altered by treatment, gives shorter stays less measurement opportunity, and overlaps some deaths; these are not 48 h landmark predictions. The anemia analysis couples the same-window hemoglobin measure to phenotype assignment, and the hemoglobin-free analysis was post hoc. P values were not adjusted for multiplicity. Thirteen rows came from patients represented more than once; resampling was grouped by `subject_id`, but regression confidence intervals used stay-level covariance. The post-entry transfusion exclusion did not remove any otherwise eligible case in the include-all sensitivity analysis. Before feature-completeness eligibility, INR was missing in 49.4% of eICU patients. Version-specific APACHE IVa output was unavailable for 80/843 assigned patients; moreover, APACHE shares physiological content and timing with the clustering features, so its ordered association is convergent characterization rather than an independent validation criterion. Hospital-level robustness analyses addressed precision and single-hospital influence but did not establish within-hospital replication of phenotype boundaries. MIMIC-IV is a US single-center resource and eICU is a US multicenter resource [@johnson2023mimiciv; @pollard2018eicu]. Other health systems may yield different assignments and outcome patterns.

## Conclusion

Among ICU stays lasting at least 24 h with adequate feature availability, a stable working three-cluster resolution separated early NSAH courses with graded observed in-hospital mortality; K=2 remained an admissible alternative resolution. Frozen eICU assignment produced the same crude mortality order, with moderate but incomplete de novo partition agreement and ordered APACHE IVa severity. The anemia estimate changed when hemoglobin was removed from phenotype derivation. Prospective, time-anchored studies are needed before clinical use; these data do not estimate treatment effects.

## Statements and Declarations

**Funding:** No funding was received for conducting this study.

**Competing Interests:** The authors have no relevant financial or non-financial interests to disclose.

**Ethics approval:** MIMIC-IV and eICU-CRD are de-identified, credentialed-access research databases [@johnson2024mimiciv31; @pollard2019eicu20]. Database access was obtained after required training and data-use agreements. This retrospective secondary analysis was approved by the Medical Ethics Committee, Zhongnan Hospital of Wuhan University (approval No. 2026298K; 19 August 2026). The study was conducted in accordance with the Declaration of Helsinki and its later amendments or comparable ethical standards.

**Consent to participate:** The Medical Ethics Committee, Zhongnan Hospital of Wuhan University, waived the requirement for individual informed consent because this retrospective study involved secondary analysis of pre-existing de-identified data and no direct participant contact or intervention.

**Data availability:** MIMIC-IV and eICU-CRD are available through PhysioNet to credentialed users who complete required training and data-use agreements [@johnson2024mimiciv31; @pollard2019eicu20]. Derived aggregate outputs are included in the manuscript and Electronic Supplementary Material.

**Code availability:** The SQL, analysis and figure-generation code, environment lock, and reproducibility documentation supporting this study are available at https://github.com/drhenrydeng8282/mimic_nsah_study. The repository contains no patient-level data, credentials, restricted query outputs, or hospital identifiers. The exact MIMIC-fitted transform bundle used for the frozen eICU evaluation is treated as a derived-sensitive artifact and is not publicly redistributed; its SHA-256 hash and execution provenance are recorded. Independently credentialed users can rerun the source-data workflow and generate the required transform within their own authorized environment using the released code.

**Reporting guideline:** STROBE and RECORD checklist mappings [@vonelm2007strobe; @benchimol2015record] will be submitted as Electronic Supplementary Material.

## Electronic supplementary material

The Electronic Supplementary Material is prepared as `electronic_supplementary_material.md` and includes the cohort algorithm, ICD/code-list, variable mapping, missingness audit, extended baseline/phenotype/regression/eICU/sensitivity tables, the time-to-event analysis boundary, supplementary figures, BigQuery provenance, and reproducibility parameters. STROBE and RECORD mappings are prepared separately as `strobe_checklist.md` and `record_checklist.md`.

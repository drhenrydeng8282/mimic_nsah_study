# RECORD Statement Checklist

Study: Early physiological phenotypes and outcomes in critically ill adults with non-traumatic subarachnoid hemorrhage

Design: Retrospective cohort study using routinely collected MIMIC-IV 3.1 data with exploratory frozen transport of the MIMIC-anchored assignment rule to eICU-CRD 2.0; authorized immutable-transform rerun completed.

Source: Benchimol EI, et al. The RECORD Statement. PLoS Med. 2015;12:e1001885. DOI: 10.1371/journal.pmed.1001885. Checklist wording was verified against the official RECORD checklist and open-access article on 2026-08-10.

| RECORD item | Recommendation, abbreviated | Manuscript or artifact location | Status |
| :--- | :--- | :--- | :--- |
| 1.1 | Identify the routinely collected data and, where possible, databases in title or abstract | Structured Abstract, Methods | Addressed |
| 1.2 | Report geographic region and study time frame in title or abstract, if applicable | Structured Abstract, Methods: United States; MIMIC-IV 2008-2022 and eICU-CRD 2014-2015 | Addressed |
| 1.3 | State database linkage in title or abstract, if applicable | MIMIC and eICU cohorts were analyzed separately; no person-level linkage | Not applicable |
| 6.1 | Detail codes or algorithms used to select the study population | Methods, Cohort; ESM Tables S1–S3; cohort SQL | Addressed |
| 6.2 | Cite validation studies of population-selection codes/algorithms or report study-specific validation | Methods cites four verified validation reports; `reproducibility/nsah-identification-validation.md` records the evidence and limitations; Methods and Discussion state that no study-specific manual-chart validation was performed | Addressed; external validation evidence is cited and the absence of study-specific validation is transparent |
| 6.3 | Show linkage process and counts when databases are linked | Databases were not linked; main manuscript Fig. 1 shows separate cohort flows | Not applicable |
| 7.1 | Provide complete codes and algorithms for exposures, outcomes, confounders, and effect modifiers | ESM Tables S3–S6; release-ready SQL and analysis scripts in the local repository | Addressed; the complete local release content is ready for synchronization to the confirmed public repository |
| 12.1 | Describe investigators' access to the database population used to create the cohort | Methods and Data availability describe credentialed access; the corresponding author confirmed applicable credentialing, training, and data-use compliance on behalf of the study team on 2026-08-18 | Addressed |
| 12.2 | Describe data-cleaning methods | Methods, Variables and preprocessing; ESM Tables S4–S6; analysis code | Addressed |
| 12.3 | State whether person-, institution-, or other-level linkage occurred and describe linkage quality | MIMIC and eICU cohorts were analyzed separately; no cross-database linkage | Not applicable |
| 13.1 | Detail participant selection, including data-quality, availability, and linkage filters | Methods; main manuscript Fig. 1; ESM Tables S1–S2 | Addressed |
| 19.1 | Discuss implications of data not collected for the research question, including misclassification, unmeasured confounding, missingness, and changing eligibility | Discussion, limitations, external code-validation evidence, and 49.4% eICU INR missingness | Addressed as limitations; no diagnostic-accuracy claim is made |
| 22.1 | Explain access to protocol, raw data, or programming code | Data and Code availability; ESM reproducibility notes; release-ready local repository; final public URL `https://github.com/drhenrydeng8282/mimic_nsah_study` | Addressed; access conditions and the final repository location are stated, and the local release content is ready for synchronization |

## Final production steps

- Items 1.2, 6.2, 7.1, and 22.1 are complete in the local release-ready manuscript, evidence, code, and documentation set. The author can now synchronize that content to the confirmed repository and create the corresponding immutable tag/release.
- Study-specific manual-chart validation remains unavailable and is reported as a limitation rather than represented as completed validation; no diagnostic-accuracy claim is made.
- Add final manuscript page-number mapping and obtain final all-author review after the current source files are regenerated.

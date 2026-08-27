# External Evidence for the NSAH Identification Rule

**Review date:** 2026-08-18; citation metadata reverified and corrected 2026-08-28
**Rule under review:** adult inpatient SAH identified by normalized ICD-9-CM `430%` or ICD-10-CM `I60%`, with admissions carrying traumatic-SAH evidence excluded.

## Evidence

- McCormick et al. systematically reviewed administrative-code validation studies and found substantial between-study variability. For SAH-specific validation, at least half of included studies reported positive predictive values of at least 93%, but sensitivity estimates were less consistently available and varied widely. DOI: [10.1371/journal.pone.0135834](https://doi.org/10.1371/journal.pone.0135834); PMID: [26292280](https://pubmed.ncbi.nlm.nih.gov/26292280/).
- Hsieh et al. validated ICD-10-CM hemorrhagic-stroke codes against a registry plus medical-record and imaging review. Performance depended strongly on diagnosis position; this supports using `I60` as a candidate-identification rule but not treating any-field coding as a perfect reference standard. DOI: [10.2147/CLEP.S288518](https://doi.org/10.2147/CLEP.S288518); PMID: [33469381](https://pubmed.ncbi.nlm.nih.gov/33469381/); PMCID: [PMC7813455](https://pmc.ncbi.nlm.nih.gov/articles/PMC7813455/).
- Sonne et al. found a positive predictive value of 63.8% for spontaneous SAH diagnoses in the Danish National Patient Register and identified traumatic SAH as the largest false-positive category. This directly supports explicit traumatic-SAH exclusion and continued misclassification caution. DOI: [10.2147/CLEP.S197251](https://doi.org/10.2147/CLEP.S197251); PMID: [31118820](https://pubmed.ncbi.nlm.nih.gov/31118820/); PMCID: [PMC6503197](https://pmc.ncbi.nlm.nih.gov/articles/PMC6503197/).
- Roark et al. showed that location-specific `I60.x` codes should be used cautiously for active aneurysmal SAH and aneurysm-location inference. This supports retaining aneurysm diagnosis/procedure evidence as stratification rather than requiring or overinterpreting it in the broader NSAH cohort. DOI: [10.1002/lrh2.10257](https://doi.org/10.1002/lrh2.10257); PMID: [34667877](https://pubmed.ncbi.nlm.nih.gov/34667877/); PMCID: [PMC8512725](https://pmc.ncbi.nlm.nih.gov/articles/PMC8512725/).

## MIMIC rule-level dictionary audit

An authorized aggregate-only BigQuery audit of the active MIMIC-IV 3.1 diagnosis
dictionary and diagnosis table was completed on 2026-08-18 (job
`bqjob_r396116553d28ecc3_000001a0148c76f7_1`). Among 1,576 admissions carrying the
candidate SAH code rule (`430%` or `I60%`), 1,574 had no concurrent traumatic-SAH flag
and 2 had both SAH and traumatic-SAH evidence under the implemented `S06.6%` or
traumatic-title rule. A further 1,475 admissions had a traumatic flag without a
candidate SAH code. Only aggregate counts were returned; no patient or admission
identifiers were exported.

This audit confirms that the implemented code/title rules are executable and that
traumatic evidence is actively excluded from the MIMIC candidate cohort. It does not
estimate sensitivity, positive predictive value, or false-negative rates, and it is
not a manual-chart or imaging adjudication.

## Applicability decision

The external evidence supports ICD-9-CM `430` and ICD-10-CM `I60` as reasonable candidate-identification codes for an exploratory administrative-data study. It does not establish MIMIC-specific sensitivity or positive predictive value and does not validate the current free-text dictionary-title fallback by itself.

## Disposition for this exploratory release

The external studies and the aggregate MIMIC dictionary audit provide an auditable
external and implementation basis for the candidate rule. Study-specific manual-chart
validation remains unavailable. The manuscript and RECORD checklist therefore state
that both database-specific algorithms may misclassify cases, that the eICU text
fallback is not a validated diagnostic rule, and that the cohort is suitable for
exploratory descriptive phenotyping rather than diagnostic-accuracy or clinical-use
claims. Future work should include database-specific chart/imaging adjudication when
permitted by the applicable data-access and governance process.

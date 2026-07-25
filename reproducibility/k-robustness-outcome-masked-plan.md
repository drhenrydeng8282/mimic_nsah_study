# Outcome-masked K robustness reassessment plan

**Plan status:** frozen before reassessment execution  
**Freeze date:** 2026-07-25 Asia/Shanghai  
**Design status:** post-outcome-access exploratory computational reassessment  
**Primary purpose:** assess whether the structural evidence for K=3 remains defensible when every candidate K is evaluated with the same outcome-free diagnostics

## Evidence boundary

The investigators and Codex have already accessed aggregate outcome results. This reassessment therefore cannot restore prospective outcome blinding and must not be described as independent unless it is executed and adjudicated by another appropriately authorized analyst who has not reviewed the outcome results.

The executable reassessment is outcome-masked at the data-access boundary:

- allowed input columns: `subject_id` and the eight frozen 0-48 h clustering features;
- allowed cohort predicate: `eligible_primary_analysis = 1`;
- prohibited inputs: hospital or ICU mortality, length of stay, anemia, transfusion, severity scores, treatments, aneurysm variables, and every other downstream characterization or outcome field;
- no patient-level row, identifier, feature value, assignment, centroid, or transform parameter may be printed or written to the public workspace;
- only aggregate diagnostics may be written to BigQuery or retained for manuscript review.

## Frozen candidate set and pipeline

- Candidate cluster counts: K=2, K=3, K=4, and K=5.
- Features, in order:
  1. minimum hemoglobin;
  2. minimum GCS motor score;
  3. minimum mean arterial pressure;
  4. maximum shock index;
  5. minimum oxygen saturation;
  6. maximum creatinine;
  7. maximum INR;
  8. minimum platelet count.
- Transformations: `log1p` for creatinine and INR.
- Missing data: derivation-frame median imputation.
- Scaling: derivation-frame standardization.
- Dimension reduction: three principal components.
- Clustering: K-means with reference seed 42 and `n_init = 100`.
- Label ordering: the frozen direction-weighted physiological severity rule; mortality is not used.

## Diagnostics applied identically to every K

1. Silhouette, Calinski-Harabasz, Davies-Bouldin, inertia, and minimum cluster size.
2. Two hundred full-pipeline bootstrap iterations grouped by `subject_id`, refitting imputation, scaling, PCA, and K-means in every iteration.
3. Overall and out-of-bag adjusted Rand indices.
4. Cluster-specific Jaccard similarity after optimal label alignment.
5. One hundred repeated K-means fits with fixed preprocessing and distinct recorded seeds.
6. Assignment-margin distributions in PCA space, defined as the second-nearest minus nearest centroid distance.
7. Standardized feature centers and cluster sizes for outcome-free profile adjudication.

## Frozen interpretation rules

- A reference-fit cluster proportion below 5% triggers a small-cluster warning and makes that K ineligible as the preferred working resolution.
- Median full-pipeline bootstrap ARI below 0.70 precludes describing the overall partition as stable.
- Median cluster-specific Jaccard below 0.75 precludes giving that cluster a definitive clinical phenotype name.
- Material multi-seed disagreement must be reported and downgrades the solution to structural exploration.
- No single internal index is designated as determinative, and the program does not automatically select a winning K.
- If more than one K remains admissible, the manuscript must report the ambiguity. K=3 may be retained for display only if its outcome-free profiles add a clinically coherent neuro-systemic distinction without violating the size or stability rules.
- Downstream outcomes may be summarized only after this structural reassessment is frozen and completed. They may not be used to revise these rules or retroactively rank K.
- Results unfavorable to K=3 must be retained and reported.

## Independence option

For a genuinely independent post hoc outcome-masked reassessment, an authorized analyst who has not viewed the outcomes should:

1. receive this frozen plan and the exact script hash;
2. execute the script in an approved environment;
3. review only the aggregate structural diagnostics and standardized profiles;
4. record the adjudication before receiving any downstream outcome summary; and
5. sign and date a short receipt stating whether K=3, another K, or no unique K was supported.

## Planned outputs

- aggregate K-selection metrics;
- aggregate overall bootstrap stability by K;
- aggregate cluster-specific Jaccard stability by K;
- aggregate multi-seed stability by K;
- aggregate assignment-margin summaries by K and phenotype;
- aggregate standardized feature centers by K and phenotype;
- run metadata containing the plan hash, script hash, package versions, random seeds, BigQuery job identifiers, and explicit non-independence status for the Codex-assisted execution.

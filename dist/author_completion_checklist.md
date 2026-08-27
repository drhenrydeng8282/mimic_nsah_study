# Author Completion and Authorized Reanalysis Checklist

This is the single handoff list for work that cannot be completed from the current public, aggregate repository state. Items are separated so form-filling is not confused with analyses that require an authorized MIMIC/eICU user.

## A. Authors and institution must complete

- [x] Confirm the author names, order, degrees, affiliations, corresponding-author designations, email addresses, and ORCID identifiers now entered in the manuscript and ESM from `tmp/authors.md`.
- [x] Enter the recommended CRediT allocation in the English and Chinese manuscript sources as instructed on 2026-08-17.
- [x] Obtain each author's factual confirmation of their entered CRediT roles.
- [x] Obtain final manuscript approval from all authors.
- [x] Prepare one ICMJE disclosure-of-interest form per author. Five author-specific DOCX files are present under `dist/icmje/`, as confirmed by the corresponding author on 2026-08-18. Each author should review and complete any required signature/date or portal confirmation before the files are uploaded during submission; record "nothing to disclose" where applicable (ICM submission guidelines, verified 2026-08-17: https://link.springer.com/journal/134/submission-guidelines).
- [x] Record the author-supplied declarations: no funding was received, there was no sponsor role, and the authors have no relevant financial or non-financial interests to disclose.
- [x] Confirm that there are no acknowledgements or non-author contributors; the English and Chinese manuscript declarations record "Acknowledgements: None" / "致谢：无致谢对象". Confirmed by the corresponding author on behalf of all authors on 2026-08-18.
- [x] Record the author-supplied institutional ethics determination and approved wording: the retrospective secondary analysis was approved by the Medical Ethics Committee, Zhongnan Hospital of Wuhan University (approval No. 2026298K; 19 August 2026), and the committee waived individual informed consent because the study used pre-existing de-identified data without direct participant contact or intervention. Entered in both manuscript sources on 2026-08-27; retain the signed approval document for editorial verification if requested.
- [ ] Confirm with the responsible ethics office that approval No. 2026298K covers the retrospective secondary analyses initiated before the 19 August 2026 approval date, and retain written clarification for the journal if requested; do not describe the approval as prospective unless the institution confirms that status.
- [x] Confirm that every data analyst completed the applicable PhysioNet credentialing, training, and data-use requirements. Confirmed by the corresponding author on behalf of the study team on 2026-08-18.
- [x] Confirm the final code repository URL: `https://github.com/drhenrydeng8282/mimic_nsah_study` (confirmed by the author on 2026-08-28).
- [ ] Before upload, update that repository to the complete disclosure-cleared release corresponding to the submitted manuscript, create the final immutable tag/release, record any applicable institutional release approval, and approve the final data-availability and code-availability statements.
- [x] Confirm originality and no simultaneous submission; confirm that there is no prior abstract, congress presentation, preprint, related manuscript, or undisclosed cohort/content overlap. Confirmed by the corresponding author on behalf of all authors on 2026-08-18.
- [x] Confirm the exact AI tools/providers and the recorded scope: Google Gemini for initial drafting; OpenAI Codex for analytical/reproducibility code and documentation development or review, execution orchestration, editorial revision, citation-metadata cross-checking, and formatting. Confirmed by the corresponding author on behalf of all authors on 2026-08-18.
- [x] Confirm that the authors reviewed and revised every AI-assisted analytical code change, reported number, citation, interpretation, and passage incorporated into this work, made or explicitly approved all scientific and editorial decisions, and accept full responsibility for accuracy, originality, and integrity. Confirmed by the corresponding author on behalf of all authors on 2026-08-18.
- [x] Confirm the complete project-history data boundary, including the 2026-07-11 Gemini/Antigravity workflow: restricted patient-level records remained in the authorized environment, and external AI services received no clinical notes, credentials, or derived-sensitive transform bundle. Confirmed by the corresponding author on behalf of all authors on 2026-08-18.
- [x] Confirm that no generative-image model created or altered any submitted figure; current provenance records all submitted figures as deterministic Python/Matplotlib outputs from disclosure-reviewed aggregate results. Confirmed by the corresponding author on behalf of all authors on 2026-08-18.
- [x] All authors approve the final Methods subsection "Use of artificial intelligence-assisted tools" and will ensure the same wording is used in any submission-portal AI declaration or cover-letter disclosure. Confirmed by the corresponding author on behalf of all authors on 2026-08-18.
- [ ] Obtain final all-author review of the title-page contribution/acknowledgement placement, ethics/consent declarations, observation-period wording, and revised STROBE/RECORD checklists after the 2026-08-28 update; the prior 2026-08-18 package had been reviewed.

### Confirmed CRediT allocation entered in the manuscripts

This allocation was entered following the user's instruction to use the recommended roles and was reported as confirmed on 2026-08-17.

| Author | Confirmed CRediT roles |
| :--- | :--- |
| Bin Deng | Conceptualization; Methodology; Software; Formal analysis; Data curation; Visualization; Writing – original draft; Project administration |
| Muhammad Ehsan | Methodology; Validation; Investigation; Writing – original draft; Writing – review & editing |
| Li He | Validation; Investigation; Writing – review & editing |
| Wenwen Wu | Methodology; Validation; Supervision; Writing – review & editing |
| Zhiyong Peng | Conceptualization; Methodology; Resources; Supervision; Project administration; Writing – review & editing |

No author is assigned Funding acquisition because the study received no funding. Final manuscript approval is recorded separately and is not itself a CRediT role.

## B. Authorized reanalysis or design decisions

- [x] Retained and documented the descriptive same-hospital association; the current manuscript does not present a 48 h landmark or bedside prediction estimand.
- [x] Counted 1,173 distinct `subject_id` values among 1,186 stays (13 repeated-subject admission rows) and froze subject-grouped full-pipeline bootstrap results.
- [x] Ran the include-all sensitivity analysis without the post-entry `>=5 units/24 h` red-cell exclusion; it added no otherwise eligible cases and did not change the primary cohort.
- [x] Address NSAH identification uncertainty: external validation evidence is recorded in `reproducibility/nsah-identification-validation.md`; an aggregate MIMIC dictionary audit on 2026-08-18 found 1,574/1,576 candidate SAH admissions without a traumatic flag and 2/1,576 with overlapping traumatic evidence. The Methods, Discussion, ESM, and RECORD checklist retain the absence of manual-chart validation and possible misclassification; no diagnostic-accuracy claim is made. Future chart/imaging validation remains desirable.
- [x] Reconciled the implemented exploratory regression formula with `sap.md` v1.0.1 and recorded the post-outcome documentation correction, unadjusted multiplicity, and stay-level covariance in the deviations log; no analysis result changed.
- [x] Froze data provenance: query dates, source table versions, row counts, analysis environment, package lock, and immutable analysis artifact hashes.
- [x] Conduct a final disclosure-control review of all aggregate tables and figures before public release. Confirmed by the corresponding author on behalf of all authors on 2026-08-18.
- [x] Provide dated author approval for public aggregate disclosure; the corresponding author approved the current manuscript, ESM, figure, and code-repository scope on behalf of all authors on 2026-08-18. This does not assert a separate institutional approval where one is required.
- [x] Exported and privately hashed a versioned `DERIVED_SENSITIVE` MIMIC transform bundle, reran eICU through the fail-closed pure-evaluation entry point, and reconciled the resulting 539/222/82 aggregates on 2026-07-24.
- [x] Assessed eICU hospital dependence with 2,000 hospital-cluster bootstrap replicates and 66 leave-one-hospital-out analyses; only aggregate outputs without hospital identifiers were retained.

## C. Technical production before upload

- [x] Regenerated the English manuscript, Chinese reference manuscript, ESM, and STROBE PDFs from the current 2026-08-28 sources; the final 14/15/24/2-page files passed all-page visual QA and contain the current ethics/checklist wording.
- [x] Added `scripts/convert_manuscript_to_docx.py` and used it to regenerate the journal-preferred editable DOCX from the current English source; its 13-page LibreOffice render passed all-page visual QA and contains the current ethics/consent wording.
- [x] Regenerate charts as vector artwork or at the journal-required effective resolution. Referenced figures now have 600 dpi PNG and vector PDF versions; final production should prefer the vector files.
- [x] Regenerated the ESM PDF after the 2026-08-28 status update; the final 24-page file passed all-page visual QA.
- [x] Rechecked the final main-text word count (2,933), structured abstract (250 words), take-home message (60 words), three-main-figure limit, accessibility text, and canonical file naming after regeneration.
- [ ] Add final page-number mapping to the reporting checklists after the current pagination and obtain final all-author review before upload.

## D. Already completed in this revision

- [x] Verified all cited identities and metadata; no unresolved cited key, duplicate DOI/PMID, or known retraction was found.
- [x] Added the official MIMIC-IV 3.1, eICU-CRD 2.0, PhysioNet, STROBE, and RECORD citations where they support the text.
- [x] Corrected SAHARA publication metadata and narrowed the claim to its supported 12-month outcome.
- [x] Designated `manuscript_non_traumatic_sah_phenotypes_cited.md` as the reviewed English submission source and aligned `manuscript_non_traumatic_sah_phenotypes_cn_cited.md` to it on 2026-07-23.
- [x] Kept the English structured abstract within 250 words, retained five keywords, kept the take-home message within 65 words, and retained three correctly matched main figures.
- [x] Removed non-central prediction-model results from the submission manuscript because the current analysis does not establish a time-anchored, leakage-free bedside prediction estimand.
- [x] Reframed mortality findings as descriptive same-hospital associations and documented the 0-48 h outcome-overlap limitation.
- [x] Removed the admission-origin Cox/Kaplan-Meier results from the submission manuscript and documented the future-informed phenotype, within-window death, and competing-discharge boundary in the ESM.
- [x] Corrected the analysis unit to 1,186 ICU stays from 1,173 patients and synchronized the subject-grouped bootstrap ARI (mean 0.8554).
- [x] Completed pure frozen eICU re-execution with counts 539/222/82; corrected stay-level alignment gives de novo ARI 0.605, interpreted as moderate but incomplete structural concordance rather than confirmatory external validation.
- [x] Added hospital-clustered precision and single-hospital influence analyses; the mortality order remained in all 66 leave-one-hospital-out analyses.
- [x] Reclassified the hemoglobin-free anemia analysis as post hoc exploratory and reported the specification-sensitive odds ratios (0.99 versus 1.54).
- [x] Completed a bilingual language, AI-pattern, and unsupported-claim audit without changing reported study estimates.
- [x] Prepared STROBE and RECORD mappings and a submission-readiness review; RECORD 1.2, 6.2, 7.1, and 22.1 are complete in the local release-ready sources as of 2026-08-28, including verified validation citations and the final repository URL.
- [x] Regenerated all referenced figures as 600 dpi PNG plus vector PDF and removed conflicting embedded figure numbers.
- [x] Corrected the MIMIC-IV 3.1 coverage period to 2008-2022 against the official version page.
- [x] Reconciled phenotype label ordering with the outcome-blind physiological severity-score implementation.
- [x] Added draft governance, study/run manifests, DAG, provenance, seed, deviation, issue-register, and release-audit artifacts.
- [x] Added a tested PDF-build guard that blocks unresolved Pandoc citation syntax.
- [x] Superseded the historical mixed-version APACHE/APS summaries, verified the upstream one-row-per-stay APACHE IVa rule, and restored corrected aggregate APACHE IVa severity characterization after the authorized rerun.
- [x] Reconciled the ESM to Tables S1–S16 and Figs. S1–S5, expanded the codebook and cross-database feature mapping, corrected eICU anemia denominators, and visually inspected all 23 current ESM pages.
- [x] Passed Pandoc 3.10 citeproc preflights for the reviewed English and aligned Chinese manuscripts with no unresolved citation keys; rebuilt the then-current DOCX and all four PDFs on 2026-08-18 and completed all-page visual QA. This historical production pass was superseded for upload purposes by the 2026-08-27 ethics and checklist updates.
- [x] Rebuilt the current editable English DOCX through `scripts/convert_manuscript_to_docx.py` and all four PDFs through `scripts/convert_manuscript_to_pdf.py` on 2026-08-28; all 13 rendered DOCX pages and all 55 PDF pages passed visual and structural QA.

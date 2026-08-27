# Reproducibility Release Audit

**Release ID:** MIMIC-NSAH-PHENO-01-freeze-20260716

**Status:** `FROZEN_EXPLORATORY`
**Reproducibility level achieved:** Computational/statistical analysis freeze in an authorized environment; restricted source access is required to rerun.

## Source and environment

- [x] MIMIC-IV 3.1 and eICU-CRD 2.0 are explicit.
- [x] Source access date and key BigQuery job provenance are recorded.
- [x] Derived concepts are tied to the PhysioNet MIMIC-IV 3.1 release; no separate local MIMIC-Code checkout was used.
- [x] The annotated freeze tag is the immutable repository entry point.
- [x] Python dependencies are exactly locked with distribution hashes.
- [x] GoogleSQL and local tool versions are recorded.
- [x] Credentials and environment-variable values are excluded.

## Determinism and execution

- [x] Random seeds and subject-grouping rules are registered.
- [x] Pipeline stages map the reported result path.
- [x] Repository tests, syntax checks and freeze guardrails pass in the locked Python 3.12 environment.
- [x] Authorized MIMIC and eICU end-to-end reruns completed.
- [x] SQL dry-run, row-grain, duplicate-key and time-window QC passed.
- [x] Regenerated aggregate results were reconciled with manuscripts, ESM and figures.

## Provenance

- [x] Principal SQL, Python, manuscript and reference files have final hashes.
- [x] Manuscript components map to DAG stages.
- [x] Eight referenced figure triplets were regenerated from frozen aggregate tables as 600 dpi PNG/vector PDF/editable EPS and visually reviewed; four exploratory outputs remain excluded from submission.
- [x] Artifact provenance records generating run IDs and hashes.
- [x] Freeze commit/tag and clean-worktree assertion are recorded.

## Data governance

- [x] Public code and restricted data boundaries are documented.
- [x] The final GitHub repository URL, `https://github.com/drhenrydeng8282/mimic_nsah_study`, is confirmed by the author and recorded in both manuscript sources and the submission manifest.
- [ ] RECORD 1.2/6.2/7.1/22.1 and the local release content are complete; synchronize the repository to the disclosure-cleared submission release, create the corresponding immutable tag/release, and record any applicable institutional release approval.
- [x] No patient-level rows, credentials, timestamps, assignments or restricted caches are included.
- [x] Secret/path scan is required in final verification.
- [x] Local aggregate disclosure review is recorded.
- [x] The corresponding author approved the current aggregate public-disclosure scope on behalf of all authors on 2026-08-18; this approval does not assert a separate institutional approval where one is required.
- [x] Non-zero public cells below 10 and adjacent small cohort transitions are suppressed.
- [x] Derived patient-level/model artifacts remain restricted.
- [x] Users must obtain their own authorized data access.
- [x] Substantive Gemini/Codex assistance is disclosed in Methods; repository evidence records Python/Matplotlib figure generation and the governed aggregate-only AI boundary.
- [x] The corresponding author confirmed the complete AI-use scope, human verification/accountability, absence of generative-image creation, and the restricted-data boundary across the complete project history on behalf of all authors on 2026-08-18.

## Freeze verdict

The analysis is frozen as retrospective and exploratory. Changes to cohort logic, preprocessing, outcomes, models, reported values, or interpretation require a new version and deviation entry. This verdict does not mean submission-ready. Institutional ethics approval (Medical Ethics Committee, Zhongnan Hospital of Wuhan University; approval No. 2026298K; 19 August 2026), the individual informed-consent waiver, and Helsinki-compliance wording are recorded in both manuscript sources; institutional clarification that the approval covers analyses initiated before the approval date remains pending. The current DOCX and all four PDFs were regenerated from the 2026-08-28 sources and passed all-page QA. RECORD 1.2/6.2/7.1/22.1 and the local release content are complete, so the author can now synchronize the confirmed repository and create the final tag/release; final checklist page-number mapping, all-author review, and independent rereview also remain open. The entered CRediT roles, AI-use statements, and author approval of the aggregate public-disclosure scope were confirmed on behalf of all authors on 2026-08-18.

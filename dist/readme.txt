Generation and Review Metadata
==============================

- Original analysis/manuscript Markdown source: Gemini (Gemini 3.5 Flash) / Antigravity outputs from 2026-07-11
- Citation audit, scientific-language revision, humanization, and submission-readiness review: Codex, 2026-07-16
- Citation-claim re-audit, current-guideline update, and bilingual output regeneration: Codex, 2026-08-04
- Purpose/Methods/Results/Conclusion reconciliation and reproducibility metadata update: Codex, 2026-07-22
- Chinese cited-manuscript alignment with the reviewed English source: Codex, 2026-07-23
- Main-figure integration: Codex, 2026-08-03; Fig. 3 legend correction: Codex, 2026-08-04; current manuscript/ESM PDF regeneration and all-page visual QA: Codex, 2026-08-17
- Target journal: Intensive Care Medicine, Original Paper
- Current verdict: remediation completed for repository-local blocking/major defects; manuscript review is pending independent rereview and submission remains not ready
- Governance scope of this revision: authorized local eICU processing plus public code/documentation and aggregate-reviewed outputs; no patient-level or hospital-identified result was printed, exported, or committed

Canonical artifacts
-------------------

- manuscript_non_traumatic_sah_phenotypes_cited.md: reviewed English submission manuscript
- docx/manuscript_non_traumatic_sah_phenotypes_en.docx: editable English DOCX generated with Pandoc 3.10 citeproc
- manuscript_non_traumatic_sah_phenotypes_cn_cited.md: Chinese reference manuscript aligned to the reviewed English source on 2026-07-23
- electronic_supplementary_material.md: ESM source
- references.bib and journal.csl: verified citation inputs
- strobe_checklist.md and record_checklist.md: reporting-guideline mappings
- manuscript_review_report.md: multidisciplinary review verdict and issue register
- submission_manifest.md: live ICM requirement and file manifest
- author_completion_checklist.md: the single list of author-only, authorized-reanalysis, and technical-production tasks
- citation_update_report.md and related CSV/log files: citation provenance and verification evidence

Important production warning
----------------------------

The four files under dist/pdf/ were rebuilt from the current Markdown sources on 2026-08-17 using Pandoc 3.10 citeproc, Python-Markdown 3.10.2, and WeasyPrint 69.0. All 51 PDF pages (English 12, Chinese 13, ESM 23, STROBE 3) were rendered with Poppler and visually inspected; no clipping, overlap, missing glyphs, unresolved citations, split legends, or orphaned figure numbers were found, and all fonts are embedded. PDF rendering used existing disclosure-reviewed aggregate sources and did not execute BigQuery or access patient-level data. The English DOCX was not rebuilt and remains stale. These PDFs remain non-submission artifacts while author metadata, declarations, institutional aggregate-disclosure approval, and independent post-remediation review are open. See pdf/generation-manifest.yaml.

Current manuscript preparation status
-------------------------------------

- The citation-aware English `_cited.md` file is the reviewed submission source; the Chinese cited manuscript mirrors its structure, quantitative results, citations, figure references, interpretation boundaries, declarations, and ESM description.
- Eighteen cited keys in nineteen citation clusters resolve to verified bibliography entries; no unresolved cited identity, duplicate DOI/PMID, or known retraction was found. A 2026 ESO/EANS/ESMINT aSAH guideline now supports the narrow contemporaneity claim for clinical grading scales; exact database-version records replace the mismatched PhysioNet 2000 platform citation.
- The English structured abstract is 250 words, the take-home message is 60 words, and the main text remains under the 3,000-word Original Paper limit.
- The main manuscript contains three figures, within the current ICM Original Paper allowance. Figure 3 integrates MIMIC outcomes with exploratory eICU frozen-transport ordering in one composite display. A previously referenced severity-score figure remains excluded because it displays MIMIC SOFA/SAPS II/OASIS/LODS rather than the eICU APACHE variables described in the Results.
- All referenced figures have 600 dpi RGB PNG, vector PDF, and editable EPS versions; Arial fonts are embedded, physical widths do not exceed 174 mm, and titles/captions remain outside the illustrations.
- Non-central prediction-model results were removed from the submission manuscript because the current cross-validation has unresolved leakage and patient-grouping risk.
- Mortality findings are framed as descriptive same-hospital associations because the 0-48 h feature window may overlap the outcome; admission-origin Cox/Kaplan-Meier results are excluded from the submission manuscript.
- The MIMIC analysis unit is 1,186 ICU stays from 1,173 patients; subject-grouped bootstrap mean ARI is 0.8554.
- The authorized 2026-07-24 eICU pure frozen evaluation assigned 539/222/82 patients, with mortality 5.4%/25.7%/42.7%. The derived-sensitive transform bundle remains private; its SHA-256 hash, source identifiers, and BigQuery job provenance are recorded.
- Hospital-level robustness used 2,000 hospital-cluster bootstrap replicates and 66 leave-one-hospital-out analyses; both higher-risk-group contrasts remained separated and the mortality order was retained in 66/66 omissions.

Next authoritative action
-------------------------

Work through author_completion_checklist.md, complete author/institutional approval, then rerun the independent manuscript and reproducibility reviews. submission_manifest.md must show both upstream gates passed before the package is called submission-ready.

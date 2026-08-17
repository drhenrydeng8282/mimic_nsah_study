# Main-figure eICU Integration Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Integrate the exploratory eICU frozen-transport results into main Fig. 3 while preserving the ICM three-figure limit and all interpretive boundaries.

**Architecture:** Extend the existing aggregate-only matplotlib figure generator so Fig. 3 consumes both MIMIC and eICU summary tables. Keep the manuscript source canonical, propagate the figure contract into bilingual prose and provenance files, and regenerate publication artifacts from those sources.

**Tech Stack:** Python 3, matplotlib, pytest, Pandoc 3 citeproc, WeasyPrint, LibreOffice/Poppler render QA.

## Global Constraints

- Process only public code and aggregate-reviewed outputs; do not access patient-level data.
- Keep exactly three main figures and no main tables.
- Describe eICU as exploratory frozen transport, not confirmatory external validation.
- Preserve small-cell suppression for non-zero cells below 10.
- Keep English and Chinese figure paths and scientific boundaries aligned.

---

### Task 1: Lock the composite-figure behavior with tests

**Files:**
- Modify: `tests/test_manuscript_figure_outputs.py`
- Modify: `tests/test_manuscript_output_paths.py`

**Interfaces:**
- Consumes: `fig3_outcomes_anemia()` and the bilingual Markdown sources.
- Produces: regression expectations for eight panel labels, both aggregate inputs, three main figures, and bilingual Fig. 3 legends.

- [ ] **Step 1: Add figure tests using complete MIMIC and eICU aggregate fixtures**
- [ ] **Step 2: Add manuscript tests for the composite Fig. 3 path, eICU citation, and three-figure limit**
- [ ] **Step 3: Run the focused tests and confirm failure because Fig. 3 still has four panels and MIMIC-only wording**

### Task 2: Implement the aggregate-only composite figure

**Files:**
- Modify: `scripts/generate_manuscript_figures.py`
- Regenerate: `dist/figures/fig3_outcomes_anemia.png`
- Regenerate: `dist/figures/fig3_outcomes_anemia.pdf`
- Regenerate: `dist/figures/fig3_outcomes_anemia.eps`

**Interfaces:**
- Consumes: `MIMIC_OUTCOME_SQL`, `EICU_OUTCOME_SQL`, and `EICU_PREDICTED_MORTALITY_SQL`.
- Produces: an eight-panel Fig. 3 with MIMIC panels a-d and eICU panels e-h.

- [ ] **Step 1: Add eICU count fields to the aggregate query**
- [ ] **Step 2: Refactor binomial panel drawing so both rows use consistent colors, hatches, labels, and Wilson intervals**
- [ ] **Step 3: Render the APACHE-predicted mortality median panel without presenting it as a calibrated prediction analysis**
- [ ] **Step 4: Run focused tests and confirm they pass**
- [ ] **Step 5: Regenerate Fig. 3 and visually inspect it at publication size**

### Task 3: Reconcile bilingual manuscripts and package metadata

**Files:**
- Modify: `dist/manuscript_non_traumatic_sah_phenotypes_cited.md`
- Modify: `dist/manuscript_non_traumatic_sah_phenotypes_cn_cited.md`
- Modify: `dist/submission_manifest.md`
- Modify: `dist/author_completion_checklist.md`
- Modify: `dist/readme.txt`
- Modify: `reproducibility/artifact-provenance.csv`
- Modify: `scripts/prompt_for_regenerating_manuscript.md`

**Interfaces:**
- Consumes: the regenerated Fig. 3 and live ICM requirements retrieved on 2026-08-03.
- Produces: consistent bilingual citations, legends, requirements, provenance, and future-generation instructions.

- [ ] **Step 1: Update English and Chinese Fig. 3 legends and cite Fig. 3 in the eICU Results subsection**
- [ ] **Step 2: Record three main figures and the live ICM illustration wording in package metadata**
- [ ] **Step 3: Mark the standalone eICU panel as superseded by the composite main figure while keeping historical excluded figures excluded**
- [ ] **Step 4: Run manuscript consistency tests**

### Task 4: Rebuild and verify publication artifacts

**Files:**
- Regenerate: `dist/docx/manuscript_non_traumatic_sah_phenotypes_en.docx`
- Regenerate: `dist/pdf/manuscript_non_traumatic_sah_phenotypes_en.pdf`
- Regenerate: `dist/pdf/manuscript_non_traumatic_sah_phenotypes_cn.pdf`
- Regenerate: `dist/pdf/electronic_supplementary_material.pdf`
- Regenerate: `dist/pdf/strobe_checklist.pdf`
- Modify: `dist/pdf/generation-manifest.yaml`

**Interfaces:**
- Consumes: canonical Markdown, bibliography, CSL, and regenerated figures.
- Produces: current editable and rendered non-submission artifacts with recorded hashes and QA status.

- [ ] **Step 1: Run citation-aware Pandoc DOCX generation**
- [ ] **Step 2: Run the repository PDF converter**
- [ ] **Step 3: Render every DOCX/PDF page to PNG and inspect for clipping, overlap, page-break, and figure-legibility defects**
- [ ] **Step 4: Update hashes, page counts, tool versions, live requirement date, and remaining blockers in the generation manifest**
- [ ] **Step 5: Run the full test suite and cross-artifact consistency searches**

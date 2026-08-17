# Submission Manifest

## Target and verdict

- Journal: Intensive Care Medicine
- Article type: Original Paper
- Stage: Initial submission preparation
- Authoritative instructions: https://link.springer.com/journal/134/submission-guidelines
- Requirements rechecked: 2026-08-17
- Package verdict: **NOT READY**

The bilingual Markdown sources are semantically aligned and reconciled to the authorized eICU rerun, and main Fig. 3
integrates the MIMIC and exploratory frozen-transport result gradients while retaining
the journal's three-figure main-manuscript limit. The ESM now contains a consecutively
numbered 16-table/5-figure sequence, operational codebooks, corrected eICU anemia
denominators, corrected stay-aligned de novo concordance metrics, and version-specific
APACHE IVa severity characterization; invalid historical mixed-version summaries remain superseded.
The package remains not
submission-ready because author/title metadata, declarations, institutional
aggregate-disclosure approval, and independent review remain open.

## Upstream gates

| Gate | Current status | Evidence | Consequence |
| :--- | :--- | :--- | :--- |
| manuscript_review | `pending_independent_rereview` | `reproducibility/bundles/manuscript-review.yaml` | No READY claim is valid after the 2026-07-24 remediation |
| reproducibility_release | `blocked_external_actions` | `reproducibility/bundles/release.yaml` | Public release approval remains outstanding; the derived-sensitive transform rerun is complete |
| submission | `blocked` | `dist/author_completion_checklist.md` | Do not upload |

## Live requirements

| Requirement | Current evidence | Status |
| :--- | :--- | :--- |
| Original Paper main text <=3,000 words | Main text remains below 3,000 words | Pass |
| Structured abstract <=250 words | 250 words | Pass |
| Take-home message <=65 words | 60 words | Pass |
| 3-5 keywords in the Original Paper section; 4-6 in the general Keywords section | Five keywords satisfy both statements | Pass |
| <=30 references | 18 citeproc-resolved references; current 2026 aSAH guideline included | Pass |
| No more than five illustrations, specified as three figures and two tables | Three main figures and no main tables | Pass |
| Editable source | Current Markdown and 2026-08-17 all-page-QA PDF renders are available; the journal-preferred DOCX remains stale and must be rebuilt after author metadata are supplied | Pending DOCX refresh |
| Complete title page and author metadata | Not supplied | Blocking |
| CRediT, ICMJE disclosures, ethics, funding, conflicts | Not confirmed by authors/institution | Blocking |
| Aggregate disclosure approval | Not recorded | Blocking |
| Independent final review | Remediation changed scientific/reporting artifacts | Blocking |

## Current file inventory

| File | SHA-256 | Status |
| :--- | :--- | :--- |
| `manuscript_non_traumatic_sah_phenotypes_cited.md` | `ce10460b6c87bf8053aaa5184e79c3eb1f88bcd89bcd27b81984b12e85d74003` | Current English source; eICU/APACHE evidence and interpretation reconciled; non-submission while gates are open |
| `manuscript_non_traumatic_sah_phenotypes_cn_cited.md` | `f3b7ebaebbff327894dc90abb8856c9cd2cbca6b7d5ce146be97f49cd6ae766a` | Current semantically aligned Chinese reference source |
| `electronic_supplementary_material.md` | `15bb473d59abfa39993ce3dcdb5a6df282ff620443c303b3f346f5566e8a48c5` | Current Tables S1-S16/Figs. S1-S5 ESM source; eICU/APACHE content tests passed; author metadata remains pending |
| `docx/manuscript_non_traumatic_sah_phenotypes_en.docx` | `06192cb10201b4002b0bffaba8633febb78abb86748ce2b966ef5f6618af221f` | Stale against the current source; retain as a non-submission artifact and rebuild before upload |
| `pdf/manuscript_non_traumatic_sah_phenotypes_en.pdf` | `ce865827ca40829e594ccee0e3c0efe4d4ed5ad6b60284317637e44518446737` | Current 12-page local review render from the 2026-08-10 English Markdown; not the journal-preferred editable source |
| `pdf/manuscript_non_traumatic_sah_phenotypes_cn.pdf` | `2dac4cda05ed283e89942e8ca76967784ef252f4c18d796610181cdf55bade09` | Current 13-page Chinese reference render |
| `pdf/electronic_supplementary_material.pdf` | `2e55dd12127d9cd85233ab361c2d6e99fbff2acd02f8854b9f81d54acd30df56` | Current 23-page ESM render; all pages visually inspected; author metadata placeholders remain |
| `pdf/strobe_checklist.pdf` | `4e975abe1a7ae92ec2aa93d96743178a052368327fb244c57c31d9c860064133` | Current 3-page render with corrected S numbering |
| `pdf/generation-manifest.yaml` | `ce894e7f98906966c010a7264822efc18cfba1788be82fd82b87084874a9a8a2` | Records the 2026-08-17 source hashes, resolved intermediates, PDF hashes, toolchain, and all-page visual QA |

## Scientific and governance boundary

- The MIMIC results remain `FROZEN_EXPLORATORY`.
- A 2026-07-25 post-outcome-access, outcome-masked reassessment assessed overall
  ARI, cluster-specific Jaccard, assignment margins, and multiple-seed stability.
  K=2 and K=3 met the frozen structural rules; K=3 is the working resolution,
  not a uniquely optimal or independently outcome-blind choice.
- The 2026-08-10 eICU aggregates come from a pure frozen evaluation using a
  privately hashed transform bundle; they remain exploratory and do not establish
  exact cluster-boundary replication. Stay-aligned de novo clustering showed
  moderate but incomplete agreement (ARI 0.605).
- Historical mixed-IV/IVa APACHE summaries remain superseded. Corrected APACHE IVa
  outputs from one result per stay increase across transported phenotypes and are
  reported as convergent severity characterization, not independent validation.
- Exact transform parameters are `DERIVED_SENSITIVE` and must not be published in
  this repository.
- Repository visibility does not substitute for author/institution disclosure approval.

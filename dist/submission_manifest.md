# Submission Manifest

## Target and verdict

- Journal: Intensive Care Medicine
- Article type: Original Paper
- Stage: Initial submission preparation
- Authoritative instructions: https://link.springer.com/journal/134/submission-guidelines
- Requirements rechecked: 2026-07-24
- Package verdict: **NOT READY**

The Markdown sources are reconciled to the authorized eICU rerun, but the existing
PDFs predate those changes and are explicitly stale. The package is not
submission-ready: author/title metadata, declarations, institutional
aggregate-disclosure approval, editable DOCX, post-rerun rendering, and independent
review remain open. The authorized immutable-transform eICU rerun and aggregate-only
hospital-level robustness analyses are complete.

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
| 3-5 keywords | Five keywords | Pass |
| <=30 references | 18 citeproc-resolved references | Pass |
| Maximum five illustrations | Two main figures | Pass |
| Editable source | Markdown available; journal-preferred DOCX absent | Blocking |
| Complete title page and author metadata | Not supplied | Blocking |
| CRediT, ICMJE disclosures, ethics, funding, conflicts | Not confirmed by authors/institution | Blocking |
| Aggregate disclosure approval | Not recorded | Blocking |
| Independent final review | Remediation changed scientific/reporting artifacts | Blocking |

## Current file inventory

| File | SHA-256 | Status |
| :--- | :--- | :--- |
| `manuscript_non_traumatic_sah_phenotypes_cited.md` | `b60534ad48dd92496c07a73249cb61c3ca1b3cb67e6091cb26775d12abd611b6` | Current English source; non-submission while gates are open |
| `manuscript_non_traumatic_sah_phenotypes_cn_cited.md` | `b910d0b4aee39d485a4a9d1e38667183bf9f2a11d931e5e49ec86c23abed08b2` | Current Chinese reference source |
| `electronic_supplementary_material.md` | `79ec4e8b5e05379883644084c02d9ac522711b65517770d0861cd457061198db` | Current ESM source |
| `pdf/manuscript_non_traumatic_sah_phenotypes_en.pdf` | `a4f278ff3a837ff5052ed4a0cf3bc47290b0f47c31ec3ebdee37d406bf38924a` | Pre-K-robustness 14-page render; stale |
| `pdf/manuscript_non_traumatic_sah_phenotypes_cn.pdf` | `00b3a8ec57708cdd1fcdf7d2442671b3014ec2229cebb6786efa718b6f3c4bc5` | Pre-K-robustness 12-page reference render; stale |
| `pdf/electronic_supplementary_material.pdf` | `033f3442bdd7aa52e43c8f61fcc0a46c8f15f9ec7a1ac14b4a9323bd7441ae38` | Pre-K-robustness 18-page render; stale |
| `pdf/strobe_checklist.pdf` | `8f0e82e33b530ad28905a3de5bdc3c43122d070bec35f1d251973eb4bfc618e0` | Current 3-page render |
| `pdf/generation-manifest.yaml` | `e28ee3e7531e880c7e948f5ca100abdd9939bec2d77516c0231de83f956c1178` | Records the pre-K-robustness render and marks it stale against current sources |

## Scientific and governance boundary

- The MIMIC results remain `FROZEN_EXPLORATORY`.
- A 2026-07-25 post-outcome-access, outcome-masked reassessment assessed overall
  ARI, cluster-specific Jaccard, assignment margins, and multiple-seed stability.
  K=2 and K=3 met the frozen structural rules; K=3 is the working resolution,
  not a uniquely optimal or independently outcome-blind choice.
- The 2026-07-24 eICU aggregates come from a pure frozen evaluation using a
  privately hashed transform bundle; they remain exploratory and do not establish
  cluster-boundary replication.
- Exact transform parameters are `DERIVED_SENSITIVE` and must not be published in
  this repository.
- Repository visibility does not substitute for author/institution disclosure approval.

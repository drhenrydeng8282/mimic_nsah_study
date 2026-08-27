# Submission Manifest

## Target and verdict

- Journal: Intensive Care Medicine
- Article type: Original Paper
- Stage: Initial submission preparation
- Authoritative instructions: https://link.springer.com/journal/134/submission-guidelines
- Springer Nature AI guidance: https://group.springernature.com/gp/group/ai/ai-guidance-for-our-researchers-and-communities
- PhysioNet LLM/online-service guidance: https://physionet.org/news/post/llm-responsible-use/
- Requirements rechecked: 2026-08-17
- Package verdict: **NOT READY**

The bilingual Markdown sources are semantically aligned and reconciled to the authorized eICU rerun, and main Fig. 3
integrates the MIMIC and exploratory frozen-transport result gradients while retaining
the journal's three-figure main-manuscript limit. The ESM now contains a consecutively
numbered 16-table/5-figure sequence, operational codebooks, corrected eICU anemia
denominators, corrected stay-aligned de novo concordance metrics, and version-specific
APACHE IVa severity characterization; invalid historical mixed-version summaries remain superseded.
The supplied author names, order, affiliations, co-first/co-corresponding designations,
emails, ORCID identifiers, funding statement, and competing-interest statement are now
entered in the Markdown sources. The corresponding author confirmed the author metadata,
entered CRediT roles, complete AI-use scope, human-accountability statements, figure-generation
boundary, and complete-project restricted-data boundary on behalf of all authors on 2026-08-18.
Institutional ethics approval, the individual informed-consent waiver, and Helsinki-compliance wording are now complete in both
manuscript sources. The package remains not submission-ready because institutional clarification is still required that the approval
covers analyses initiated before 19 August 2026; repository synchronization/tag creation, final checklist page-number mapping,
final all-author review, and independent review remain open. RECORD items 1.2, 6.2, 7.1, and 22.1 are complete in the local release-ready sources.
The final repository URL is confirmed, so the author can now synchronize the repository and create the final tag/release. The English DOCX
and English/Chinese/ESM/STROBE/RECORD PDFs were regenerated from the current sources on 2026-08-28 and passed all-page visual and structural QA. Five author-specific ICMJE disclosure DOCX
files are prepared for submission-time author review/confirmation and upload. Author approval
of the current aggregate public-disclosure scope was recorded on 2026-08-18.

## Upstream gates

| Gate | Current status | Evidence | Consequence |
| :--- | :--- | :--- | :--- |
| manuscript_review | `pending_independent_rereview` | `reproducibility/bundles/manuscript-review.yaml` | No READY claim is valid after the 2026-07-24 remediation |
| reproducibility_release | `blocked_external_actions` | `reproducibility/bundles/release.yaml` | RECORD release content is complete locally; repository synchronization and final tag/release creation can now proceed, while ethics-timeline clarification and final production/review remain separate submission gates |
| submission | `blocked` | `dist/author_completion_checklist.md` | Do not upload |

## Live requirements

| Requirement | Current evidence | Status |
| :--- | :--- | :--- |
| Original Paper main text <=3,000 words | 2,933 words from Introduction through Conclusion after the RECORD 6.2 validation paragraph, excluding headings, figure legends, declarations, and references | Pass |
| Structured abstract <=250 words | 250 words | Pass |
| Take-home message <=65 words | 60 words | Pass |
| 3-5 keywords in the Original Paper section; 4-6 in the general Keywords section | Five keywords satisfy both statements | Pass |
| <=30 references | 22 citeproc-resolved references, including four verified code-validation records and the current 2026 aSAH guideline | Pass |
| No more than five illustrations, specified as three figures and two tables | Three main figures and no main tables | Pass |
| Editable source | Current Markdown sources contain the 2026-08-28 title-page, ethics/Helsinki, observation-period, and checklist updates; `scripts/convert_manuscript_to_docx.py` generated the current editable English DOCX, and the PDF script generated the current English/Chinese/ESM/STROBE/RECORD files | Production pass; final checklist page-number mapping and non-production gates remain |
| Code repository | Final URL confirmed by the author as `https://github.com/drhenrydeng8282/mimic_nsah_study`; complete local SQL, analysis, figure, environment-lock, and reproducibility content is release-ready | Local RECORD 7.1/22.1 pass; author can now synchronize and create the immutable tag/release |
| RECORD 1.2, 6.2, 7.1, and 22.1 | Abstract states country and database periods; Methods cites four verified code-validation reports and states the absence of database-specific chart validation; complete release code is present locally; access conditions and the final repository URL are stated | Pass in local release-ready sources |
| Complete title page and author metadata | Entered from the supplied author file and confirmed by the corresponding author on behalf of all authors on 2026-08-18; author contributions and `Acknowledgements: None` were moved below the byline/title-page metadata on 2026-08-28 | Pass |
| CRediT, ICMJE disclosures, ethics, funding, conflicts | CRediT roles and prior author approval were confirmed; five author-specific ICMJE DOCX files are prepared for submission-time review/confirmation and upload. Ethics approval by the Medical Ethics Committee, Zhongnan Hospital of Wuhan University (approval No. 2026298K; 19 August 2026), the individual informed-consent waiver, and Helsinki-compliance wording are recorded in both manuscript sources. No funding and no relevant conflicts are recorded. Institutional clarification that the approval covers analyses initiated before the approval date remains pending | Manuscript wording pass; ethics-timeline clarification, final author review, and submission-time ICMJE completion remain |
| Substantive LLM disclosure | Current English/Chinese sources identify Gemini/Codex, purposes, human accountability, scientific-source exclusion, governed data boundary, and figure-generation boundary; the corresponding author confirmed the facts and author approval on behalf of all authors on 2026-08-18 | Pass |
| Generative-AI images | Submitted figures are deterministic Python/Matplotlib outputs from disclosure-reviewed aggregate results; the corresponding author confirmed that no generative-image model created or altered a submitted figure | Pass |
| Restricted-data/AI boundary | The corresponding author confirmed the stated boundary for the complete project history, including the 2026-07-11 Gemini/Antigravity workflow, on behalf of all authors on 2026-08-18 | Pass |
| Aggregate disclosure approval | The corresponding author confirmed completion of disclosure-risk review and approved the current manuscript, ESM, figure, and code-repository public scope on behalf of all authors on 2026-08-18 | Pass |
| Independent final review | Remediation changed scientific/reporting artifacts | Blocking |

## Current file inventory

| File | SHA-256 | Status |
| :--- | :--- | :--- |
| `manuscript_non_traumatic_sah_phenotypes_cited.md` | `89a9089a2b63098ebad281db18c25440899467cae2593bd79a99bb0b5831f6d3` | Current English source with title-page contributions/acknowledgements, ICM-aligned declarations, AI-use disclosure, final code repository URL, ethics approval, consent waiver, Helsinki wording, geographic/time-frame reporting, and RECORD 6.2 validation citations |
| `manuscript_non_traumatic_sah_phenotypes_cn_cited.md` | `2d15476b07647030b124d8449fef65171966fd66ca7b83e54dd018f5b6c9d1b0` | Current semantically aligned Chinese reference source with matched title-page, declarations, repository, ethics/Helsinki, consent-waiver, geographic/time-frame reporting, and RECORD 6.2 validation citations |
| `electronic_supplementary_material.md` | `ce977890b3f6a2f8f0081a9a47d063e614ed02e8d82cbb9df4a26b61dbdf46f3` | Current Tables S1-S16/Figs. S1-S5 ESM source with confirmed author metadata and repository-release readiness wording |
| `record_checklist.md` | `520e65b43606cc642996c4265a068b0725f69d64f004769a50b7b657b0d77c8b` | Current RECORD mapping; items 1.2, 6.2, 7.1, and 22.1 are complete locally and ready for repository synchronization |
| `references.bib` | `060a17d74a61423bdb780fc86c650489af217327634287486912aa77e508fe2d` | Current 27-entry verified bibliography; 22 entries are cited, including four RECORD 6.2 code-validation records |
| `../reproducibility/ai-use-audit.md` | `7a511ffa23facbe11522ae66810f77ef4bf3e5c63e50f0efebf0c4b48495a6de` | ICM/Springer/PhysioNet AI-use audit; all author confirmations recorded on 2026-08-18 |
| `docx/manuscript_non_traumatic_sah_phenotypes_en.docx` | `f2f270de0551ebaade475e3454621b9024ccb4d9eb807db8db55868fb65ad86d` | Current 13-page editable English manuscript generated by the repository DOCX script; all-page visual QA passed and current ethics/consent wording is present |
| `pdf/manuscript_non_traumatic_sah_phenotypes_en.pdf` | `3c9c2935a2939a3f2b3d42763fd9b20634f7fad4bd42c4322f8bb1be97f30845` | Current 14-page English local-review render; all-page visual and structural QA passed |
| `pdf/manuscript_non_traumatic_sah_phenotypes_cn.pdf` | `a97e5669286ee7915ffaad069c84bf432fc3f73eb645a6e92f3fefc1d35f655d` | Current 15-page Chinese reference render; all-page visual and structural QA passed |
| `pdf/electronic_supplementary_material.pdf` | `fa465b3edb4f6afb9ae8bebd57dc21a16e5fd276bd2af86ab7bf8d4421e2bca8` | Current 24-page ESM render; all-page visual and structural QA passed |
| `pdf/strobe_checklist.pdf` | `eda46a532cc7497081731b6d4663777246e8325698799d63f154eadbe545b82b` | Current 2-page compact checklist render; all-page visual and structural QA passed |
| `pdf/record_checklist.pdf` | `bebccf4ec51c98b208e26e87458617eaaceca6b4187ecf90779f79e2ca277315` | Current 2-page compact checklist render; all-page visual and structural QA passed |
| `pdf/generation-manifest.yaml` | `a83fa7cfe31d67daa1691c77e230e77fc9eb49a43d69e28294e9d613769d7e1d` | Current production provenance record binding the current source, script, resolved-intermediate, and output hashes |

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

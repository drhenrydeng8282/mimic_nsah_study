# Data Governance Record

## Current public-release status (updated 2026-08-28)

The corresponding author confirmed on behalf of all authors that the proposed public
manuscript, ESM, figures, and code repository contain no patient-level data, clinical
text, credentials, or other restricted data; that the aggregate results underwent
disclosure-risk review; and that the authors approve the current public scope. The
public aggregate status is therefore `AUTHOR_APPROVED_PUBLIC_AGGREGATE_SCOPE`, and
the governance decision for this non-restricted documentation update is
`PROCEED_PUBLIC_ONLY`. This author approval does not assert institutional approval
where a separate institutional process applies. The final repository URL was confirmed
by the author on 2026-08-28. RECORD 1.2/6.2/7.1/22.1 and the local disclosure-cleared release
content are complete, so synchronization and final tag/release creation can now proceed. The machine-readable status is
`reproducibility/governance-status.yaml`.

The `PROCEED_LOCAL` record below continues to govern authorized restricted analysis
runs, including the 2026-07-24 frozen-transport and hospital-level robustness rerun.
Restricted rows remained in the authorized environment and only aggregate outputs
without hospital identifiers were added to public artifacts.

## Current decision

```yaml
governance_decision: PROCEED_LOCAL
scope: "Authorized local BigQuery dry-run and execution for the declared MIMIC-IV/eICU pipeline; local statistical rerun; aggregate-only QC, reconciliation, and freeze metadata"
data_classes: [PUBLIC, MIMIC_RESTRICTED, DERIVED_SENSITIVE, AGGREGATE_REVIEW]
source_projects_and_versions:
  - "MIMIC-IV 3.1"
  - "eICU-CRD 2.0"
authorized_user_confirmed: true
authorization_confirmation_recorded_at: "2026-07-16 Asia/Shanghai"
processing_destinations:
  - "local workspace"
service_evidence:
  applicability: "not applicable to restricted processing; no restricted rows were sent to an external AI/service"
  verified_on: "2026-07-16"
controls:
  - "Execute restricted processing only through local scripts and the user's authorized BigQuery credentials."
  - "Do not print, upload, commit, or publish patient-level rows or restricted query outputs."
  - "Persist only approved aggregate outputs and non-sensitive job/source provenance in the public workspace."
  - "Do not include credentials, service-account files, tokens, or connection strings in Git."
  - "Apply conservative local disclosure review and suppress non-zero public cells below 10."
  - "Run restricted BigQuery work only in an authorized user's approved environment."
excluded_paths:
  - ".git/"
  - ".env* and credentials"
  - "patient-level exports and local data directories"
  - "notebook outputs, logs, caches, model weights, embeddings, and checkpoints"
release_plan: "Public code and documentation are separated from restricted source data; conservative aggregate review and author approval were recorded on 2026-08-18; derived patient-level data and models remain restricted. The final repository URL was confirmed on 2026-08-28. RECORD 1.2/6.2/7.1/22.1 and the local disclosure-cleared release content are complete; the author can now synchronize the repository, create the final tag/release, and record any applicable institutional release approval. Final independent review remains a separate gate."
blockers:
  - "Synchronize the confirmed repository to the disclosure-cleared submission release, create the final tag/release, and record any applicable institutional release approval."
  - "Complete final independent review after production files are regenerated."
next_review_date: null
```

## Release classes

| Class | Repository examples | Release rule |
| :--- | :--- | :--- |
| PUBLIC | SQL/Python code without patient values, protocol, SAP, templates, tests | May be reviewed for public release after secret/path scanning |
| AGGREGATE_REVIEW | Manuscripts, summary tables, figures, aggregate flow counts | Requires author/institution disclosure review before public release |
| MIMIC_RESTRICTED | Patient-level source or derived rows, event times, identifiers, query caches | Never include in the public repository |
| DERIVED_SENSITIVE | Patient-level labels, assignments, models, weights, embeddings | Keep restricted unless approved through the applicable PhysioNet route |
| SECRET | Credentials, keys, tokens, connection strings | Never read into tools or commit |

## Required re-evaluation

Repeat the governance gate before any BigQuery execution, patient-level file access, external-service upload, public release, or change in processing environment.

# AI Use and Human-Accountability Audit

Status: `AUTHOR_CONFIRMED`  
Target: *Intensive Care Medicine*, Original Paper  
Policy retrieval date: 2026-08-17  
Author confirmation date: 2026-08-18  
Confirmation record: The corresponding author confirmed that the statements below are true and approved the current manuscript AI-use disclosure on behalf of all authors.

## Authoritative requirements

- ICM author instructions: <https://link.springer.com/journal/134/submission-guidelines>
  - Substantive LLM use must be documented in the Methods section when a Methods section exists.
  - AI-assisted copy editing alone need not be declared, but generative editorial work and autonomous content creation fall outside that exception.
  - LLMs cannot be authors; human authors remain accountable for the final text.
- Springer Nature AI guidance: <https://group.springernature.com/gp/group/ai/ai-guidance-for-our-researchers-and-communities>
  - AI-assisted content must be verified; AI cannot fabricate, plagiarize, or serve as an accountable author.
  - Generative-AI images are generally not permitted. Tables, flow charts, and simple numerical graphs that do not contain generated images are outside that image prohibition.
- PhysioNet guidance: <https://physionet.org/news/post/llm-responsible-use/>
  - Credentialed data may not be shared with third parties; cloud/API processing requires verified zero retention, no training, and no human review.

## Recorded use and evidence

| Tool | Recorded role | Repository evidence |
| :--- | :--- | :--- |
| Google Gemini | Initial analysis/manuscript Markdown drafting | `dist/readme.txt` |
| OpenAI Codex | Analytical and reproducibility code/documentation assistance, execution orchestration, citation and manuscript revision, bilingual alignment, figure integration, formatting, and submission review | `dist/readme.txt`; `reproducibility/k-robustness-outcome-masked-plan.md`; `reproducibility/reviews/`; `scripts/run_generate_manuscript_artifacts.sh` |

The manuscript does not treat either tool as an author or a scientific evidence source. Citation identities and metadata are separately recorded in `dist/citation_verification.csv`.

## Restricted-data and figure boundaries

- `DATA_GOVERNANCE.md` records that restricted rows remained in the authorized environment and were not sent to an external AI/service during the governed analyses.
- `reproducibility/artifact-provenance.csv` records submitted figures as outputs of `scripts/generate_manuscript_figures.py` using Python/Matplotlib and disclosure-reviewed aggregate inputs.
- Do not add prompt transcripts, patient-level examples, notes, identifiers, credentials, private transform parameters, embeddings, or model logs to this audit.

## Author confirmations

- [x] The tool names/providers and every stated use are complete and accurate.
- [x] All scientific, analytical, interpretive, and editorial decisions were made or explicitly approved by the authors.
- [x] Every AI-assisted code change, numerical result, citation, interpretation, and passage incorporated into this work was reviewed and revised by the authors.
- [x] The stated restricted-data boundary is true for the complete project history, including the 2026-07-11 Gemini/Antigravity workflow, not only the later governed reruns.
- [x] No generative-image model created or altered a submitted figure.
- [x] All authors approve the exact Methods disclosure and any matching submission-portal or cover-letter statement.

All six confirmations were supplied by the corresponding author on behalf of all authors on 2026-08-18. This closes the AI-use factual-confirmation gate. Unrelated submission blockers remain tracked in `dist/submission_manifest.md` and `dist/author_completion_checklist.md`.

# Main-figure eICU integration design

## Objective

Increase the visibility of the exploratory eICU frozen-transport findings without exceeding the current Intensive Care Medicine Original Paper allowance of three main figures and two tables.

## Selected design

Retain three main figures. Redesign Fig. 3 as a two-row, four-column composite:

- top row: MIMIC hospital mortality, ICU mortality, early anemia, and 0-48 h RBC transfusion;
- bottom row: eICU hospital mortality, ICU mortality, early anemia, and APACHE-predicted hospital mortality;
- columns a-d are MIMIC and columns e-h are eICU;
- P1, P2, and P3 retain the established color, hatch, and direct-label encodings;
- MIMIC binomial panels show n/N (%) and Wilson intervals, with small RBC cells suppressed;
- eICU binomial panels show n/N (%) and Wilson intervals using frozen assignment denominators 539, 222, and 82;
- the eICU APACHE-predicted mortality panel shows medians (%) and is explicitly identified as a non-assignment severity criterion;
- the caption calls eICU an exploratory frozen transport assessment, not confirmatory external validation or cluster-boundary replication.

## Manuscript integration

The English and Chinese Results sections will cite Fig. 3 from both the MIMIC outcomes subsection and the eICU transport subsection. The bilingual legends will define the row structure, denominators, uncertainty, suppression rule, and interpretive boundary. The eICU panel remains absent from the ESM figure sequence because it becomes part of main Fig. 3.

## Packaging and provenance

Keep the historical MIMIC severity-score and prediction-performance figures excluded. Update the ICM requirement record to the live 2026-08-03 wording and record three main figures. Update figure provenance, README, author checklist, and regression tests. Rebuild the editable English DOCX and all current PDFs, then perform full-page render QA.

## Acceptance criteria

- Exactly three main figure paths appear, aligned in English and Chinese manuscripts.
- Fig. 3 has eight labeled panels and no embedded title or caption.
- MIMIC and eICU denominators and displayed rates reconcile with frozen aggregate artifacts.
- No manuscript or ESM text calls the eICU result confirmatory external validation.
- Automated tests, citation preflight, DOCX render inspection, and PDF render inspection pass.

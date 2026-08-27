# Submission Render Preflight

**Checked:** 2026-08-28
**Verdict:** CURRENT CITEPROC PREFLIGHT AND DOCX/PDF VISUAL QA PASSED; SUBMISSION REMAINS BLOCKED BY NON-PRODUCTION GATES

The institutional ethics approval, informed-consent waiver, Helsinki-compliance wording, title-page declarations, RECORD 1.2/6.2/7.1/22.1 wording, and observation-period reporting are present in the current English and Chinese sources. The editable English DOCX, all four PDFs, and resolved HTML intermediates were regenerated from those sources on 2026-08-28 and passed visual and structural QA. Ethics-approval timeline clarification, repository synchronization/tag creation, final checklist page-number mapping, final all-author review, and independent rereview remain open.

## Tool availability

| Tool | Status | Role |
| :--- | :--- | :--- |
| Pandoc | Available (3.10) | Citation resolution and bibliography generation |
| Typst | Available (0.15.0) | Optional PDF layout engine; not used in this preflight |
| Google Chrome | Available | Possible PDF renderer after Pandoc creates resolved HTML |
| WeasyPrint | Available (Python package 69.0) | Diagnostic renderer only after citations are resolved |

## Safety behavior verified

`scripts/convert_manuscript_to_pdf.py` now refuses canonical manuscripts containing unresolved `[@citation_key]` syntax. A regression test demonstrates that it exits before creating or overwriting a PDF. The existing English PDF hash remained unchanged during the failed preflight:

`4d700a256e7b246efc4e6df3143b9ca4c00138d2c21d5a92c257517b42a1820c`

This prevents a visually plausible but bibliographically invalid PDF from being mistaken for a submission build.

## 2026-08-28 citation preflight

Pandoc 3.10 successfully rendered the current English and Chinese sources with `--citeproc`, `references.bib`, `journal.csl`, and `--fail-if-warnings`. All 22 cited keys are present in the bibliography and marked `bibliography_eligible: yes`; no unresolved `[@key]` syntax remained. The ESM and STROBE source contain no Pandoc citation keys. The resolved HTML retained under `dist/pdf/resolved/`, the English DOCX, and all four PDFs were regenerated from these inputs on 2026-08-28.

## Commands used for the current render

Run from the repository root:

```bash
python scripts/convert_manuscript_to_docx.py
uv run --offline --python 3.12.9 --with-requirements reproducibility/requirements-bigquery.lock \
  python scripts/convert_manuscript_to_pdf.py
```

The DOCX script and PDF script both use the same canonical English Markdown, bibliography, CSL, citeproc, and `--fail-if-warnings` inputs. The PDF script also produces the current Chinese, ESM, STROBE, and resolved-HTML artifacts.

The equivalent underlying citeproc command for a resolved HTML intermediate is:

Run from `dist/` so relative bibliography, CSL, and figure paths resolve consistently:

```bash
pandoc manuscript_non_traumatic_sah_phenotypes_cited.md \
  --citeproc \
  --bibliography=references.bib \
  --csl=journal.csl \
  --fail-if-warnings \
  --standalone \
  --resource-path=. \
  --to=html5 \
  --output=resolved-manuscript.html
```

Repeat for `electronic_supplementary_material.md` if it contains citations. Preserve the resolved intermediate as build evidence; do not edit it as the manuscript source.

After injecting the journal CSS into the resolved HTML, Chrome can render a diagnostic PDF:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless \
  --disable-gpu \
  --print-to-pdf=pdf/manuscript_non_traumatic_sah_phenotypes_en.pdf \
  resolved-manuscript.html
```

The editable DOCX is created directly from the canonical Markdown and citeproc inputs, not reverse-converted from PDF.

## Post-render inspection completed 2026-08-28

- Numeric citations appear in order and no `[@key]` syntax remains.
- Reference entries are de-duplicated and DOI links are complete.
- Title page, author metadata, declarations, line spacing, page numbers, and line numbering satisfy the final journal instructions.
- No table, figure, caption, or reference entry is clipped.
- Vector PDF and editable EPS figures are available; raster fallbacks are 600 dpi RGB PNG.
- Title page, author contributions, AI disclosure, ethics/consent declarations, representative citations, widest tables, every main figure, the first/middle/final references, and the final page were visually inspected. The English PDF has 14 pages, the Chinese PDF 15 pages, the ESM 24 pages, the STROBE PDF 2 pages, and the rendered English DOCX 13 pages.
- All PDF fonts are embedded; all outputs are non-encrypted and have no empty pages. The DOCX contains no tracked changes or active comments, and its final script-generated render is pixel-identical to the inspected 13-page render.

#!/usr/bin/env bash

set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_root"

uv_run=(
  uv run
  --offline
  --python 3.12.9
  --with-requirements reproducibility/requirements-bigquery.lock
  python
)

"${uv_run[@]}" scripts/convert_manuscript_to_pdf.py
"${uv_run[@]}" scripts/convert_manuscript_to_docx.py


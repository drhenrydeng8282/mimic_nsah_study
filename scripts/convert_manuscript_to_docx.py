#!/usr/bin/env python3
"""Generate the editable English manuscript DOCX with Pandoc citeproc."""

from pathlib import Path
import subprocess
import sys

if __package__:
    from .artifact_cli import accept_legacy_date_arg
else:
    from artifact_cli import accept_legacy_date_arg


def build_command() -> list[str]:
    """Return the canonical Pandoc command for the editable manuscript."""
    return [
        "pandoc",
        "manuscript_non_traumatic_sah_phenotypes_cited.md",
        "--from=markdown",
        "--to=docx",
        "--citeproc",
        "--bibliography=references.bib",
        "--csl=journal.csl",
        "--fail-if-warnings",
        "--standalone",
        "--resource-path=.",
        "--output=docx/manuscript_non_traumatic_sah_phenotypes_en.docx",
    ]


def main() -> None:
    """Generate the canonical editable manuscript under dist/docx/."""
    accept_legacy_date_arg(sys.argv[1:], "convert_manuscript_to_docx.py")
    base = Path("dist")
    output = base / "docx/manuscript_non_traumatic_sah_phenotypes_en.docx"
    output.parent.mkdir(parents=True, exist_ok=True)

    print(f"Converting English manuscript to DOCX in {output.parent}...\n")
    subprocess.run(build_command(), cwd=base, check=True)
    print(f"  ✓ {output.name}  ({output.stat().st_size / 1024:.0f} KB)")
    print(f"\nDone → {output}")


if __name__ == "__main__":
    main()

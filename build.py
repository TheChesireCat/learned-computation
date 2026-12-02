"""Render notes/*.md to HTML with pandoc. Files starting with _ are skipped.

Usage: python build.py   (from this directory)
"""
import pathlib, subprocess, sys

here = pathlib.Path(__file__).resolve().parent
notes = here / "notes"
for md in sorted(notes.glob("*.md")):
    if md.name.startswith("_"):
        continue
    out = md.with_suffix(".html")
    subprocess.run(
        ["pandoc", str(md), "-s", "--katex=https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/", "--template", str(notes / "template.html"), "-o", str(out)],
        check=True,
    )
    print("built", out.relative_to(here))
sys.exit(0)

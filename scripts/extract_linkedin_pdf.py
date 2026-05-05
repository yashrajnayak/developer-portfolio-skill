#!/usr/bin/env python3
"""Extract text from a LinkedIn profile PDF/export.

Tries pdftotext first, then pypdf, then pdfplumber. Text files are copied.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def run_pdftotext(input_path: Path) -> str | None:
    if not shutil.which("pdftotext"):
        return None

    try:
        result = subprocess.run(
            ["pdftotext", "-layout", str(input_path), "-"],
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout
    except subprocess.CalledProcessError:
        return None


def run_pypdf(input_path: Path) -> str | None:
    try:
        from pypdf import PdfReader  # type: ignore
    except Exception:
        try:
            from PyPDF2 import PdfReader  # type: ignore
        except Exception:
            return None

    try:
        reader = PdfReader(str(input_path))
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n\n".join(pages)
    except Exception:
        return None


def run_pdfplumber(input_path: Path) -> str | None:
    try:
        import pdfplumber  # type: ignore
    except Exception:
        return None

    try:
        with pdfplumber.open(str(input_path)) as pdf:
            pages = [page.extract_text() or "" for page in pdf.pages]
        return "\n\n".join(pages)
    except Exception:
        return None


def normalize_text(text: str) -> str:
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    normalized = "\n".join(lines)
    while "\n\n\n" in normalized:
        normalized = normalized.replace("\n\n\n", "\n\n")
    return normalized.strip() + "\n"


def extract_text(input_path: Path) -> str:
    if input_path.suffix.lower() in {".txt", ".md"}:
        return input_path.read_text(encoding="utf-8", errors="replace")

    for extractor in (run_pdftotext, run_pypdf, run_pdfplumber):
        text = extractor(input_path)
        if text and text.strip():
            return text

    raise RuntimeError(
        "Could not extract PDF text. Install poppler pdftotext, pypdf, or pdfplumber, "
        "or ask the user to paste/export the LinkedIn profile as text."
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="LinkedIn PDF/export path")
    parser.add_argument("--out", required=True, help="Output text path")
    args = parser.parse_args()

    input_path = Path(args.input).expanduser().resolve()
    out_path = Path(args.out).expanduser().resolve()

    if not input_path.exists():
        print(f"Input not found: {input_path}", file=sys.stderr)
        return 1

    text = normalize_text(extract_text(input_path))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote extracted LinkedIn text to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

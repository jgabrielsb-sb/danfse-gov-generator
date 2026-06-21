#!/usr/bin/env python
"""Regenerate all PDFs under tests/generated/ from their sibling XML files."""
from __future__ import annotations

from pathlib import Path

from gerador_danfse.api import generate_danfse_pdf

GENERATED_DIR = Path(__file__).resolve().parent.parent / "tests" / "generated"


def main() -> None:
    xml_files = sorted(GENERATED_DIR.rglob("*.xml"))
    if not xml_files:
        print("No XML files found under", GENERATED_DIR)
        return

    for xml in xml_files:
        pdf = xml.with_name(f"generated_{xml.stem}.pdf")
        generate_danfse_pdf(xml, pdf)
        print(f"  {pdf.relative_to(GENERATED_DIR.parent.parent)}")

    print(f"\n{len(xml_files)} PDF(s) regenerated.")


if __name__ == "__main__":
    main()

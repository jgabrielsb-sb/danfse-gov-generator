from __future__ import annotations

from pathlib import Path

import pytest

from gerador_danfse.renderers import pdf_renderer

from gerador_danfse.api import generate_danfse_pdf


def test_generate_danfse_pdf_writes_file(tmp_path: Path) -> None:
    xml = Path("tests/fixtures/gov/nota_gov_1_29154166000144.xml")
    pdf = tmp_path / "out.pdf"
    generate_danfse_pdf(xml, pdf)

    assert pdf.exists()
    assert pdf.stat().st_size > 1000


def test_generate_danfse_pdf_rejects_cancelada_and_substituida(tmp_path: Path) -> None:
    xml = Path("tests/fixtures/gov/nota_gov_1_29154166000144.xml")
    pdf = tmp_path / "out.pdf"

    with pytest.raises(ValueError, match="the invoice can be only CANCELADA or SUBSTITUIDA"):
        generate_danfse_pdf(xml, pdf, is_cancelada=True, is_substituida=True)

    assert not pdf.exists()


@pytest.mark.parametrize(
    ("kwargs", "expected"),
    [
        ({"is_cancelada": True}, "CANCELADA"),
        ({"is_substituida": True}, "SUBSTITUIDA"),
        ({}, None),
    ],
)
def test_generate_danfse_pdf_status_stamp(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, kwargs: dict, expected: str | None
) -> None:
    calls: list[str | None] = []
    original = pdf_renderer.draw_status_stamp

    def spy(canvas, text):
        calls.append(text)
        original(canvas, text)

    monkeypatch.setattr(pdf_renderer, "draw_status_stamp", spy)

    xml = Path("tests/fixtures/gov/nota_gov_1_29154166000144.xml")
    pdf = tmp_path / "out.pdf"
    generate_danfse_pdf(xml, pdf, **kwargs)

    assert pdf.exists()
    assert calls == [expected]

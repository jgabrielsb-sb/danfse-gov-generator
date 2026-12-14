from __future__ import annotations

from typing import Optional

from gerador_danfse.layout.constants import PAGE_HEIGHT_PT, PAGE_WIDTH_PT

STATUS_STAMP_FONT = "Helvetica"
STATUS_STAMP_SIZE = 90.0
STATUS_STAMP_GRAY = 0.84
STATUS_STAMP_ANGLE = 45.0


def draw_watermark(canvas, text: Optional[str]) -> None:
    if not text:
        return
    canvas.saveState()
    canvas.setFillGray(0.85)
    canvas.setFont("Helvetica-Bold", 48)
    canvas.translate(200, 350)
    canvas.rotate(30)
    canvas.drawString(0, 0, text)
    canvas.restoreState()


def draw_status_stamp(canvas, text: Optional[str]) -> None:
    """Draw a large light-gray diagonal stamp (e.g. CANCELADA / SUBSTITUIDA) centered on the page.

    Must be drawn before the page content so it stays behind the information.
    """
    if not text:
        return
    canvas.saveState()
    canvas.setFillGray(STATUS_STAMP_GRAY)
    canvas.setFont(STATUS_STAMP_FONT, STATUS_STAMP_SIZE)
    canvas.translate(PAGE_WIDTH_PT / 2, PAGE_HEIGHT_PT / 2)
    canvas.rotate(STATUS_STAMP_ANGLE)
    # Shift down by ~half the cap height so the text is visually centered on the page center.
    canvas.drawCentredString(0, -STATUS_STAMP_SIZE * 0.36, text)
    canvas.restoreState()

"""PDF text extraction."""

from pathlib import Path

import pdfplumber
from pydantic import BaseModel, Field


class PageContent(BaseModel):
    """Text layer of a single PDF page."""

    page_number: int = Field(ge=1)
    text: str

    @property
    def needs_ocr(self) -> bool:
        """Whether the page has no text layer, as with scanned drawings."""
        return not self.text.strip()


def load_pdf(path: Path) -> list[PageContent]:
    """Read the text layer of every page. Scanned pages come back empty; no OCR is done."""
    with pdfplumber.open(path) as pdf:
        return [
            PageContent(page_number=number, text=page.extract_text() or "")
            for number, page in enumerate(pdf.pages, start=1)
        ]

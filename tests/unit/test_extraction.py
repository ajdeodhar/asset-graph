from pathlib import Path

import pytest
from pydantic import ValidationError
from pypdf import PdfWriter

from assetgraph.agents.extraction import extract_fields
from assetgraph.pipeline.state import DocumentType, ExtractedField
from assetgraph.utils.pdf_loader import PageContent, load_pdf


def test_page_without_text_layer_needs_ocr(tmp_path: Path) -> None:
    path = tmp_path / "scan.pdf"
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    writer.add_blank_page(width=200, height=200)
    writer.write(path)

    pages = load_pdf(path)

    assert [page.page_number for page in pages] == [1, 2]
    assert all(page.needs_ocr for page in pages)


def test_extracted_field_rejects_out_of_range_confidence() -> None:
    with pytest.raises(ValidationError):
        ExtractedField(name="mawp", value="150", unit="psig", source_page=1, confidence=1.5)


@pytest.mark.xfail(raises=NotImplementedError, strict=True, reason="extraction not implemented")
def test_extracts_value_with_source_page() -> None:
    page = PageContent(page_number=1, text="Rated flow: 450 gpm")
    result = extract_fields({"pages": [page], "document_type": DocumentType.DATA_SHEET})
    assert any(field.value == "450" and field.source_page == 1 for field in result["fields"])

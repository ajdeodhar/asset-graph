import pytest

from assetgraph.agents.taxonomy_classifier import classify_document
from assetgraph.pipeline.state import DocumentType
from assetgraph.utils.pdf_loader import PageContent


@pytest.mark.xfail(raises=NotImplementedError, strict=True, reason="classifier not implemented")
def test_classifies_asme_u1_form() -> None:
    page = PageContent(
        page_number=1, text="FORM U-1 MANUFACTURER'S DATA REPORT FOR PRESSURE VESSELS"
    )
    assert classify_document({"pages": [page]})["document_type"] is DocumentType.ASME_U1

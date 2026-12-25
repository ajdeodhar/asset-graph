import pytest

from assetgraph.agents.qa_auditor import audit_extraction
from assetgraph.pipeline.state import ExtractedField
from assetgraph.utils.pdf_loader import PageContent


@pytest.mark.xfail(raises=NotImplementedError, strict=True, reason="auditor not implemented")
def test_flags_value_missing_from_source_page() -> None:
    page = PageContent(page_number=1, text="Rated flow: 450 gpm")
    field = ExtractedField(name="rated_flow", value="900", source_page=1, confidence=0.9)
    assert audit_extraction({"pages": [page], "fields": [field]})["audit_findings"]

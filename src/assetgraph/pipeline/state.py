"""Typed state shared by every node in the pipeline graph."""

from enum import StrEnum
from operator import add
from typing import Annotated, TypedDict

from pydantic import BaseModel, Field

from assetgraph.utils.pdf_loader import PageContent


class DocumentType(StrEnum):
    """Supported engineering document classes."""

    P_AND_ID = "p_and_id"
    ASME_U1 = "asme_u1"
    PUMP_CURVE = "pump_curve"
    DATA_SHEET = "data_sheet"
    INSPECTION_REPORT = "inspection_report"
    UNKNOWN = "unknown"


class ExtractedField(BaseModel):
    """One value read from a document, with the page it came from."""

    name: str
    value: str
    unit: str | None = None
    source_page: int = Field(ge=1)
    confidence: float = Field(ge=0.0, le=1.0)


class PipelineState(TypedDict, total=False):
    """Graph state. Nodes return partial updates; audit findings accumulate."""

    document_path: str
    pages: list[PageContent]
    document_type: DocumentType
    fields: list[ExtractedField]
    asset_tag: str | None
    audit_findings: Annotated[list[str], add]

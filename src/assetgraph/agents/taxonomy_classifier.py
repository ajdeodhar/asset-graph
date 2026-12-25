"""Taxonomy classifier agent."""

from assetgraph.pipeline.state import PipelineState


def classify_document(state: PipelineState) -> PipelineState:
    """Set `document_type` from `pages`."""
    raise NotImplementedError

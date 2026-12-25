"""Field extraction agent."""

from assetgraph.pipeline.state import PipelineState


def extract_fields(state: PipelineState) -> PipelineState:
    """Set `fields` from `pages`, using the schema for `document_type`."""
    raise NotImplementedError

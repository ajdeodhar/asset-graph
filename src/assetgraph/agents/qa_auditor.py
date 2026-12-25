"""QA auditor agent."""

from assetgraph.pipeline.state import PipelineState


def audit_extraction(state: PipelineState) -> PipelineState:
    """Append to `audit_findings` any values the source pages do not support."""
    raise NotImplementedError

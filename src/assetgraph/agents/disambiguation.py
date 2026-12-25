"""Asset disambiguation agent."""

from assetgraph.pipeline.state import PipelineState


def resolve_asset(state: PipelineState) -> PipelineState:
    """Set `asset_tag` by matching `fields` to the registry, or None if ambiguous."""
    raise NotImplementedError

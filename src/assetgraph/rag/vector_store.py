"""Qdrant vector store access."""

from qdrant_client import QdrantClient

from assetgraph.config.settings import Settings


def create_client(settings: Settings) -> QdrantClient:
    """Create a client for the configured Qdrant instance."""
    return QdrantClient(url=settings.qdrant_url)

"""Hybrid retrieval: dense vectors fused with BM25 keyword matches."""

from pydantic import BaseModel


class RetrievedChunk(BaseModel):
    """A retrieved passage and its fused relevance score."""

    chunk_id: str
    text: str
    score: float


def retrieve(query: str, top_k: int = 5) -> list[RetrievedChunk]:
    """Return the `top_k` best chunks for `query`, highest score first."""
    raise NotImplementedError

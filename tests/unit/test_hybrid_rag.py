import pytest

from assetgraph.rag.hybrid_retriever import retrieve


@pytest.mark.xfail(raises=NotImplementedError, strict=True, reason="retriever not implemented")
def test_returns_at_most_top_k_in_score_order() -> None:
    scores = [chunk.score for chunk in retrieve("P-101A rated flow", top_k=3)]
    assert len(scores) <= 3
    assert scores == sorted(scores, reverse=True)

import pytest
from fastapi.testclient import TestClient
from langgraph.graph import END, START, StateGraph
from typer.testing import CliRunner

from assetgraph import __version__
from assetgraph.api.main import app as api_app
from assetgraph.cli.app import app as cli_app
from assetgraph.pipeline.state import DocumentType, PipelineState

pytestmark = pytest.mark.integration


def test_state_merges_updates_and_accumulates_findings() -> None:
    def first(state: PipelineState) -> PipelineState:
        return {"document_type": DocumentType.PUMP_CURVE, "audit_findings": ["first"]}

    def second(state: PipelineState) -> PipelineState:
        return {"audit_findings": ["second"]}

    graph = StateGraph(PipelineState)
    graph.add_node("first", first)
    graph.add_node("second", second)
    graph.add_edge(START, "first")
    graph.add_edge("first", "second")
    graph.add_edge("second", END)

    result = graph.compile().invoke({"document_path": "curve.pdf"})

    assert result["document_path"] == "curve.pdf"
    assert result["document_type"] is DocumentType.PUMP_CURVE
    assert result["audit_findings"] == ["first", "second"]


def test_api_health() -> None:
    response = TestClient(api_app).get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": __version__}


def test_cli_version() -> None:
    result = CliRunner().invoke(cli_app, ["version"])
    assert result.exit_code == 0
    assert __version__ in result.output

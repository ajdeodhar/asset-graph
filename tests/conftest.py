"""Shared fixtures."""

import json
from pathlib import Path
from typing import Any

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session")
def asset_registry() -> dict[str, Any]:
    """The synthetic Apex asset registry."""
    path = REPO_ROOT / "data" / "synthetic" / "registry" / "apex_asset_registry.json"
    registry: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return registry

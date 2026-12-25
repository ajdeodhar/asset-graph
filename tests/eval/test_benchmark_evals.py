from pathlib import Path
from typing import Any

import pytest

from assetgraph.eval.benchmark import run_benchmark

pytestmark = pytest.mark.eval


def test_registry_names_are_unambiguous(asset_registry: dict[str, Any]) -> None:
    names = [
        name for asset in asset_registry["assets"] for name in (asset["tag"], *asset["aliases"])
    ]
    assert names
    assert len(names) == len(set(names))


@pytest.mark.xfail(raises=NotImplementedError, strict=True, reason="benchmark not implemented")
def test_benchmark_returns_metrics(tmp_path: Path) -> None:
    assert run_benchmark(tmp_path)

"""Benchmark runner comparing pipeline output with ground truth."""

from pathlib import Path


def run_benchmark(ground_truth_dir: Path) -> dict[str, float]:
    """Score the pipeline on every ground-truth case and return metrics by name."""
    raise NotImplementedError

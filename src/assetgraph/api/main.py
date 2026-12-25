"""FastAPI application."""

from fastapi import FastAPI

from assetgraph import __version__

app = FastAPI(title="AssetGraph", version=__version__)


@app.get("/health")
def health() -> dict[str, str]:
    """Report that the process is up."""
    return {"status": "ok", "version": __version__}

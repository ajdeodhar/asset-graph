"""Typer command-line application."""

import typer
import uvicorn
from rich.console import Console

from assetgraph import __version__

app = typer.Typer(help="AssetGraph command-line interface.", no_args_is_help=True)
console = Console()


@app.command()
def version() -> None:
    """Print the installed version."""
    console.print(__version__)


@app.command()
def serve(host: str = "127.0.0.1", port: int = 8000) -> None:
    """Run the HTTP API."""
    uvicorn.run("assetgraph.api.main:app", host=host, port=port)

# AssetGraph

AssetGraph is a multi-agent, hybrid-RAG pipeline that turns legacy industrial
engineering PDFs (P&IDs, ASME U-1 forms, pump curves, data sheets) into structured
asset records in which every value can be traced to its source page.

> **Status: pre-alpha.** The foundation is in place, but the agents, hybrid retriever,
> graph wiring and benchmark are not implemented yet. See [What works today](#what-works-today).

## Architecture

| Package | Responsibility |
| --- | --- |
| `assetgraph.agents` | Graph nodes: classify, extract, disambiguate, audit |
| `assetgraph.pipeline` | Typed state shared by the nodes |
| `assetgraph.rag` | Hybrid retrieval: Qdrant vectors fused with BM25 keyword matches |
| `assetgraph.utils` | PDF text loading and token counting |
| `assetgraph.eval` | Benchmarks against synthetic ground truth |
| `assetgraph.api`, `assetgraph.cli` | FastAPI service and Typer command line |
| `assetgraph.config` | Settings from the environment or `.env` |

### LangGraph state machine (planned)

```mermaid
stateDiagram-v2
    [*] --> Load
    Load --> Classify: pages
    Classify --> Extract: document_type
    Extract --> Disambiguate: fields
    Disambiguate --> Audit: asset_tag or none
    Audit --> [*]: audit_findings
```

Each node returns a partial update to `PipelineState`. Labels show the state each node
sets. Unknown document types and ambiguous assets are reported as such, not guessed.

## Synthetic data

The repository holds only fictional assets from the "Apex Petrochemical Plant", and no
real plant records.

| Path | Contents |
| --- | --- |
| `data/synthetic/registry/` | Asset registry: tags, types and aliases |
| `data/synthetic/sample_pdfs/` | Sample documents (empty for now) |
| `data/synthetic/ground_truth/` | Expected output for benchmarks (empty for now) |

## Quickstart

Requires Python 3.11 or later. From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate      # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -e ".[dev]"        # add the benchmarking tools with ".[dev,eval]"

assetgraph version
assetgraph serve               # then open http://127.0.0.1:8000/health
```

Run the checks that CI runs:

```bash
ruff check .
ruff format --check .
mypy
pytest
```

## What works today

- **Working:** PDF text-layer loading, pipeline state types, settings, token counting,
  the Qdrant client factory, `GET /health`, `assetgraph version` and `assetgraph serve`.
- **Stubs:** the four agents, the hybrid retriever and the benchmark runner raise
  `NotImplementedError`.
- **Not supported:** OCR. Scanned pages load as empty text and are flagged `needs_ocr`.

## Documentation

- [Intent](docs/specs/intent.md): the problem, goals and principles
- [Specification](docs/specs/spec.md): the pipeline, taxonomy, tag format and requirements

## License

[MIT](LICENSE)

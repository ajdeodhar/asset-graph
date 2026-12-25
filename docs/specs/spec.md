# AssetGraph: Specification

AI-SDLC stage 2 (specification). Status: draft. See [intent.md](intent.md) for the
reasons behind it.

## Pipeline

State is defined in `src/assetgraph/pipeline/state.py`. Each node returns a partial
update to it.

| Order | Node | Module | Sets | Status |
| --- | --- | --- | --- | --- |
| 1 | Load | `utils/pdf_loader.py` | `pages` | Text layer only; not wired as a node |
| 2 | Classify | `agents/taxonomy_classifier.py` | `document_type` | Stub |
| 3 | Extract | `agents/extraction.py` | `fields` | Stub |
| 4 | Disambiguate | `agents/disambiguation.py` | `asset_tag` | Stub |
| 5 | Audit | `agents/qa_auditor.py` | `audit_findings` | Stub |

## Document taxonomy

These are the six values of `DocumentType` in `src/assetgraph/pipeline/state.py`.

| Type | Covers |
| --- | --- |
| `p_and_id` | Piping and instrumentation diagrams |
| `asme_u1` | ASME Form U-1 manufacturer's data reports for pressure vessels |
| `pump_curve` | Pump performance curves |
| `data_sheet` | Equipment data sheets |
| `inspection_report` | Equipment inspection reports |
| `unknown` | Anything else, or a document that cannot be classified confidently |

## Asset tag format

Canonical equipment tags match this regular expression, applied to the whole string:

```regex
^[A-Z]{1,4}-[0-9]{3,4}[A-Z]?$
```

That is a 1-4 letter equipment prefix, a hyphen, a 3-4 digit number and an optional
letter for parallel units.

- **Matches:** `P-101A`, `V-201`, `E-301`
- **Does not match:** `P101A`, `PUMP 101-A`, `HP SEPARATOR`. These are resolved through
  the registry's aliases.

A match shows only that a tag is well formed, not that the asset exists.

## Requirements

1. **Classification:** assign exactly one type from the
   [document taxonomy](#document-taxonomy).
2. **Extraction:** each field has a name, value, optional unit, source page and
   confidence from 0 to 1.
3. **Disambiguation:** match to a tag or alias in
   `data/synthetic/registry/apex_asset_registry.json`; return no tag if ambiguous.
4. **Audit:** record a finding for each value its source page does not support.
5. **Retrieval:** fuse dense (Qdrant) and keyword (BM25) results. Keyword matching
   matters because tags such as `P-101A` and `P-101B` are close in embedding space.
6. **Evaluation:** score output against `data/synthetic/ground_truth/`.

## Interfaces

- **API:** `GET /health`
- **CLI:** `assetgraph version`, `assetgraph serve`
- **Configuration:** `ASSETGRAPH_*` variables and `OPENAI_API_KEY`; see
  `src/assetgraph/config/settings.py`.

## Open questions

- Which OCR or vision approach handles scanned pages? The current dependencies only
  read existing text layers.
- What accuracy thresholds should gate a release?
- What fields does each document type require?

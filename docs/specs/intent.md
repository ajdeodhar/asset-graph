# AssetGraph: Intent

AI-SDLC stage 1 (intent). Next: [spec.md](spec.md).

## Problem

Industrial plants hold decades of engineering records as PDFs: P&IDs, ASME U-1
forms, pump curves and data sheets. Formats vary, many files are scans, and the
same asset appears under different tags. Finding one trustworthy value for one
asset is slow manual work.

## Goal

Turn those PDFs into structured asset records in which every value can be traced
to its source page.

## Principles

- **Traceable:** every extracted value carries its source page and a confidence.
- **Abstain over guess:** unknown document types and ambiguous assets are reported
  as such, never forced into a match.
- **Measured:** quality claims come from benchmarks against ground truth.
- **Synthetic data only:** the repository holds fictional assets, such as those of
  the "Apex Petrochemical Plant", and no real plant records.

## Out of scope

- Certifying engineering data or replacing review by a qualified engineer.
- Writing to live plant or maintenance systems.

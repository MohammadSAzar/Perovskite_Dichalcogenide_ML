# Task28C — Milestone2 implementation

Completed bounded, review-assisted table and figure evidence extraction. No validator upgrade, integrated Task30 evaluation, corpus regeneration or scientific adjudication was performed.

Baseline: `D:/PhD/Implement/psk-tmd-ml`, branch `main`, HEAD `225ea2a4f28b696af8c81f2847bd6d5e8419d01d`. The six previously untracked paths remain pre-existing work: data/review, refactor_audit, scientific_table_audit, scientific_extraction_reliability, evidence.py and test_evidence.py. Milestone1's91items/79numeric/81destinations and31protected hashes were verified;128baseline tests passed.

## New files

- `src/psk_tmd/corpus/extraction/pdf_evidence.py`
- `tests/corpus/extraction/test_pdf_evidence.py`
- `tests/corpus/extraction/milestone2_reference.py`
- `tests/corpus/extraction/fixtures/milestone2_layouts.json`
- `tests/corpus/extraction/fixtures/milestone2_figures.json`
- The six reports/results in this directory.

Existing evidence.py, its schema/tests, the v0_1 benchmark and reports, production validator/tests, PDFs, snapshots and workbook are unchanged. Dependencies remain PyMuPDF1.28.2/Pydantic2.13.4 and standard library; no installation.

## Interfaces

`discover_tables(SourceLocation, strategy='lines')` inventories PyMuPDF candidates, page/cell geometry, raw cells and preceding caption text. Candidates always require review; detection does not establish semantics. Absence is explicit.

`extract_table(source, layout)` uses supplied, confirmed regions. Caption text must support the table identifier. Each cell retains its raw words/bounding box, actual header region and row label. Logical headers are checked against the source; a ligature-damaged header requires explicit alias evidence. Shared cells require explicit shared evidence. Ambiguous boundaries/overlap, unsupported grammar and absent labels/headers cause review, not shifted numbers. Supported grammars: one number, qualitative text, stacked percentage/K/R², percentage plus optional time. Shared units must occur in the source header. Footnotes can be captured through confirmed footnote regions; no claim of universal automatic footnote detection.

`parse_number` recognizes complete decimal/scientific-notation strings, Unicode minus/superscripts and exponential notation; ambiguous lists/commas/inequalities returnNone, never0. It does not convert units. Stacked-cell grammar is intentionally narrower and rejects unsupported forms visibly.

`figure_annotation` handles embedded R²/k labels, with an explicit human-confirmed raster transcription fallback. The rendered crop hash, confirmation and method are retained. No OCR, automatic curve recognition or adjacent-series association.

`text_figure_assertion` preserves a caller-identified unique number with an explicit figure/table reference in the original text region. It retains modality=text, not plotted_point. A sentence-ending decimal is accepted; a numeric prefix of another number is rejected.

`digitize_point` verifies the full-page rendered-image hash against the original PDF, requires explicit series identity/data-point status and finite positive coordinate uncertainty, then applies deterministic linear calibration. Axis limits, missing units, degenerate calibration, unknown/logarithmic axes, fitted lines and mismatched images are rejected with review results. No removal percentage or rate is inferred.

All observations use the unchanged `EvidenceObservation` model. Geometry and diagnostics wrap observations in `ExtractionResult`; this is an execution result, not a competing scientific schema. `as_dict()` is serializable. Empty candidate link lists mean unknown identities; supplied links use the existing CandidateLink status/evidence fields. No ID is inferred from row order or colour.

## Safe use

```python
from psk_tmd.corpus.extraction.evidence import SourceLocation
from psk_tmd.corpus.extraction.pdf_evidence import extract_table

# Construct SourceLocation from a verified registered document.
# Supply reviewed caption/header/row/cell regions for that PDF version.
result = extract_table(source, confirmed_layout)
candidate_evidence = result.as_dict()
# Inspect reviews; do not automatically insert candidates into measurements.
```

Source hashes are verified before PDF access. No source is rewritten. The fixture layouts are PDF-specific review metadata; the production module contains no DOI, benchmark values or paper-specific coordinates. Calibration fixtures are human selections, not ground-truth instrument data.

# Task28B baseline and architecture

Status: Milestone1 implementation checkpoint. Milestones2–4 have not been implemented or benchmarked. This directory is a software/reference benchmark, not an extraction batch or scientific master.

Baseline: repository `D:/PhD/Implement/psk-tmd-ml`, branch `main`, HEAD `225ea2a4f28b696af8c81f2847bd6d5e8419d01d`. Initial status had only untracked `data/review/`, `docs/codex/refactor_audit/`, `docs/codex/scientific_table_audit/`. Project guidance was read; CURRENT_STATE is historical and does not describe the current accepted corpus. No scientific-policy change is needed for this additive contract.

## Observed implementation

- `src/psk_tmd/corpus/documents/pdf_text.py::extract_pdf_text` uses PyMuPDF `get_text('blocks')`, whitespace normalization, and page/block indices. It discards block geometry. It produces `DocumentTextResult`, not physical table cells or calibrated plots.
- `documents/sections.py` and `extraction/context.py`, `passages.py` support section/context windows. `pair_extraction.py` and `mechanism.py` produce textual candidates. These are useful existing components, not a sample/test/measurement table-recognition pipeline.
- No physical-table parser or quantitative graph digitizer was found in the focused corpus/scripts search. Do not report automated table coverage as if such a pipeline already existed.
- Accepted scientific snapshots have relational samples/tests/measurements/provenance. Task-specific temporary builders and human/assistant source interpretation populated them. Earlier builder caches and audit helpers exist outside the repository; their availability is not a reproducible production interface.
- The scientific validator checks already-constructed records. It cannot detect unconsulted source cells without a source inventory. JSON validity is not extraction fidelity.

## Dependencies and baseline tests

Installed and pinned: PyMuPDF1.28.2, Pydantic2.13.4, pytest9.1.1. No dependencies installed. The new contract uses existing Pydantic conventions and the standard library.

Command: `.\venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/corpus/extraction/test_scientific_snapshot_validation.py tests/corpus/documents/test_pdf_text.py`

Exit0: `112 passed in 1.31s`.

`baseline_validator_probes.json` preserves the 13 Task28A probes, tied to the unchanged validator/test hashes in `source_manifest.json`. It is recorded historical baseline evidence, not a new scientific assessment. Its known failures include legitimate dimensionless/ppm/superscript units being withheld and incompatible COD-percent, TOC-percent, R²-rate fixtures passing. A nonempty derivation string is insufficient validation.

## Source verification

`source_manifest.json` records 31 protected file hashes: the existing 30-file audit manifest plus the authoritative QC workbook. This includes all nine extraction snapshots, source identity/manifests, validator/tests and the three relevant PDFs. All matched on entry. Workbook ZIP CRC succeeded; REVIEW MATRIX and case23 cells were read directly from the XLSX without modification.

Original page renders examined: Paper0024 PDF10–11 (Tables2–4, Figure8c); Paper0016 PDF7–8 (Figures5–6 and pH/dose text); Paper0012 PDF4 and11 (Figures2a and11). Their original PDFs match registered hashes. Cached renders were reused; no OCR, network or broad PDF extraction.

## Additional source discrepancy

Paper0016 p8 lists rates `0.0014,0.0092,0.016,0.011,0.0073` for pH `3,5,7,9,11`, respectively. Figure5b p7 qualitatively puts pH9 ahead of pH7. Snapshot XB01-MEASUREMENT-0015/0016 and workbook case23 use the opposite numeric association, consistent with that qualitative plot ordering. REVIEW MATRIX P24/Q24 explicitly preserves0.016 at nominalpH9 and0.012 from the dosage series.

This is a source/accepted-interpretation discrepancy requiring researcher review, NOT permission to reverse labels or declare the workbook wrong. No exact rate can be adjudicated from the unlabeled curves here. Both source statements and the existing decision remain intact. The disputed association is excluded from numeric ground truth and retained in a review case.

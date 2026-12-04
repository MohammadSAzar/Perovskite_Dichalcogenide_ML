# Intermediate scientific evidence 0.1

Implemented in `src/psk_tmd/corpus/extraction/evidence.py`; machine-readable JSON Schema: `evidence.schema.json`. Pydantic validation is additive and has no import or adapter into accepted snapshot models. Extra fields, including ML labels, are rejected. No historical schema migration is required.

`EvidenceObservation` retains source Paper/Document/version/path/SHA256 and one-based **PDF file page**, section/table/figure/panel, caption reference, footnote references and source description. `original_displayed_value` and `original_unit` remain source strings. `numeric_value` is a separately supplied finite numeric interpretation; parsing is not yet implemented. Null and zero differ. Missing numeric values/units need explicit missingness entries.

Row labels and `column_header_path` preserve grouping, e.g. `[MB, K]` versus `[MB, R²]`. A unit printed beside R² remains an anomalous source assertion; this contract does not silently correct it. Candidate sample/test/condition links each retain status and evidence references. They are NOT published foreign keys or approved mappings.

Kinds are `reported_numeric`, `figure_label_numeric`, `graph_digitized_estimate`, `derived_calculation`, `unresolved_source_assertion`. Modalities independently distinguish table, text, printed figure label, plotted point and calculation. Figure and table identifiers are required for their modalities. Printed values must not masquerade as digitized points; estimates must not claim originally printed numbers.

`GraphReading` can retain rendered-image identity, x/y metrics, units, scale, calibration points, limits, point coordinates, series identity evidence and error-bar status. Incomplete or nonlinear calibration requires review. This is a representation, NOT an implemented digitizer. Pixel coordinates need their image/render identity. Precision and uncertainty are mandatory for estimates.

Review states are UNREVIEWED, REVIEW_REQUIRED, SOURCE_CHECKED. SOURCE_CHECKED means source transcription checked, not scientific acceptance, correct interpretation, valid quantitative reuse or ML approval. Conflicts and unresolved assertions remain REVIEW_REQUIRED. Derivations always remain REVIEW_REQUIRED until a separate formula validator exists.

`validate_evidence_collection` checks unique observation IDs, parent existence, cycles and cross-paper parent mismatch. It does not validate arithmetic, same-assay denominators, candidate FK closure or scientific equivalence. Those limits must not be hidden behind a successful model parse.

## Benchmark format

`benchmark_cases.json` is a reference oracle, NOT extractor output. It has91 displayed source items and5 review cases. Source identities/hashes/versions reside in `source_manifest.json`. Each displayed item retains source page, row/column, original text/unit, expected numeric interpretation where available, metric description, modality, accepted JSON pointer, QC reference and source limitations. The unit-description field preserves audit commentary separately from the original unit transcription; null means no explicit printed unit, not automatic dimensionless semantics.

The benchmark contains45 Table2 numeric cells,12 Table3 present-work items,24 Table4 cells and10 other source items. Eight comparative literature rows in Table3 are excluded from current-study numerical ground truth. Figure11 estimates remain researcher estimates in a review case, not exact instrument values. No record permits automatic measurement creation.

Tests use independent source transcriptions for representative LM-3/TOC values, verify all existing JSON pointers and protected hashes when local sources exist, and test invalid contract inputs. Local-source verification is explicitly skipped when private sources are unavailable; that skip must be reported, not described as source verification.

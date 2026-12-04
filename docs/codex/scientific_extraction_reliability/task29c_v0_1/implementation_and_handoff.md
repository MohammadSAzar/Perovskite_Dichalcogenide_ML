# Task29C completed

Changed scripts/validate_scientific_extraction.py. Added src/psk_tmd/corpus/extraction/derived_validation.py and tests/corpus/extraction/test_derived_validation.py. No accepted scientific files changed.

Four formula IDs, version1: concentration_removal, cod_reduction, toc_reduction, relative_cycling_loss. Ordered parent_ids are ratio or initial/final. The optional existing derivation field accepts formula_id, version, parent_ids, assumptions, decimal_places(0..6), review_status. Output/operands require paper_id, sample_id, test_id, assay_id, normalization_basis, source provenance, values and original units. No arbitrary evaluation or unit conversion.

validate_derivation(output, observations) is read-only. It returns NOT_ASSESSABLE, WITHHOLD_PENDING_REVIEW or CONDITIONALLY_VALID; researcher_approved and ml_eligible always false. Valid structured calculations remain conditional in the existing validator. Free-text author fits are now explicitly unassessable, not recomputed or replaced. Evidence dictionary aliases observation_id/numeric_value/metric_type are supported only with explicit matching context; candidate links never supply assumed context.

Command: .\venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/corpus/extraction/test_derived_validation.py tests/corpus/extraction/test_metric_semantics.py tests/corpus/extraction/test_scientific_units.py tests/corpus/extraction/test_scientific_snapshot_validation.py

Exit0:180 passed in0.71s. Sixteen new focused tests plus164 existing checks. No fix cycle needed. No full repository suite run.

The two recorded examples use source-backed numbers with synthetic explicit matching context, not approval of the actual source records. COD0.26 produces74%; TOC2593/2053 gives20.83% at two decimals.2059 conflicting source input remains withheld in negative regression. All protected hashes match excluding the authorized validator edit. No scientific labels or QC decisions changed.

No commit/push. Task30 not started. Comprehensive regression and historical advisory impact remain deferred to Task30. Existing free-text derived rows may now be withheld more conservatively; raw/cached assessments remain unchanged.

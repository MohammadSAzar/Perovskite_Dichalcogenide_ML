# Task30 stopped at regression gate

Command: .\venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/corpus/extraction/test_evidence.py tests/corpus/extraction/test_pdf_evidence.py tests/corpus/extraction/test_scientific_units.py tests/corpus/extraction/test_metric_semantics.py tests/corpus/extraction/test_derived_validation.py tests/corpus/extraction/test_scientific_snapshot_validation.py

Exit1:237passed,2failed,0skipped in2.28s.

Failures: test_benchmark_json_references_and_protected_sources_when_available and test_real_pdf_reference_with_independent_oracle. Both use historical protected-file hash assertions that include the intentionally changed scripts/validate_scientific_extraction.py. One bounded diagnostic confirmed this is the ONLY mismatch among45 recorded files. This is a stale test-protection boundary, not scientific-source corruption. Extraction oracle was not reached in the second test.

No fixes made. Broader suite not run under the explicit stop-on-unresolved-failure rule. No repeated test run. Task30 acceptance remains incomplete.

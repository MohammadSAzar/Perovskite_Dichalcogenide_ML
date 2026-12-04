# Historical QC dependency maintenance

The reference evaluator reads source PDFs, benchmark_cases.json, milestone2_layouts.json and milestone2_figures.json. It never opens the QC workbook for computation. The workbook remains historical evidence behind benchmark development; its absence prevents full historical provenance reinspection, but not execution against the frozen independent benchmark expectations.

Only the exact historical First34 path AND recorded SHA may be unavailable. Absence emits RuntimeWarning and structured HISTORICAL_ARTIFACT_UNAVAILABLE; historical_integrity_complete is false. If present, its historical hash is mandatory. All other missing protected inputs and hash mismatches fail. Historical manifests and reports are untouched.

The Final workbook is separately hashed when available and checked after execution, with CURRENT_RUN_BASELINE_ONLY status. It is not a replacement historical oracle. Missing current workbook is explicitly recorded. sources_unchanged describes available monitored inputs; consumers must consult integrity.historical_integrity_complete for historical completeness. Fixture files now also receive within-run protection. No scientific decisions changed.

Tests added in test_reference_integrity.py cover exact missing-artifact policy, required absence, historical substitution/mismatch, wrong historical hash identity, and current/required within-run mutation. No pytest or Git commands executed by Codex. External execution remains required; no passing result claimed.

First run: .\venv\Scripts\python.exe -m pytest -q --tb=short tests/corpus/extraction/test_reference_integrity.py tests/corpus/extraction/test_pdf_evidence.py::test_real_pdf_reference_with_independent_oracle
Then run the extraction test directory and, if successful, the full offline suite once. Review/stage only milestone2_reference.py, test_reference_integrity.py and this note. Preserve all pre-existing changes.

# Task29A completed

Changed scripts/validate_scientific_extraction.py; added tests/corpus/extraction/test_scientific_units.py.

recognize_scientific_unit returns original_unit, category and dimension without converting numbers. Existing recognize_hydrogen_unit API and dimensional checks remain unchanged. Added inverse-time typography, reported ppm (basis unspecified), mass/volume concentration, dimensionless ratios, percent and distinct weight-percent categories.

Newly recognized non-hydrogen vocabulary emits METRIC_COMPATIBILITY_NOT_ASSESSED and cannot by recognition alone become PROVISIONALLY_USABLE. Independent conflict and missing-evidence blockers remain active. Known legacy vocabulary retains prior behavior; complete metric compatibility is deferred to Task29B. No formula validation or scientific approvals added.

Command: .\venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/corpus/extraction/test_scientific_units.py tests/corpus/extraction/test_scientific_snapshot_validation.py

Exit0:143 passed in0.77s. New tests:21 recognized spellings,11 rejected strings,1 ppm-basis distinction and3 scientific safeguard cases;107 existing tests pass.

Protected-file verification against Milestone2 results: no mismatches excluding the explicitly authorized validator edit. Scientific snapshots, PDFs, QC workbook, original tests and earlier benchmarks remain unchanged. No numeric conversion, source edits or new ML labels.

Next: Task29B explicit metric compatibility, separately authorized. Task29C derivations not started. No commit or push. Branch main; HEAD225ea2a4f28b696af8c81f2847bd6d5e8419d01d. Prior untracked work retained; new unit test/report untracked, validator modified.

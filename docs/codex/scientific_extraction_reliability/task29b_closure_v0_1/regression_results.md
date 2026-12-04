# Regression results

Initial accepted comparison: six false METRIC_UNIT_INCOMPATIBLE errors for current-density typography; corrected narrowly. Final snapshot validation uses validate(..., check_hashes=True, allow_validator_code_drift=True).

[('data/interim/corpus/scientific_extraction_pilot_v0_1/extraction_snapshot.json', 0, 206), ('data/interim/corpus/scientific_extraction_validation_v0_1/validation_snapshot.json', 0, 348), ('data/interim/corpus/scientific_extraction_batch01_v0_1/extraction_snapshot.json', 0, 281), ('data/interim/corpus/scientific_extraction_batch02_v0_1/extraction_snapshot.json', 0, 192), ('data/interim/corpus/scientific_extraction_batch03_v0_1/extraction_snapshot.json', 0, 148), ('data/interim/corpus/scientific_extraction_batch04_v0_1/extraction_snapshot.json', 0, 118), ('data/interim/corpus/scientific_extraction_batch05_v0_1/extraction_snapshot.json', 0, 269), ('data/interim/corpus/scientific_extraction_batch06_v0_1/extraction_snapshot.json', 0, 244), ('data/interim/corpus/scientific_extraction_batch07_v0_1/extraction_snapshot.json', 0, 327)]

Focused command: `.\venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/corpus/extraction/test_metric_semantics.py tests/corpus/extraction/test_scientific_units.py tests/corpus/extraction/test_scientific_snapshot_validation.py`

Exit0:164passed in1.02s. Broader read-only corpus validation: all477 rows across nine snapshots; zero final errors. Warning counts retained above. Protected files unchanged excluding authorized validator edit.

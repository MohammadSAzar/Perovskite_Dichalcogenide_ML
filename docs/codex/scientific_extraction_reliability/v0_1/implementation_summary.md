# Implementation checkpoint

Milestone1: additive evidence models, JSON Schema, reference benchmark and focused regression tests implemented. No production extractor/validator behavior changed. The source benchmark exposed a pH-series ordering discrepancy; it is quarantined as review-required rather than asserted as trusted mapping ground truth.

New code: `src/psk_tmd/corpus/extraction/evidence.py`.
New tests: `tests/corpus/extraction/test_evidence.py`.
Documentation/reference files: this versioned directory.

Milestones2,3,4 remain pending. This is a bounded milestone handoff, not completion of Tasks28B–30. No table parser, graph digitizer, general metric classifier or formula registry has been implemented yet. Existing validator/tests remain byte-identical.

The first temporary-helper creation failed before execution because automatic approval review returned HTTP404. After explicit researcher permission to retry, the same write succeeded. The helper resides outside the repository; published benchmark files are self-contained. One construction filter correction removed three non-source derived-feasibility audit rows from the new benchmark before testing. No scientific snapshot was edited.

# Task 30 final completion status

COMPLETED_WITH_RESTRICTIONS

Saved evidence verified; no tests, PDF extraction or corpus validator reruns performed in this closure. All four existing deliverables are readable. CSV has 477 unique IDs, no duplicates, and retains historical, Task29B and final Task29C outcomes. Historical/Task29B columns match the original Closure CSV exactly. Original disposition counts: 391 unchanged, 78 expected changes requiring review, eight potential overrestrictions.

Exactly 44 additional changes are consistently flagged. All have DERIVATION_NOT_ASSESSABLE and traceable reasons; 38 have that restriction plus QUANTITATIVE_REUSE, six additionally have METRIC_COMPATIBILITY_NOT_ASSESSED. This establishes the derivation-validation trigger. The saved free-text association does not establish that all 44 are false positives or all are author-fitted quantities. They remain quarantined for record-specific follow-up; no scientific value is declared invalid.

## Eight-case disposition
- XP16-MEASUREMENTS-0018 | apparent_first_order_rate_constant | min1 (printed) | WITHHOLD_PENDING_REVIEW: Ambiguous printed unit min1 (printed), plus independent source conflict and condition/review-scope restrictions. Metric suffix is supported; historical unknown-vocabulary diagnosis is too broad. Withholding remains defensible pending source review.
- XP17-MEASUREMENTS-0033 | Cr(VI)_removal_reduction | % | WITHHOLD_PENDING_REVIEW: Unsupported quantity vocabulary with independent condition/review-scope uncertainty. A possible vocabulary limitation requires targeted review; accepting an alias alone would not justify reuse.
- XP17-MEASUREMENTS-0035 | removal_efficiency_after_four_cycles | % | WITHHOLD_PENDING_REVIEW: Unsupported quantity vocabulary with independent condition/review-scope uncertainty. A possible vocabulary limitation requires targeted review; accepting an alias alone would not justify reuse.
- XP17-MEASUREMENTS-0036 | scavenger_condition_removal | % | NOT_A_PRIMARY_TARGET: Unsupported scavenger-removal vocabulary advisory; non-primary mechanism-control role independently supports NOT_A_PRIMARY_TARGET. Additional condition/review-scope uncertainty persists. No demonstrated primary-target false positive.
- XP17-MEASUREMENTS-0038 | scavenger_condition_removal | % | NOT_A_PRIMARY_TARGET: Unsupported scavenger-removal vocabulary advisory; non-primary mechanism-control role independently supports NOT_A_PRIMARY_TARGET. Additional condition/review-scope uncertainty persists. No demonstrated primary-target false positive.
- XP17-MEASUREMENTS-0040 | scavenger_condition_removal | % | NOT_A_PRIMARY_TARGET: Unsupported scavenger-removal vocabulary advisory; non-primary mechanism-control role independently supports NOT_A_PRIMARY_TARGET. Additional condition/review-scope uncertainty persists. No demonstrated primary-target false positive.
- XP17-MEASUREMENTS-0042 | scavenger_condition_removal | % | NOT_A_PRIMARY_TARGET: Unsupported scavenger-removal vocabulary advisory; non-primary mechanism-control role independently supports NOT_A_PRIMARY_TARGET. Additional condition/review-scope uncertainty persists. No demonstrated primary-target false positive.
- XP17-MEASUREMENTS-0044 | scavenger_condition_removal | % | NOT_A_PRIMARY_TARGET: Unsupported scavenger-removal vocabulary advisory; non-primary mechanism-control role independently supports NOT_A_PRIMARY_TARGET. Additional condition/review-scope uncertainty persists. No demonstrated primary-target false positive.

## Integrity and tests
Saved execution evidence: targeted 2/2, combined 239 passed, broader offline corpus 382 passed; all exit 0, no failures/skips. Nine snapshot validations reported zero structural errors. Prior saved hash verification reported no unexpected scientific-source mismatch; this final pass reuses that result rather than claiming a fresh hash audit. Test inspection confirms only the exact evolving validator path is exempt from historical equality. The reference runner checks its current hash within-run; all other manifest entries retain strict checks. Historical manifests were not rewritten. No source, workbook, snapshot, label, production-code or test changes in this final pass.

## Readiness
Tables and figures: READY_FOR_REVIEW_ASSISTED_USE. Units/metrics and structured derivations: READY_WITH_RESTRICTIONS. Researcher-led QC from Case 35: READY_WITH_RESTRICTIONS; unrelated cases can proceed while these restrictions remain visible. Automated Label Dataset publication: NOT_READY. Mathematical validity, extraction evidence, validator advice, researcher adjudication and publication authorization remain separate.

Smallest next action: targeted review and regression-backed differentiation of author-reported fits from newly computed derivations, initially reproducing the 44 restrictions. Do not weaken required parents for new calculations. This correction was not started. Record-specific false-positive adjudication remains incomplete and is a documented restriction, not a completed scientific decision.

## Git
Branch main; HEAD 225ea2a4f28b696af8c81f2847bd6d5e8419d01d. Existing modified validator and untracked implementation/report files predate this final closure. Only this completion note was added. No commit or push.
```
M scripts/validate_scientific_extraction.py
?? data/review/
?? docs/codex/refactor_audit/
?? docs/codex/scientific_extraction_reliability/
?? docs/codex/scientific_table_audit/
?? src/psk_tmd/corpus/extraction/derived_validation.py
?? src/psk_tmd/corpus/extraction/evidence.py
?? src/psk_tmd/corpus/extraction/pdf_evidence.py
?? tests/corpus/extraction/fixtures/
?? tests/corpus/extraction/milestone2_reference.py
?? tests/corpus/extraction/test_derived_validation.py
?? tests/corpus/extraction/test_evidence.py
?? tests/corpus/extraction/test_metric_semantics.py
?? tests/corpus/extraction/test_pdf_evidence.py
?? tests/corpus/extraction/test_scientific_units.py
```

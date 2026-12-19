# Phase 2 acceptance and Phase 1 final closure

Recorded 2026-12-19 from explicit researcher decisions and researcher-executed receipts (C). No fresh Git, storage, scientific or test verification. See [decisions](../DECISION_REGISTER.md) and [history](../PROJECT_HISTORY.md).

## Phase 1 final closure — DR-027 / HIST-018

The [reconciliation receipt](PHASE1_RECONCILIATION_ACCEPTANCE_RECEIPT.md) remains the time-scoped record through T22. The researcher subsequently accepted T23 and T24, including T24 and D08 ACCEPTED_WITH_LIMITATIONS and G12 PASSED_WITH_LIMITATIONS. Stage 8 closed. Phase 1 CLOSED_WITH_LIMITATIONS, 24/24 tasks complete, 8/8 deliverables accepted, 12/12 gates passed including qualified outcomes, zero failed gates. DR-P01 RESOLVED_WITH_LIMITATIONS.

Last verified main commit `381f697489675a5b5645561bc551301c02483f2a` includes the consolidated reporting JSONs. Mirror `381f697_r1` installed and synchronized by the researcher. Of 16 Project files, seven were synchronized (one addition, six replacements). All seven updated files passed content readback and all eight domains passed. READBACK_PASSED_WITH_LIMITATIONS. No full independent Project byte/hash verification. DR-026 LATEST_ONLY remains local to PPKS. Preserve the bootstrap, legacy handoff and seven existing lossless exceptions.

All Phase 1 qualifications continue, including bibliography, attribution, partial recovery, historical source and SI gaps. Document equivalence remains NOT_VERIFIED and current clearance NOT_ASSESSED for all 51 works. Unassigned SI links cannot establish absence. Scoped backup coverage was 22/23, with incomplete Final QC recovery.

## Phase 2 authority and implementation — DR-028 / DR-029 / HIST-019

After Phase 1 closure the researcher authorized Phase 2, prioritizing timely implementation and scientific integrity without repeated audits. P2-T01, P2-T02, P2-T03 and P2-T04 each ACCEPTED_WITH_LIMITATIONS. The researcher approved final T04 acceptance and Phase 2 CLOSED_WITH_LIMITATIONS on 2026-12-19 (4/4). DR-P02 and DR-P03 RESOLVED_WITH_LIMITATIONS for the accepted current-corpus decisions and implemented restrictions only.

Module names below are relative to `src/psk_tmd/corpus/extraction/`. The researcher reported seven new modules, the four new tests identified in the focused command and modified `scripts/validate_scientific_extraction.py` against the previous checkpoint. These twelve implementation paths and this documentation delta await reviewed Git persistence, push and subsequent mirror refresh. The approved local installation of openpyxl 3.1.5 and et-xmlfile 2.0.0 did not change dependency manifests.

### P2-T01 — authoritative read-only overlay

`qc_overlay.py`, `qc_rules_v1.py` and `qc_effects_v1.py` preserve historical values, provenance, reviewed supplemental evidence and field-level effects. Final workbook P/Q govern within scope. O remains historical. Across 21 papers, 129 active decisions comprise 75 APPLIED, 14 RESTRICTED, 7 PARTIAL, 8 CONFIRMED and 25 ISOLATED. Case47 remains removed. Preserve 106 EXACT_LINK, 4 AMBIGUOUS_LINK and 19 UNRESOLVED_LINK classifications. Exact links convey no release. There were 280 affected records, 301 edits and 63 scoped effects. Batch07 remains outside the original matrix.

### P2-T02 — final scientific dispositions

`batch07_qc.py`, `quantitative_qc.py` and `qc_overlay.py` implement origin-aware assessment and binding. The researcher explicitly approved the complete P2-T02-F-v1 package under “Apply Approved Decisions and Finalize”, section 1. Approved SHA-256:

`75ebf5d5072efd3954fe8d4e8ccb2ecc38bc5f1cbc982f6414f2dd93ef39ea57`

Normal `build_overlay()` construction verifies and applies the package. Preserve `FINAL_APPROVAL`, `FINAL_RECEIPT`, `decision_package()`, `apply_final()` and `final_dispositions()` as detailed scope and provenance references. No quantitative release receipt was granted.

- Batch07, 18 FINAL within listed record scopes. 7 RETAIN_RESTRICTION, 5 ISOLATE_UNRESOLVED_EVIDENCE, 5 ACCEPT_WITH_QUALIFICATION and 1 CONFIRM_EXISTING_EVIDENCE. All 11 P1 quantitative blockers retained.
- Task30, 44 FINAL RETAIN_RESTRICTION, all withheld. The 38 author kinetic fits comprise 23 AUTHOR_FIT/COMPATIBLE and 15 AUTHOR_FIT/ORDER_UNRESOLVED. Six author AQE calculations are AUTHOR_CALCULATION/COMPATIBLE. Neither origin implies a reproducible machine derivation.
- Earlier measurements, all FINAL and withheld. `XP16-MEASUREMENTS-0018` ISOLATE_UNRESOLVED_EVIDENCE, `XP17-MEASUREMENTS-0033` RETAIN_RESTRICTION, `XP17-MEASUREMENTS-0035` ACCEPT_WITH_QUALIFICATION.

Zero pending scientific decisions within these three populations. Keep their scopes separate. Final adjudication and technical compatibility do not permit quantitative reuse.

### P2-T03 and P2-T04 — scientific rules and operational guards

`scientific_rules.py` exposes `evaluate(operation, primary, *inputs, target_unit=None, overlay=None)` and `evaluate_evidence(operation, observations, contexts, **options)`. The six domains cover identity, attribution and granularity, material composition and loading, experimental context, measurement semantics and quantitative integrity, evidence, missingness and conflicts, and mechanism interpretation with ML separation. Reuse existing evidence, quantitative assessment, derivation and overlay contracts.

`scientific_validation.py` provides the shared `consume(...)` boundary for these rules, `overlay.validate_operation(...)` and the extraction validator. Respect measurement `operation_guard` and separate `mechanism_guards`. Tested scenarios cover effective corrections, reserved namespaces and overlay membership, measurement/sample/test/condition and derivation-parent dependencies, scoped vetoes, unsupported operations, evidence retention, author claims separate from ML authorization, and deterministic non-mutating behavior. Missing typed context can restrict an operation while the assertion remains preserved. Legacy advisory diagnostics and specialized low-level arithmetic/evidence utilities keep their contracts. They cannot substitute for operational guards. Universal production enforcement remains unverified.

## Researcher-executed regression receipts

| Checkpoint | Focused tests | Full regression | Net new passes |
|---|---|---|---:|
| Phase 1 baseline | — | 1316 passed, 1 skipped, 1 warning | — |
| P2-T01 | 27 passed in 2.45s | 1343 passed, 1 skipped, 1 warning in 42.11s | 27 |
| P2-T02 | 41 passed in 8.16s | 1357 passed, 1 skipped, 1 warning in 34.72s | 14 |
| P2-T03 | 57 passed in 6.02s | 1373 passed, 1 skipped, 1 warning in 26.58s | 16 |
| P2-T04 | 66 passed in 8.16s | 1382 passed, 1 skipped, 1 warning in 30.22s | 9 |

Final regression zero failures, 66 net new passing tests. Final commands as executed:

```powershell
python -B -m pytest -q -s --tb=short tests/corpus/extraction/test_scientific_validation.py tests/corpus/extraction/test_scientific_rules.py tests/corpus/extraction/test_qc_overlay.py tests/corpus/extraction/test_quantitative_qc.py
python -B -m pytest -q --tb=short
```

Known warning at `tests/corpus/extraction/test_pdf_evidence.py::test_real_pdf_reference_with_independent_oracle`. Historical `data/review/corpus/scientific_qc_review_v0_1/PSK_TMD_Scientific_QC_Review_Matrix_First34_Adjudicated.xlsx` remains unavailable, monitoring-only, without substitution. Historical integrity verification remains incomplete. Regression success does not establish extraction accuracy, independent benchmarking or full-corpus generalization.

## Transition after checkpoint

Phase 3 — NLP Machine Architecture is next, NOT_STARTED and subject to researcher direction after checkpoint completion. [APPROVED_ROADMAP](../APPROVED_ROADMAP.md) governs. The discussed Phase 3–11 decomposition remains provisional.

Reuse the accepted QC logic without reopening adjudications. Require explicit source-supported context and preserve historical authority, uncertainty and provenance. Require operational guards wherever scientific evidence is consumed, including alternate projections and derivations. Design modular contracts for text, tables, graphs and SI. Protect independent benchmarks against leakage. Keep technical compatibility separate from approval and ML eligibility. DR-P04 and DR-P05 remain pending, including modeling feasibility and loading-feature use. No authorization for quantitative or dataset release, expanded ML eligibility, training, publication or forced MP/CMR mapping.

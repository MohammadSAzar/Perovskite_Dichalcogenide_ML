# Phase 3 acceptance receipt — 2026-12-23

Researcher approval record for DR-030–DR-032 and HIST-020–HIST-021. Phase 3 CLOSED_WITH_LIMITATIONS, 4/4. The researcher accepted P3-T04, approved O01–O06 and confirmed the complete architecture. Earlier proposal and pending language in the preserved source documents describes their recording dates.

## 1. Accepted design and evidence

All four packages are ACCEPTED_WITH_LIMITATIONS. The decision tables below govern exact wording within [v0_1](../nlp_machine_architecture/v0_1/). Counts are accepted documentation receipts.

|Package|Documents|Lines|Bytes|Supported design criteria|Decision authority|
|---|---:|---:|---:|---:|---|
|P3-T01 unified architecture and contracts|4|285|49,192|11/11|[A01–A08 §1](../nlp_machine_architecture/v0_1/architecture_decisions.md#1-decisions-proposed-together)|
|P3-T02 multimodal acquisition|4|333|52,017|12/12|[M01–M06 §3](../nlp_machine_architecture/v0_1/p3_t02_handoff.md#3-proposals-for-review)|
|P3-T03 resolution and integration|4|359|54,719|13/13|[R01–R06 §3](../nlp_machine_architecture/v0_1/p3_t03_handoff.md#3-proposed-choices-for-joint-researcher-review)|
|P3-T04 orchestration and planning|4|325|46,871|15/15|[O01–O06 §3](../nlp_machine_architecture/v0_1/p3_t04_handoff.md#3-decisions-proposed-for-researcher-approval)|
|Total|16|1,302|202,799|51/51|26 accepted decisions|

The [execution design](../nlp_machine_architecture/v0_1/pipeline_orchestration_and_execution.md) specifies 23 stages and six profiles. GAP04 preparation lineage, GAP07 multimodal numerical attribution and GAP12 historical contract compatibility and documentation have design treatments only. Independent review assessed the supplied handoffs without a full independent readback of all sixteen files. No production Python changes, schema migrations, extraction runs, scientific re-adjudication, pytest or validator execution occurred in these four packages.

## 2. Authorized development boundary

Phase 4 AUTHORIZED, NOT_STARTED (0/5). Researcher approved the [implementation plan §§1–3](../nlp_machine_architecture/v0_1/phase4_implementation_plan.md) and [engineering gates G01–G17 §4](../nlp_machine_architecture/v0_1/pipeline_validation_and_isolation.md#4-proposed-phase-4-gates). No gate completion is claimed.

|Package|Principal gates|
|---|---|
|P4-T01 Runnable Source-to-Guard Vertical Slice|G01–G03, initial G11|
|P4-T02 Multimodal Acquisition and Native Evidence|G02–G07|
|P4-T03 Scientific Resolution and Scoped Review|G08–G12, initial G13|
|P4-T04 Reliability, Recovery and Restriction Enforcement|G13–G15|
|P4-T05 Independent Evaluation Readiness|G16–G17|

After checkpoint synchronization proceed directly to P4-T01. Require runnable synthetic PDF/XML processing, source anchors, coverage, explicit attribution and guarded scientific consumption including abstention. The slice demonstrates a limited path. Measure workstation budgets before scaling.

M04 initially limits plotted output to verified linear points. Preserve unsupported coverage, review and fallback for log axes, multiple series, overlap, bars, automatic plot discovery, OCR and intelligent extraction. Reconsider conditional capabilities if omission materially reduces scientific coverage. No new dependency, paid backend or cloud infrastructure authorized.

M06/R06 require access isolation before generation and resolution. Windows folders alone cannot prevent access. Later researcher-approved provisioning must demonstrate a restricted identity or equivalent verified isolation, deny historical answers and reference access, and separate sealed predictions from independent scoring. Phase 4 engineering readiness cannot establish Phase 5 accuracy or generalization.

## 3. Scientific authority and validation baseline

[Phase 2 acceptance](PHASE2_ACCEPTANCE_RECEIPT.md) remains binding. Historical build_overlay() applies P2-T02-F-v1 with SHA-256 `75ebf5d5072efd3954fe8d4e8ccb2ecc38bc5f1cbc982f6414f2dd93ef39ea57`. Keep 129 scoped Final QC decisions, Case47 removed, seven partial and 25 isolated outcomes. Keep 18 FINAL Batch07 dispositions including 11 quantitative blockers, 44 Task30 restrictions and three earlier withheld measurements. Preserve original evidence and provenance.

R04 requires current identity, authority and transitive dependency checks across renamed, cached and alternate projections. Use scientific_rules.evaluate and evaluate_evidence, overlay.validate_operation and scientific_validation.consume with quantitative_qc and derived_validation.validate_derivation. Honor operation_guard and mechanism_guards. Fail closed on missing context or stale views while preserving evidence. Preserve DR-006 and null unresolved classifications. DR-P04 and DR-P05 remain pending. No new loading-feature use, forced MP/CMR mapping, quantitative or dataset release, ML eligibility expansion, training or publication.

Latest researcher software receipt remains Phase 2. Focused 66 passed in 8.16 seconds. Full 1382 passed, 1 skipped, 1 known First34 warning in 30.22 seconds, zero failed. No fresh runtime validation.

## 4. Checkpoint boundary

Previous researcher-verified main `6a3674de838d8496ed33ae509a59307ce700b7ca`, mirror `6a3674d_r1` installed and synchronized with 17 members. Independent Project content readback passed with limitations. New Git persistence, push, external package verification and installation, Project synchronization and readback remain pending. Under DR-026 preserve all eight existing manifest exceptions and unique outgoing evidence. Expect 18 flat members after adding this receipt and refreshing affected members subject to verification. All sixteen architecture files belong in the Git checkpoint outside the flat mirror.

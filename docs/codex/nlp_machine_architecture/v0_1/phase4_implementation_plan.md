# Phase 4 bounded development proposal | v0.1

## 1. Package contract

Five proposed packages. Combine foundation with a runnable vertical slice to catch contract failures early. Expand readers before completing cross-source resolution. Exercise reliability from the first commit and reserve independent access testing for a frozen interface. P4-T01 → T02 → T03 → T04 → T05 is the acceptance order. Scientific resolver work technically needs T01 alone for text but its integration gate requires T02. No task authorized here.

NEW files below relative to src/psk_tmd/corpus/extraction/pipeline/ unless explicitly rooted. Each focused command identifies its NEW test module. EXTEND these new modules additively in subsequent tasks. REUSE existing imports without altering their historical contracts. See [gates §4](pipeline_validation_and_isolation.md#4-proposed-phase-4-gates) for exact evidence and [execution §1](pipeline_orchestration_and_execution.md#1-stage-graph-and-contracts) for stage IDs.

For every task protect source documents, inventory, snapshots, Stage20H, workbook, approval digest, prior receipts, accepted models and tests. Freeze independent synthetic expectations before running. Researcher runs one focused command at a time after implementation, then approved prior focused regressions and full regression once when appropriate via `python -B -m pytest -q --tb=short`. Compare with latest accepted receipt, including historical First34 warning, explain all deltas. No lost coverage, silent skips or unreviewed regressions. Stop at package gates for researcher acceptance. On a safety failure preserve evidence and stop affected publication. No benchmark answers, acquisition, uncontrolled batch execution, new dependency or release in any task.

## 2. Implementation packages

### P4-T01 — Runnable source-to-guard slice

Prerequisite researcher acceptance of Phase 3 and explicit implementation authorization. NEW __init__.py without side effects, contracts.py, runner.py, store.py, text.py, operations.py and scripts/run_scientific_pipeline.py. REUSE document models, extract_pdf_text, extract_xml_text, passage selection, EvidenceObservation, scientific_rules and consume. Use an argparse entry with --profile development, --plan and --output. Reject all other profiles initially.

run(plan) → run manifest. register(slot) → revision. read_text(region) → candidates. bind_explicit(candidate, anchors) → attributed assertion or alternatives. request_operation(op, refs, purpose) → guarded result. Implement 00–12 for a single explicit sample and fully evidenced hydrogen rate, then 17–18 and 20. Represent inapplicable preparation and unimplemented stages explicitly. No implicit condition defaults. Use an anchored synthetic native PDF paragraph and XML counterpart with independently stated context. Preserve XML via native companion, deny scientific consumption if adapter incomplete.

Deliver immutable fragments, references, coverage, attempt log, first restartable partition, decision and run report. F1–2 and S9 plus a missing-owner variant. Require G01–03 and initial G11 conversion checks. Explicit 2 mmol/h → 2000 µmol/h only with matching basis and supported context. Missing basis must veto and preserve the original. Repeat on unchanged input with equal semantic output. Stop before complex layouts, historical integration or general resolution. T02 consumes reader ports and T03 extends bind_explicit.

`python -B -m pytest -q --tb=short tests/corpus/extraction/test_pipeline_slice.py`

### P4-T02 — Multimodal acquisition

Prerequisite accepted T01. NEW regions.py, tables.py, figures.py, supplements.py. EXTEND text.py, contracts.py and runner.py stages 01–06. REUSE pdf_evidence discovery, extraction, annotation and calibrated reading helpers, native document readers and CandidateLink. discover(revision) → unit and region ledger. read(region, config) → fragments, candidates, assistance flags, coverage and failures. attach_supplement(reference, revisions) → supported association or alternatives.

Deliver header paths and continued-table chains, printed versus estimated values, panel provenance, SI native anchors, unsupported-format ledger and provisional cross-references. F1–8, S8 and S15. Require G02–07, including replay of one complex supported layout and rejection of an ambiguous continuation. Stop at evidence generation. No inferred experiment identity or automatic uncalibrated point values. T03 consumes all adapter routes including quarantines.

`python -B -m pytest -q --tb=short tests/corpus/extraction/test_pipeline_readers.py`

### P4-T03 — Scientific resolution and scoped review

Prerequisites accepted T01–02. NEW resolution.py, context.py, integration.py, review.py and historical.py loaded only in H. EXTEND operations.py and runner.py for 07–18. REUSE common models, band and mechanism candidate helpers, approved overlay, quantitative_qc, derivation and Phase 2 operation interfaces. resolve(bundle) → revisioned links. reconcile(links) → events and conflicts. assemble_claims(events) → subject bundles. queue(conflicts) → review items. historical_view(refs, revision) → scoped effective evidence.

Deliver procedure lineage, context applicability, independence keys, conflict groups, claim evidence, review replay and closed dependency manifests. S1–14 plus F6 and F9. Require G08–12 and G13 scoped decision tests. Reject stale or ambiguous joins while preserving valid siblings. Stop before externally available projections, new adjudication or blanket historical reruns. T04 consumes dependency and authority indexes.

`python -B -m pytest -q --tb=short tests/corpus/extraction/test_pipeline_resolution.py`

### P4-T04 — Reliability and enforcement

Prerequisites accepted T01–03. NEW recovery.py, budgets.py, reporting.py and projection.py. EXTEND runner.py, operations.py and store.py. REUSE Phase 2 guards and existing extraction validator outputs. resume(run_ref) → reconciled tasks. invalidate(change) → affected partitions. project(selection, purpose) → explicit refusal or synthetic authorized test view. report(run_ref) → denominator tables and diagnostics.

Deliver adversarial guard traces, interrupted-write recovery, budget receipts and selective replay results. F9 and S9–10,13–15 plus disk exhaustion, interrupted publication and review supersession. Require G13–15 and unchanged semantics on clean versus resumed runs. Stop before actual downstream release. T05 requires frozen plan, import inventory and export boundaries.

`python -B -m pytest -q --tb=short tests/corpus/extraction/test_pipeline_recovery.py`

### P4-T05 — Independent evaluation readiness

Prerequisites accepted T01–04 and separately approved isolation environment. NEW blind.py, sealing.py and separate scripts/inspect_prediction_seal.py outside the blind bundle. REUSE only vetted generic reader/resolver functions, never H initialization. admit(bundle) → capability receipt. seal(ledger) → custody manifest. verify_seal(receipt, expected_scope) → completeness decision.

Deliver offline synthetic packaging, OS access-denial evidence, immutable prediction handoff and independent synthetic scorer smoke test. F9, S12 and full fixture replay. Require G16–17 and all prior gates. A unit-test simulation cannot pass G16 alone. Stop if custody is unproven. No paper selection, real scoring, threshold choice or deployment. Results inform a separate Phase 5 decision.

`python -B -m pytest -q --tb=short tests/corpus/extraction/test_pipeline_isolation.py`

## 3. Capability roadmap

Baseline is required for Phase 4 engineering acceptance. Planned extensions retain explicit abstention until validated. Conditional work requires researcher approval for new dependencies, compute, scientific scope or changes to agreed baseline. Every deferred item needs researcher acceptance of the stated loss and independent fixture validation before enabling. Record exact unsupported extents and route to review. Never score human assistance as autonomous.

|REUSE starting point|Required baseline and owner|Enhancement or deferral, impact, fallback and validation|
|---|---|---|
|PDF/XML text, sections, passages|T01–02 native anchors, formulas, scientific notation, qualifiers and conditions|Planned multicolumn alternatives. Preserve ambiguous order and test offset replay F1–2.|
|Table discovery and configured extraction|T02 complex headers, footnotes, spans, ruled and borderless layouts, explicit continuation|Planned automatic continuation suggestions. Misaligned headers require layout review and F3 round-trip.|
|Printed annotations, text references|T02 panel captions, printed numbers and characterization anchors|Planned richer spectra and microscopy candidates. Uncalibrated features stay qualitative F4,6.|
|GraphReading, AxisCalibration, digitize_point|T02 verified assisted linear points and uncertainty|Planned component discovery using existing vector geometry for plot boxes, ticks and legend proposals. Verify against independent coordinates and reject false panels F5.|
|Linear calibration only|T02 flag log axes and preserve ticks|Conditional transformed calibration after scale, base and residual tests. No log estimates until known-point and mixed-scale tests pass. Route tick anchors to review.|
|Point/series evidence|T02 explicitly identified points per distinct series|Planned multiseries association with independently labelled legends. Defer automatic overlap separation because coincident traces lack unique ownership. Lose hidden points, preserve alternatives, test crossings and occlusion S15.|
|No assumed bar decoder|T02 retain bar labels and geometry candidates|Conditional bar endpoints after baseline, grouped/stacked and error-bar tests. Defer ambiguous stacks because segment origins are uncertain. Preserve annotations, review segments, no inferred heights.|
|Document identity, PDF/XML readers|T02 SI association, PDF/XML and bounded CSV, native locators and missing SI|Conditional HTML, DOCX, XLSX and image adapters. Complex structures need format-specific anchors. Retain inaccessible cells or regions in coverage and require F7–8 replay before use.|
|Native text availability|T02 detect scans and report missing text layer|Conditional offline OCR after rights, resource and dependency review. Without OCR lose image-only prose. Review crops and test symbol, minus-sign and superscript errors.|
|Generic parsing and dictionaries|T01–03 deterministic source-backed candidates|Defer mandatory learned or generative extraction because resource, reproducibility and leakage costs are unknown. Difficult expressions abstain. Optional local models require approval, anchor checks and independent ablation.|
|Common models and candidate links|T03 aliases, unpaired controls, synthesis, shared conditions, measurement resolution, conflicts and uncertainty|Planned broader reaction vocabularies. Keep unresolved links visible and test S1–8,13.|
|Mechanism, QC and operation guards|T03–04 evidence bundles, restricted operations, review and coverage|T05 verifies independent path. No automated adjudication. Require scoped replay, bypass and exposure tests S9–14.|

M04 limits initial numerical implementation only. Unvalidated plot types stay in scientific scope and denominator reporting. Before Phase 4 acceptance record each enhancement as demonstrated, conditionally unavailable or explicitly deferred with researcher disposition.

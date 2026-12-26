# Current state — Phase 4 in progress, P4-T03 accepted with limitations

Researcher reports main committed and pushed through P4-K02 at `7db113ea2e36f511a79fe11b044353a90a02f4be`. Live Git state was not rechecked. P4-T03 and P4-K03 Git persistence and subsequent consolidated mirror synchronization remain pending. The synchronized Project mirror `4257899_r1` reflects Phase 3.

## Current objective
**Current position.** Phase0 CLOSED (8/8). PPKS v1.0 ACCEPTED. Phase 1 CLOSED_WITH_LIMITATIONS (24/24 tasks, 8/8 deliverables, 12/12 gates passed, zero failed). Stage 8 closed. Phase 2 CLOSED_WITH_LIMITATIONS (4/4). Phase 3 CLOSED_WITH_LIMITATIONS (4/4) on 2026-12-23. Phase 4 IN_PROGRESS (3/5 accepted, 60% by package count). P4-T01 ACCEPTED_WITH_LIMITATIONS including R1–R3 (DR-033, HIST-022). P4-T02 R3 ACCEPTED_WITH_LIMITATIONS (DR-034, HIST-023). P4-T03 Scientific Resolution and Scoped Review ACCEPTED_WITH_LIMITATIONS (DR-035, HIST-024). See [Phase 2 acceptance](history/PHASE2_ACCEPTANCE_RECEIPT.md) and [Phase 3 acceptance](history/PHASE3_ACCEPTANCE_RECEIPT.md), DR-030–DR-032.

**Design baseline.** All 26 decisions accepted. The 51/51 design criteria across 16 documents do not demonstrate runtime behavior. Independent review covered the handoffs. GAP04, GAP07 and GAP12 have design treatments only. No new Phase 3 tests. Under `docs/codex/nlp_machine_architecture/v0_1/` use [the plan §2](nlp_machine_architecture/v0_1/phase4_implementation_plan.md), [execution §1](nlp_machine_architecture/v0_1/pipeline_orchestration_and_execution.md) and [gates §4](nlp_machine_architecture/v0_1/pipeline_validation_and_isolation.md). The architecture files belong in Git, outside the flat mirror.

**Approved sequence.** P4-T01 runnable source-to-guard slice (G01–03, initial G11) → P4-T02 multimodal acquisition and native evidence (G02–07) → P4-T03 scientific resolution and scoped review (G08–12, initial G13) → P4-T04 reliability, recovery and restriction enforcement (G13–15) → P4-T05 independent evaluation readiness (G16–17).

**Accepted slice.** Synthetic PDF/XML ingestion, digest-bound native fragments, explicit attribution, sequential execution, deterministic reports and discovery restart. G01–G03 evidence is limited to this development slice. Initial G11 conversion and veto evidence only. Full G11 remains open. Researcher full regression: 1405 passed, 1 skipped, 1 known First34 warning, zero failures. See [HIST-022](PROJECT_HISTORY.md#hist-022--p4-t01-acceptance-c) for receipts and boundaries.

**Accepted multimodal acquisition.** [HIST-023](PROJECT_HISTORY.md#hist-023--p4-t02-acceptance-c) records bounded synthetic G02–G07 evidence. Researcher results include 44 focused and 133 combined passes, 1449 full passes, 1 skip, 1 known First34 warning, zero failures. Single-series CLI review passed 9/9. All 22 candidates remain NO_RELEASE_GRANTED. Dedicated tests exercised assisted multiseries reading, overlap abstention and log/bar evidence retention. Real-corpus accuracy, coverage and recall remain NOT_ASSESSED.

**Accepted scientific resolution.** [HIST-024](PROJECT_HISTORY.md#hist-024--p4-t03-acceptance-c) records synthetic G08–G12 PASS and G13 INITIAL PASS only. Researcher results — 18 focused, resolution CLI PASS, ChatGPT report review PASS, 151 combined, 1467 full passes with 1 skip, 1 known First34 warning and zero failures. Report `reports/ac7603f84fc90ea6d03a2a18a973c216160f7146b8ca05bb340e40a0f12663f0.json` has 19 candidate guards (18 RESTRICTED, 1 SUPPORTED). Separate operation checks support comparison, aggregation eligibility and conditional concentration-removal arithmetic. No release.

Keyed synthetic structures and explicit restatements limit attribution. Arbitrary graph linkage, real-paper resolution, broader bypass protection, recovery, invalidation, resource containment, blind isolation and independent evaluation readiness remain unverified. Review replay used synthetic decisions. Scientific recall and extraction accuracy remain NOT_ASSESSED. Earlier limitations and holds stand.

**Limits.** Measure local resource ceilings. Keep advanced plots, OCR and intelligent extraction visible in coverage and reconsider material losses. No new dependency, paid backend or cloud approval. Blind workers require verified access denial before startup and separate custody. Folder separation alone is insufficient. Provisioning needs approval. Phase 5 accuracy is unverified. DR-P04 and DR-P05 remain pending. Preserve DR-006 and unresolved nulls. No loading-feature use, forced computational mapping, quantitative or dataset release, training or publication.

## Evidence and counts
- Canonical historical inventory 51 = 22 Stage20H + 21 assistant-suggested manual downloads + 8 researcher-discovered. Four legacy pilot aliases not independent works. 29 registered documents. All 51 version equivalences NOT_VERIFIED and current clearances NOT_ASSESSED. SI existence and dependency links projected for 13/21 and 19/22 respectively. Seven filename associations do not verify content.
- Stage20H frozen version: 22 papers/21 full text, 36 samples/reviewed families, 28 pair records, eight non-unknown reviewed detailed mechanism labels, four non-null ML records (three distinct classes), five mapping blockers resolved/12 nonblocking caveats. Not sufficient evidence for broad supervised modeling. Retain frozen JSON.
- New cohort: 29 screened (24 INCLUDE/5 EXCLUDE); 24 structurally extracted in nine snapshots, 477 measurement records, 148 historical QC issues. 27 outside this cohort are not 27 automatically eligible papers. Do not claim 477 ML rows.
- Final QC workbook: `data/review/corpus/scientific_qc_review_v0_1/PSK_TMD_Scientific_QC_Review_Matrix_Final.xlsx`, SHA-256 `187141de937b07254bff0c7cee8609b00604fd4b6f23ca959434355aae5448e1`, 390879 bytes, 110 sheets, 129 actual approved decisions across 21 papers, zero pending in matrix. Case47 removed; historical count 130. Batch07 (0003,0020,0021) 18 review issues outside matrix. Decisions may intentionally retain unknowns/withholding. Use the accepted read-only overlay. Historical snapshots remain unchanged.
- Reliability: evidence contract, review-assisted PDF table/figure extraction, scientific unit recognition, metric compatibility, structured derivation validation. Task30 `COMPLETED_WITH_RESTRICTIONS`; 44 extra derivation restrictions and three earlier withheld cases have FINAL dispositions and remain withheld. Five earlier cases not primary targets. Automatic dataset publication `NOT_READY`. Current benchmark not proof of automatic generalization, sample/test linking, or scientific correctness of whole corpus.
- Latest maintenance fix protects current workbook separately and reports unavailable exact historical First34 artifact. Local hash check before fix: 29 MATCH / 0 MISMATCH / 1 dynamic validator / 1 MISSING. Historical reproducibility incomplete. Exact warning is expected; do not suppress.

## Historical pre-PPKS software verification (researcher execution)
`python -m pytest -q --tb=short tests/corpus/extraction/test_reference_integrity.py tests/corpus/extraction/test_pdf_evidence.py::test_real_pdf_reference_with_independent_oracle`: 6 passed, 1 warning, 10.71s.
`python -m pytest -q --tb=short tests/corpus/extraction`: 329 passed, 1 skipped, 1 warning, 10.21s.
`python -m pytest -q --tb=short`: 1270 passed, 1 skipped, 1 warning, 20.42s; 0 failed. Baseline skip count unchanged; reason of this particular skip was not re-established in the summary output. No claim of testing private-source availability in this ZIP.
Commit `63d8a8d`: 74 files, +37833/-3; pushed five commits total. ZIP CRC verified, 332 files; all 229 Python AST parses successful. Source-level static audit is not fresh runtime validation.

## Active blockers / pending gates
- DR-025 records substantive acceptance with limitations. Researcher T20 regression 1316 passed, one skipped, one expected warning. T21 independent checks 125/125 passed. Neither grants scientific release.
- Historical First34 workbook unavailable: 70471 bytes expected, SHA-256 `f8ac96e9d1ea1b397ead0a3c97474767219e9da768d910fd4f68e081b694edf1`. No replacement, no historical hash change.
- T10–T13 receipts cover 78 assessed instances and 29 immutable matches. Scoped backup recovery 22/23, Final QC recovery incomplete. Existing Git exclusions still apply. T24 included the two consolidated JSONs in the verified Git checkpoint.
- Batch07, Task30 and the three earlier dispositions are FINAL. Retain all restrictions, including the 11 Batch07 P1 blockers. Full SI integration, generalized multimodal extraction, independent benchmarking and corpus-wide performance remain unverified.
- Comprehensive common-protocol dataset, statistical analysis, defensible ML, first paper and Track B not complete. Packaging old editable Git pin/encoding and offline reproducibility deferred for a separate approved task.

## Next bounded action
**Next bounded action.** Researcher runs `python scripts/validate_project_memory.py` and reviews P4-K03 with ChatGPT before selective staging. P4-T04 Reliability, Recovery and Restriction Enforcement is next under plan §2 (G13–G15). P4-T04 and P4-T05 are NOT_STARTED. This update does not authorize P4-T04 execution.

**Accepted implementation.** `build_overlay()` applies scoped Final QC and the approved P2-T02-F-v1 package. Of 129 cases, 75 APPLIED, 14 RESTRICTED, 7 PARTIAL, 8 CONFIRMED and 25 ISOLATED. Preserve the removed case and attribution limits. Use `consume()` through scientific rules or `overlay.validate_operation()` and respect `operation_guard` and `mechanism_guards`. Technical compatibility grants no release or ML permission. Researcher P2-T04 focused 66 passed in 8.16s, full 1382 passed, 1 skipped, 1 known First34 warning in 30.22s, zero failed. Preserve 18 FINAL Batch07 dispositions including 11 quantitative blockers, 44 Task30 holds and three prior holds. Require dependency closure and current guards across alternate projections.

**Local PPKS only.** DR-026 LATEST_ONLY preserves the bootstrap, legacy handoff and all historical manifest exceptions. Preserve unique outgoing evidence before verified replacement and authorized retirement. The marker retains bootstrap provenance and PPKS acceptance. Phase 4 indicates the active phase.

<!-- ppks-state: {"baseline_date": "2026-12-04", "baseline_commit": "63d8a8d0447ee4199a806a9290f8782d3257cb6d", "phase": 4, "status": "ACCEPTED"} -->


## Historical receipts through P1-K01

The checkpoint, progress and pending statements below apply at their recorded milestones. DR-025 and DR-026 govern subsequent status and local retention.

## PPKS validation receipt — researcher execution, 2026-12-04

Local implementation and acceptance hardening are complete. Initial structural validation returned zero issues; initial focused tests passed 9 in 2.25s. After hardening:
- `python scripts/validate_project_memory.py`: `{"issues": [], "scope": "knowledge structure only"}`.
- `python -m pytest -q --tb=short tests/test_project_memory.py`: **28 passed in 2.01s**.
- `python -m pytest -q --tb=short`: **1298 passed, 1 skipped, 1 warning in 22.39s**, zero failed.
The expected RuntimeWarning concerns the unavailable historical First34 workbook. Relative to the pre-PPKS baseline, 28 additional tests pass, with no increase in failed or skipped tests. Historical reproducibility remains limited; the Final workbook is not a historical replacement.

PPKS technical/operational acceptance ACCEPTED. Phase0 CLOSED (8/8 gates); outstanding Phase0 tasks 0. Phase1 authorization GRANTED. Repository Baseline COMPLETED: P1-T01 ACCEPTED, P1-T02 ACCEPTED, P1-T03 ACCEPTED_WITH_FINDINGS. Phase1 progress 3/24 (12.5%) under the current execution decomposition; overall exit gate remains open.

## Assessment closure receipt — 2026-12-05

Researcher reported zero-issue documentation-delta and subsequent assessment-closure structural validation. Independent assessment: PASSED WITH FINDINGS, 10 SUPPORTED; no reported safety-critical issue. FCR-001/002 wording addressed; FCR-003 remains deferred DR-P05. Independent reviewer inspected README/CURRENT_STATE diffs, register tail and complete handoff and found them consistent. Historical stage receipt remains in history/PPKS_FRESH_CHAT_ASSESSMENT_RECEIPT.md. See [final acceptance receipt](history/PPKS_FINAL_ACCEPTANCE_RECEIPT.md) for the later explicit decision and remaining gates.

## Operational acceptance and closure evidence

Latest researcher-verified checkpoint: main, b440f29089a1beb5d481fe037d8da2d466248470; commit message `Record PPKS v1.0 operational acceptance and Phase 0 closure authorization`; push `2d6f241..b440f29 main -> main`; post-P1-T03 status `## main...origin/main`. These are transferred receipts, not live Codex checks.

Tasks41–42: storage/extraction and upload of13 mirror files confirmed. Task43 readback FAILED for reported unavailable file access; cause not established. Task44 accessibility diagnostic PASSED (8/8 checks). Task45 retest in the same conversation as Task44 read13/13 files and supported8/8 domains; reviewer accepted at question-domain level, no observed blocking/safety-critical finding. Task46 researcher accepted and authorized closure recording. Future accessibility is not guaranteed. See [Phase0 closure receipt](history/PPKS_PHASE0_CLOSURE_RECEIPT.md) for chronology, evidence limitations and RB-F01–08. Baseline metadata remains historical, not live HEAD.

## P1-K01 transferred receipts

PPKS technical/operational acceptance ACCEPTED. Phase0 CLOSED (8/8 gates); outstanding Phase0 tasks 0. Phase1 authorization GRANTED. Repository Baseline COMPLETED: P1-T01 ACCEPTED, P1-T02 ACCEPTED, P1-T03 ACCEPTED_WITH_FINDINGS. Phase1 progress 3/24 (12.5%) under the current execution decomposition; overall exit gate remains open. Mirror PPKS_PROJECT_MIRROR_b440f29_r3.zip: reviewer-reported14/14 byte-identical and CRC passed. Task90 storage52/52 files,9/9 directories,6 root directories,zero loose root files/missing/unexpected/hash or size mismatches. Task91 final documentation synchronization COMPLETED9/9 (100%). Earlier pending-state receipts remain historical; DR-024 supersedes their active closure/authorization status only. See [Repository Baseline receipt](history/PHASE1_REPOSITORY_BASELINE_RECEIPT.md). Baseline metadata retains pre-PPKS date/commit as historical provenance, not current HEAD.

Track A direction: finish Phase1 efficiently, integrate129 QC decisions, handle18 Batch07 issues and44 derivation restrictions, improve generalizable extraction from QC evidence, independently benchmark, process the canonical51-paper inventory under a common protocol respecting eligibility/access/missingness, then develop research data and analysis. No phase gate, scientific definition or live-extraction authorization is bypassed.

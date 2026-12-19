# Chat handoff — Phase 1 and Phase 2 closed with limitations (2026-12-19)

Project: PhD Proj, PSK–TMD photocatalysis, repository `psk-tmd-ml`, branch main. Read PROJECT_MEMORY_INDEX.md, CURRENT_STATE.md and applicable canonical rules before substantive work. Reply in Persian when requested (RTL-friendly); preserve English technical identifiers. Do not mix with other projects.

**Current position.** Phase0 CLOSED (8/8). PPKS v1.0 ACCEPTED. Phase 1 CLOSED_WITH_LIMITATIONS (24/24 tasks, 8/8 deliverables, 12/12 gates passed, zero failed). Stage 8 closed. Phase 2 CLOSED_WITH_LIMITATIONS (4/4 packages accepted on the final closure record of 2026-12-19). Phase 3 — NLP Machine Architecture is next, NOT_STARTED and awaiting researcher direction after checkpoint synchronization. See [Phase 2 acceptance](history/PHASE2_ACCEPTANCE_RECEIPT.md), DR-027–DR-029.

Last verified commit on main `381f697489675a5b5645561bc551301c02483f2a`, installed mirror `381f697_r1` (researcher receipts). These predate Phase 2 implementation. The new Git checkpoint, push and Project refresh are pending.

**Scientific direction:** preserve accepted proposal (ML-assisted PSK–TMD water splitting). Track A priority: reliable generalizable multimodal NLP Machine for complete canonical 51-paper inventory, comprehensive research dataset, independent benchmark, statistics/ML and first research paper. Track B MP/CMR separate or approved parallel, no mandatory label mapping. Oxide ABO3 and doped MX2, photocatalytic applications broadly. No representative sample, no formula-only mechanism, no automatic Z/S→ML class, preserve context, contradictions, source/version/SI and uncertainty. Use calibrated researcher-reviewed evidence tiers. No publication or training approval inferred from tests.

**Counts and distinctions:** 51 inventory = 22 Stage20H + 21 manual suggestion + 8 researcher additions; four old pilot aliases not extra works. Stage20H frozen 22 papers, 21 historical full-text, one metadata-only, 36 sample/families, 28 pair records, 8 non-unknown reviewed detailed mechanism labels, 4 non-null ML records (3 classes), 12 nonblocking caveats. New 29 screened: 24 INCLUDE and 5 EXCLUDE; 24 structurally extracted in nine snapshots, 477 measurements, 148 historical QC issues. Final QC workbook (110 sheets, hash in CURRENT_STATE) contains 129 adjudicated actual issues across 21 papers, zero pending in matrix; historical case47 removed; 18 Batch07 issues outside matrix. Do not claim all 51 extracted/approved; 27 outside the new extraction cohort include older Stage20H and exclusions. The reviewed overlay applies scoped decisions without changing historical snapshots.

**Known restrictions.** First34 unavailable, monitoring only, no substitution. Final QC P/Q govern within scope. Preserve 106 exact, four ambiguous and 19 unresolved links, 18 separate Batch07 issues, 44 additional restrictions and three earlier withheld measurements. No automatic release. Operational enforcement is limited to connected consumers. Publication NOT_READY. All 51 version equivalences NOT_VERIFIED and clearances NOT_ASSESSED. SI projection and backup coverage remain partial.

**Workflow:** human-assisted protocol v1.0 approved Dec3; ChatGPT independent review/task spec, Codex local code/docs/test design and debugging, researcher executes pytest/Git one command at a time. No Codex pytest/Git/live operations, no redundant scans/reruns, no manual code workaround, no weaker validation. Use explicit evidence/status and approval gates. Update PPKS when decisions or checkpoints change. Source history in PROJECT_HISTORY/DECISION_REGISTER; old prompts metadata in history/PROMPT_CATALOG; private archive available on demand, not active instruction.

**Next bounded action.** Researcher runs `python scripts/validate_project_memory.py` and submits the result and delta for review. Then review the checkpoint scope, commit, push and verify synchronization under the human-assisted protocol. Prepare and verify replacement packages before authorized installation and researcher-controlled Project synchronization and readback.

**Accepted implementation.** `build_overlay()` applies scoped Final QC and the approved P2-T02-F-v1 package. Of 129 cases, 75 APPLIED, 14 RESTRICTED, 7 PARTIAL, 8 CONFIRMED and 25 ISOLATED. Preserve the removed case and attribution limits. Use `consume()` through scientific rules or `overlay.validate_operation()` and respect `operation_guard` and `mechanism_guards`. Technical compatibility grants no release or ML permission. Researcher P2-T04 focused 66 passed in 8.16s, full 1382 passed, 1 skipped, 1 known First34 warning in 30.22s, zero failed.

**Local PPKS only.** LATEST_ONLY keeps the verified checkpoint, transfer package and flat mirror. Preserve the bootstrap, legacy handoff and all seven manifest exceptions. The installed mirror predates this delta. The state marker records PPKS acceptance and historical bootstrap provenance. Phase 3 denotes the next planning position only.

<!-- ppks-state: {"baseline_date": "2026-12-04", "baseline_commit": "63d8a8d0447ee4199a806a9290f8782d3257cb6d", "phase": 3, "status": "ACCEPTED"} -->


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

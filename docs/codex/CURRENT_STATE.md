# Current state — Phase1 Repository Baseline complete, 2026-12-10

Latest researcher-verified checkpoint: main, b440f29089a1beb5d481fe037d8da2d466248470; commit message `Record PPKS v1.0 operational acceptance and Phase 0 closure authorization`; push `2d6f241..b440f29 main -> main`; post-P1-T03 status `## main...origin/main`. These are transferred receipts, not live Codex checks.

## Current objective
Phase1 Repository and Corpus Reconciliation is active; remaining scientific reconciliation gates are open.

## Evidence and counts
- Canonical historical inventory 51 = 22 Stage20H + 21 assistant-suggested manual downloads + 8 researcher-discovered. Four legacy pilot aliases not independent works. Registry, 29 new document identities, bibliography and screening were historically reported complete; exact local files need reconciliation, not assumed contained in ZIP.
- Stage20H frozen version: 22 papers/21 full text, 36 samples/reviewed families, 28 pair records, eight detailed positives, four non-null ML records (three distinct classes), five mapping blockers resolved/12 nonblocking caveats. Not sufficient evidence for broad supervised modeling. Retain frozen JSON.
- New cohort: 29 screened (24 INCLUDE/5 EXCLUDE); 24 structurally extracted in nine snapshots, 477 measurement records, 148 historical QC issues. 27 outside this cohort are not 27 automatically eligible papers. Do not claim 477 ML rows.
- Final QC workbook: `data/review/corpus/scientific_qc_review_v0_1/PSK_TMD_Scientific_QC_Review_Matrix_Final.xlsx`, SHA-256 `187141de937b07254bff0c7cee8609b00604fd4b6f23ca959434355aae5448e1`, 390879 bytes, 110 sheets, 129 actual approved decisions across 21 papers, zero pending in matrix. Case47 removed; historical count 130. Batch07 (0003,0020,0021) 18 review issues outside matrix. Decisions may intentionally retain unknowns/withholding. Integration into production snapshots not yet demonstrated.
- Reliability: evidence contract, review-assisted PDF table/figure extraction, scientific unit recognition, metric compatibility, structured derivation validation. Task30 `COMPLETED_WITH_RESTRICTIONS`; 44 extra derivation restrictions and three earlier withheld cases need targeted follow-up. Five earlier cases not primary targets. Automatic dataset publication `NOT_READY`. Current benchmark not proof of automatic generalization, sample/test linking, or scientific correctness of whole corpus.
- Latest maintenance fix protects current workbook separately and reports unavailable exact historical First34 artifact. Local hash check before fix: 29 MATCH / 0 MISMATCH / 1 dynamic validator / 1 MISSING. Historical reproducibility incomplete. Exact warning is expected; do not suppress.

## Historical pre-PPKS software verification (researcher execution)
`python -m pytest -q --tb=short tests/corpus/extraction/test_reference_integrity.py tests/corpus/extraction/test_pdf_evidence.py::test_real_pdf_reference_with_independent_oracle`: 6 passed, 1 warning, 10.71s.
`python -m pytest -q --tb=short tests/corpus/extraction`: 329 passed, 1 skipped, 1 warning, 10.21s.
`python -m pytest -q --tb=short`: 1270 passed, 1 skipped, 1 warning, 20.42s; 0 failed. Baseline skip count unchanged; reason of this particular skip was not re-established in the summary output. No claim of testing private-source availability in this ZIP.
Commit `63d8a8d`: 74 files, +37833/-3; pushed five commits total. ZIP CRC verified, 332 files; all 229 Python AST parses successful. Source-level static audit is not fresh runtime validation.

## Active blockers / pending gates
- PPKS technical/operational acceptance ACCEPTED. Phase0 CLOSED (8/8 gates); outstanding Phase0 tasks 0. Phase1 authorization GRANTED. Repository Baseline COMPLETED: P1-T01 ACCEPTED, P1-T02 ACCEPTED, P1-T03 ACCEPTED_WITH_FINDINGS. Phase1 progress 3/24 (12.5%) under the current execution decomposition; overall exit gate remains open.
- Historical First34 workbook unavailable: 70471 bytes expected, SHA-256 `f8ac96e9d1ea1b397ead0a3c97474767219e9da768d910fd4f68e081b694edf1`. No replacement, no historical hash change.
- Most `data/raw/` and `data/interim/` local inputs excluded from Git; 24 of 31 historical protected paths absent from ZIP. Five Stage20H files match historical bytes after LF→CRLF diagnostic only; one historical test matches; evolving validator dynamic. Verify actual local assets in Phase1. Raw PDFs/SI and exact registry are not prerequisites for PPKS itself.
- 18 Batch07 QC cases and 44 derivation restrictions remain open; no blanket acceptance. Generalizable automatic table/plot/axis/series handling, full SI integration, independent holdout benchmark and identity linkage remain to be developed/evaluated.
- Comprehensive common-protocol dataset, statistical analysis, defensible ML, first paper and Track B not complete. Packaging old editable Git pin/encoding and offline reproducibility deferred for a separate approved task.

## Next bounded action
Researcher validates this P1-K01 knowledge delta and obtains independent review before checkpoint/mirror actions. Next scientific work should efficiently complete remaining Phase1 identity/document/SI/eligibility/integrity reconciliation under a separately bounded task. P1-T04, Phase2 and extraction development have not been started by this task.

<!-- ppks-state: {"baseline_date": "2026-12-04", "baseline_commit": "63d8a8d0447ee4199a806a9290f8782d3257cb6d", "phase": 1, "status": "ACCEPTED"} -->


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

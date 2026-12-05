# Current state — PPKS accepted, checkpoint pending, 2026-12-05

Last researcher-verified pre-PPKS checkpoint: main, `63d8a8d0447ee4199a806a9290f8782d3257cb6d`, historically committed, pushed and clean. This is not a claim about the current working tree. Explicit final researcher acceptance of PPKS v1.0 was granted on 2026-12-05 (14 Azar 1405), with recorded limitations and minor documentation corrections. Implementation and acceptance hardening are complete; previously executed structural/regression validation, fresh-chat assessment (PASSED WITH FINDINGS, 10 SUPPORTED), assessment-closure structural validation and independent documentation review are complete. Final acceptance-documentation structural verification, a new Git checkpoint and ChatGPT Project knowledge synchronization remain pending. ACCEPTED records the researcher decision, not completion of those subsequent actions. PPKS acceptance is not scientific dataset acceptance.

## Current objective
Roadmap Phase 0 — finish final documentation verification and checkpoint preparation for accepted PPKS. Phase 1 has not started and is not authorized.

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
- Explicit final researcher acceptance of PPKS v1.0 was granted on 2026-12-05 (14 Azar 1405), with recorded limitations and minor documentation corrections. Implementation and acceptance hardening are complete; previously executed structural/regression validation, fresh-chat assessment (PASSED WITH FINDINGS, 10 SUPPORTED), assessment-closure structural validation and independent documentation review are complete. Final acceptance-documentation structural verification, a new Git checkpoint and ChatGPT Project knowledge synchronization remain pending. ACCEPTED records the researcher decision, not completion of those subsequent actions. PPKS acceptance is not scientific dataset acceptance.
- Historical First34 workbook unavailable: 70471 bytes expected, SHA-256 `f8ac96e9d1ea1b397ead0a3c97474767219e9da768d910fd4f68e081b694edf1`. No replacement, no historical hash change.
- Most `data/raw/` and `data/interim/` local inputs excluded from Git; 24 of 31 historical protected paths absent from ZIP. Five Stage20H files match historical bytes after LF→CRLF diagnostic only; one historical test matches; evolving validator dynamic. Verify actual local assets in Phase1. Raw PDFs/SI and exact registry are not prerequisites for PPKS itself.
- 18 Batch07 QC cases and 44 derivation restrictions remain open; no blanket acceptance. Generalizable automatic table/plot/axis/series handling, full SI integration, independent holdout benchmark and identity linkage remain to be developed/evaluated.
- Comprehensive common-protocol dataset, statistical analysis, defensible ML, first paper and Track B not complete. Packaging old editable Git pin/encoding and offline reproducibility deferred for a separate approved task.

## Next bounded action
Researcher executes final structural validation of this acceptance-documentation delta, obtains independent review, reviews exact working-tree changes, stages only approved PPKS files, reviews staged changes, commits and pushes, then verifies the actual checkpoint and synchronizes the ChatGPT Project knowledge mirror. All these actions remain pending until execution receipts are supplied. Phase 0 remains active; Phase 1 has not started and requires separate explicit authorization after Phase 0 closure.

<!-- ppks-state: {"baseline_date": "2026-12-04", "baseline_commit": "63d8a8d0447ee4199a806a9290f8782d3257cb6d", "phase": 0, "status": "ACCEPTED"} -->


## PPKS validation receipt — researcher execution, 2026-12-04

Local implementation and acceptance hardening are complete. Initial structural validation returned zero issues; initial focused tests passed 9 in 2.25s. After hardening:
- `python scripts/validate_project_memory.py`: `{"issues": [], "scope": "knowledge structure only"}`.
- `python -m pytest -q --tb=short tests/test_project_memory.py`: **28 passed in 2.01s**.
- `python -m pytest -q --tb=short`: **1298 passed, 1 skipped, 1 warning in 22.39s**, zero failed.
The expected RuntimeWarning concerns the unavailable historical First34 workbook. Relative to the pre-PPKS baseline, 28 additional tests pass, with no increase in failed or skipped tests. Historical reproducibility remains limited; the Final workbook is not a historical replacement.

Explicit final researcher acceptance of PPKS v1.0 was granted on 2026-12-05 (14 Azar 1405), with recorded limitations and minor documentation corrections. Implementation and acceptance hardening are complete; previously executed structural/regression validation, fresh-chat assessment (PASSED WITH FINDINGS, 10 SUPPORTED), assessment-closure structural validation and independent documentation review are complete. Final acceptance-documentation structural verification, a new Git checkpoint and ChatGPT Project knowledge synchronization remain pending. ACCEPTED records the researcher decision, not completion of those subsequent actions. PPKS acceptance is not scientific dataset acceptance. Earlier full-suite receipts are not a new execution against this final documentation delta.

## Assessment closure receipt — 2026-12-05

Researcher reported zero-issue documentation-delta and subsequent assessment-closure structural validation. Independent assessment: PASSED WITH FINDINGS, 10 SUPPORTED; no reported safety-critical issue. FCR-001/002 wording addressed; FCR-003 remains deferred DR-P05. Independent reviewer inspected README/CURRENT_STATE diffs, register tail and complete handoff and found them consistent. Historical stage receipt remains in history/PPKS_FRESH_CHAT_ASSESSMENT_RECEIPT.md. See [final acceptance receipt](history/PPKS_FINAL_ACCEPTANCE_RECEIPT.md) for the later explicit decision and remaining gates.

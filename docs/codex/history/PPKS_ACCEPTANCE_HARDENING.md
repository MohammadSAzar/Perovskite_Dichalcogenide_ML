# PPKS acceptance hardening — external execution pending

Initial researcher receipts retained: structural validator issues=[], nine focused tests passed in 2.25s. Current edits have not been executed. CURRENT_STATE and CHAT_HANDOFF now distinguish those receipts from the historical pre-PPKS checkpoint and pending hardened validation/full regression/review/checkpoint. No future commit or Phase1 authorization is asserted.

Validator now rejects empty/non-object catalogs, malformed record containers and boolean/noninteger counts with controlled issues; CLI returns nonzero. Exact historical First34 path and SHA remain fixed. Unavailable remains valid without private files. Future HISTORICAL_ARTIFACT_RECOVERED requires recovery_evidence and researcher_approval_reference plus actual matching bytes at the historical path. This records approval evidence; software cannot authenticate the human approval itself. Final workbook substitution fails identity/hash checks. Current catalog and historical manifests were not modified.

Independent synthetic fixture requires no private sources. Real-document integration remains. Negative assertions identify the intended issue, including distinct invalid-status IDs, supersession, history duplication, missing/corrupt assets, malformed catalog CLI handling and recovery gates. Expected focused count: 28 (not executed). No Git, pytest or validator commands executed by Codex.

First external command: python scripts/validate_project_memory.py
Then: python -m pytest -q --tb=short tests/test_project_memory.py
Then, after reviewing focused results: python -m pytest -q --tb=short

Modified: scripts/validate_project_memory.py; tests/test_project_memory.py; docs/codex/CURRENT_STATE.md; docs/codex/CHAT_HANDOFF.md. This note is new. Active AGENTS/workflow/refactoring guidance retains researcher execution; no additional guardrail edits required. Scientific production code, decisions, datasets, historical reports and the bootstrap remain unchanged. No commit/push. Stop before Phase1.

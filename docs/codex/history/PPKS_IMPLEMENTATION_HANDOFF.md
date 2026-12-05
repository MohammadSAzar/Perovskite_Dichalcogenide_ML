# PPKS implementation — external execution pending

Canonical seeds and catalogs transferred from the external bootstrap; five roadmap assets verified byte-for-byte against SOURCE_CATALOG during copying. Private prompts, conversation export, inventory and bootstrap ZIP were not copied. Historical sources/manifests, QC decisions and production scientific code remain unchanged.

Old mandatory label-first mapping priority is superseded by DR-018 and the approved two-track roadmap. Older Codex test/Git execution defaults are superseded by the approved human-assisted protocol. Scientific rules retain their calibrated policy, with the supplied additive QC requirements. CURRENT_STATE and CHAT_HANDOFF retain pre-PPKS receipts and explicitly mark local implementation pending external validation. Explicit ppks-state JSON comments provide baseline date/commit/phase/status without live HEAD requirements.

Validator checks canonical files, Markdown links, decision/history identifiers, decision statuses/references, roadmap phases, state metadata agreement, catalog shape and asset hashes. Private scientific paths and external prompt references are not required local files. It does not assess scientific truth or execute Git/network operations. Tests use an isolated copy of canonical knowledge with independent corruptions. No validator or pytest execution has been performed; external results may expose corrections needed before acceptance.

First command: `python scripts/validate_project_memory.py`
Then: `python -m pytest -q --tb=short tests/test_project_memory.py`
Then, after review: `python -m pytest -q --tb=short`

Researcher executes one command at a time. No commit/push or Phase1 work authorized by this handoff. Update checkpoint metadata only after actual accepted execution and researcher checkpoint. Event-driven updates and weekly human review remain in PROJECT_MEMORY_INDEX and WORKFLOW_PROTOCOL.

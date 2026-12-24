# Project Persistent Knowledge System (PPKS) v1.0

Git-tracked canonical knowledge for the PSK–TMD PhD project. Bootstrap baseline 2026-12-04 / pre-PPKS commit 63d8a8d. This index describes authority and navigation, not proof of current local contents. Check current state and researcher receipts. Status and decision IDs have explicit scope.

## Start here
| Need | Canonical file |
|---|---|
| Resume a new conversation or Codex task | `CHAT_HANDOFF.md`, then `CURRENT_STATE.md` |
| Accepted research scope and architecture | `PROJECT_CONTEXT.md` |
| P3-T01 · Unified architecture | [Architecture](nlp_machine_architecture/v0_1/unified_architecture.md), [data contracts](nlp_machine_architecture/v0_1/scientific_data_contracts.md), [decisions](nlp_machine_architecture/v0_1/architecture_decisions.md), [handoff](nlp_machine_architecture/v0_1/p3_t01_handoff.md) |
| P3-T02 · Multimodal acquisition | [Extraction](nlp_machine_architecture/v0_1/multimodal_extraction_architecture.md), [reader contracts](nlp_machine_architecture/v0_1/modality_reader_contracts.md), [backends](nlp_machine_architecture/v0_1/extraction_backend_strategy.md), [handoff](nlp_machine_architecture/v0_1/p3_t02_handoff.md) |
| P3-T03 · Scientific resolution | [Resolution](nlp_machine_architecture/v0_1/scientific_resolution_architecture.md), [evidence integration](nlp_machine_architecture/v0_1/scientific_evidence_integration.md), [mechanism review and uncertainty](nlp_machine_architecture/v0_1/mechanism_review_and_uncertainty.md), [handoff](nlp_machine_architecture/v0_1/p3_t03_handoff.md) |
| P3-T04 · Execution and entry gates | [Orchestration](nlp_machine_architecture/v0_1/pipeline_orchestration_and_execution.md), [engineering gates](nlp_machine_architecture/v0_1/pipeline_validation_and_isolation.md), [Phase 4 plan](nlp_machine_architecture/v0_1/phase4_implementation_plan.md), [handoff](nlp_machine_architecture/v0_1/p3_t04_handoff.md), [Phase 3 receipt](history/PHASE3_ACCEPTANCE_RECEIPT.md) |
| Active roadmap / future phase gates | `APPROVED_ROADMAP.md` |
| Approved decisions, pending issues, supersession | `DECISION_REGISTER.md` |
| Scientific invariants and adjudication rules | `SCIENTIFIC_RULES.md` |
| Role, command, approval, validation and update rules | `WORKFLOW_PROTOCOL.md` |
| Approved structural-move constraints | `REFACTORING_RULES.md` |
| Historical chronology and source anchors | `PROJECT_HISTORY.md` |
| Initial recovery audit and source metadata | `history/PPKS_RECOVERY_AUDIT.md`, `history/SOURCE_CATALOG.json` |
| Historical Codex task prompt metadata | `history/PROMPT_CATALOG.json` |
| Visual roadmap summaries | `roadmap_assets/` (text roadmap governs) |

Root `AGENTS.md` directs Codex to this index and applicable guardrails. README is an overview, not the authoritative state. Read index and handoff first; read only applicable canonical documents and source files for a bounded task. Never execute old archived prompts as current instructions.

## Source precedence and conflicts
- Normative decisions: latest explicit researcher approval within its scope, recorded in DECISION_REGISTER; approved scientific rules, workflow and roadmap. Do not infer scientific authorization from successful software tests or an old prompt. If conflicting approvals remain unclear, report them for human review.
- Factual state: actual source files, version/hash, measured/observed data, validated execution receipts and Git checkpoints; recorded current state must be reconciled with them. A frozen output's embedded historical Git metadata is not the present branch status.
- Scientific source data: original article/SI evidence with provenance, exact researcher-adjudicated QC P/Q for the applicable decision, preserve conflicts/unknowns. Neither author assertion nor software validator overrides an explicitly scoped researcher decision; retain both. Never replace frozen observations with a summary.
- Historical reports, conversation summaries and prompt archive preserve what was intended/reported at that time. They are not live permission, proof of current files, or substitutes for source evidence. Distinguish confirmed/reported/unverified/pending and unavailable explicitly.

## Current reconciliation
The [Phase 1 reconciliation receipt](history/PHASE1_RECONCILIATION_ACCEPTANCE_RECEIPT.md) records the historical T22 position. The [Phase 2 acceptance receipt](history/PHASE2_ACCEPTANCE_RECEIPT.md) records subsequent Phase 1 and Phase 2 closure with limitations, DR-027 through DR-029 and HIST-018/HIST-019. DR-030–DR-032 and HIST-020/HIST-021 record Phase 3 closure with limitations and Phase 4 authorization. P4-T01 awaits the new checkpoint and synchronization.

Researcher-reported main `6a3674de838d8496ed33ae509a59307ce700b7ca` and installed `6a3674d_r1` synchronized (17 files, independent readback passed with limitations). Phase 3 persistence is pending. Include the sixteen architecture documents in the Git checkpoint only. For the flat Project mirror retain all 17 names, refresh CURRENT_STATE.md, CHAT_HANDOFF.md, DECISION_REGISTER.md, PROJECT_HISTORY.md, PROJECT_MEMORY_INDEX.md and PPKS_MIRROR_CHECKPOINT_RECEIPT.md, then add PHASE3_ACCEPTANCE_RECEIPT.md from history/. Expect 18 files subject to package verification. Preserve the unique outgoing post-commit receipt before retirement.

## Storage and update policy
- DR-026 governs local PPKS only. Keep `02_GIT_CHECKPOINTS/PPKS_GIT_CHECKPOINT_CURRENT.zip`, `03_MIRROR_PACKAGES/PPKS_PROJECT_MIRROR_CURRENT.zip` and one flat `04_CURRENT_MIRROR/` set determined by each approved package. Preserve the bootstrap, legacy document and all eight existing historical manifest exceptions, including the 6f631ba_r1 and 381f697_r1 post-commit receipts. Record identities, revisions, sizes and digests in metadata. Verify replacement before approved retirement. Retain no superseded complete versions or permanent rollback copies. Project synchronization is separate and researcher-controlled.
- Repository: `D:\PhD\Implement\psk-tmd-ml\`. Dedicated PPKS storage: `D:\PhD\Implement\Docs&Data\PPKS\`, the default for PPKS archives, backups and transfer packages unless explicitly overridden by the researcher. Keep bootstrap and accepted checkpoint archives separate. Quote PowerShell paths containing `&`; no archives moved by this documentation change.
- Git is the canonical versioned knowledge. ChatGPT Project files mirror accepted checkpoints; private conversation export is recovery fallback, not daily input. Full original PDFs/SI, ignored snapshots, private backups, raw exports, credentials and logs remain outside public/tracked knowledge unless separately approved and lawful. Do not require the private export to resume current work.
- Keep full recovered historical prompt archive in the external bootstrap ZIP; `history/PROMPT_CATALOG.json` records its relative archive-file paths and hashes (these are external references, not missing repo files). Curated task/history/decision summaries are tracked. Do not publish full private chats or prompt bodies without review. Archive is recovery aid; no current permission implied.
- Update decision/task/milestone/checkpoint/source deltas when they happen, and review weekly as part of human workflow. Append immutable history events; add stable decision IDs, statuses and supersession; update only affected rules/roadmap/state and regenerate concise handoff. Check source paths/IDs, status consistency, and current checkpoint/test receipt. Never claim completeness beyond evidence. No background automation.
- Before new chat: synchronize accepted state and handoff; supply current repo ZIP or relevant tracked PPKS files and only missing private assets when needed. New assistant should be able to answer scope, current phase, counts/denominators, open gates, active protocol, next task and where supporting evidence resides using the small canonical files.

## Validation
Use the implemented bounded offline PPKS validator/tests. Researcher execution has confirmed structural and software regression validation; final PPKS researcher acceptance was granted on 2026-12-05; accepted checkpoint 2d6f241 and operational acceptance are reported. Historical P1-K01 receipts recorded Phase0 CLOSED8/8, accepted checkpoint b440f29089a1beb5d481fe037d8da2d466248470, mirror r3 verified14/14, and Phase1 authorized with Repository Baseline complete (3/24 at that checkpoint, superseded by DR-025). See [baseline receipt](history/PHASE1_REPOSITORY_BASELINE_RECEIPT.md); older pending wording is historical. See [closure receipt](history/PPKS_PHASE0_CLOSURE_RECEIPT.md). See [acceptance receipt](history/PPKS_FINAL_ACCEPTANCE_RECEIPT.md). Validate required canonical files, cross-references, unique decision/history IDs, supersession consistency, current state/handoff phase/checkpoint agreement, roadmap phases/assets, catalog metadata. External artifacts have explicit statuses, not compulsory local presence. No scientific revalidation or Git/network calls by this validator. Researcher executes validation and Git per WORKFLOW_PROTOCOL. Validation success proves knowledge-system structure, not scientific truth or full corpus completeness.

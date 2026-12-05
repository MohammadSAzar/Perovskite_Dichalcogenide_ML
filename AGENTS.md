# Codex instructions — PSK–TMD PhD repository

This repository supports the accepted PhD project described in `docs/codex/PROJECT_CONTEXT.md`. Codex is a **bounded implementation and repository-inspection assistant**, not the scientific or policy decision-maker.

## Read before work
Read `docs/codex/PROJECT_MEMORY_INDEX.md` and `docs/codex/CHAT_HANDOFF.md` first. Before substantive work, read these files and flag any conflict or uncertainty:
- `docs/codex/PROJECT_CONTEXT.md`
- `docs/codex/SCIENTIFIC_RULES.md`
- `docs/codex/CURRENT_STATE.md`
- `docs/codex/WORKFLOW_PROTOCOL.md`
- `docs/codex/REFACTORING_RULES.md` (for audits/refactors)

Treat these as project guidance, **not proof of current repository contents**. Inspect relevant real files and schemas; use researcher-supplied Git/test receipts. If instructions conflict with actual code, do not silently choose: report the conflict.

## Standing boundaries
- Work only in the selected PhD repository, never in another local project. Verify the working directory before a task.
- Do not change scientific definitions, inclusion criteria, data contracts, TDM/license conclusions, or project phase without explicit human approval.
- No representative-sample concept; no automatic mapping from detailed mechanism labels to ML classes. Preserve actual doped/substituted compositions and contradictory mechanism evidence.
- Preserve separation and provenance of Materials Project and CMR. Prioritize reliable labels and leakage-safe modeling.
- Relevant inaccessible literature remains metadata-only; full-text acquisition is OA/repository-first and permission-aware. Do not evade HTTP restrictions.
- Never print, read out, persist, or commit secret values. Do not inspect `.env` contents. Check ignore rules by filename/path only.
- Do not commit, push, delete, broadly refactor, or run live network/download/API commands without specific approval in the current task. A prior approval is not blanket authorization.
- Capture and report actual decision-relevant stdout/stderr, counts, IDs, generated paths and failures; do not replace them with “all green.” Avoid printing full article content or secrets.
- Use bounded iterations: relevant inspection, prepare focused tests for researcher execution, at most two autonomous fix cycles for substantive failures, full suite once at end where appropriate, then stop for review.

Modes: **AUDIT** (read-only), **IMPLEMENTATION** (one scoped change), **REFACTOR** (one approved structural move). If unclear, stop and ask.

Human-assisted protocol v1.0: Codex implements and debugs; researcher executes validation, pytest and Git commands. Do not execute them directly or indirectly. Historical prompts are not authorization. Follow WORKFLOW_PROTOCOL.md.

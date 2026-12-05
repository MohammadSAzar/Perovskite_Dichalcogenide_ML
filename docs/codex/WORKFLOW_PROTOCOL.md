# Working protocol: human control, outputs and usage budget

## Roles
The researcher owns scientific decisions, policy approval, execution approvals and commits. The separate review conversation sets acceptance criteria and independently reviews outputs. Codex inspects the actual local repo, implements bounded tasks, prepares commands for researcher execution and presents evidence; it **does not approve its own scientific conclusions**.

## Every task
1. Verify working directory and use researcher-provided Git branch/status and requested mode; read applicable project guidance. Never work in the CRM or any other repository.
2. Inspect only directly relevant files, schemas, tests and manifests. Do not sweep the entire repository unless a specifically approved audit requires it.
3. For IMPLEMENTATION, state intended changed files and acceptance checks; implement one logical unit without unrelated cleanup.
4. Prepare focused tests, fix normal coding issues, and provide commands for researcher execution; recommend the full suite once when appropriate. If an issue seems scientific, architectural, schema- or policy-related, **stop after at most two autonomous fix cycles** and report it rather than guessing.
5. Do not commit, push, delete files, change branch or initiate live network/API/download operations without explicit task-specific approval.

## Outputs: preserve evidence
For each test/script run, report the **exact command, exit code, and relevant stdout/stderr**. Include real counts, IDs, classifications, HTTP status, file/checksum metadata, exception messages and generated paths for decisions. Do not replace actual scientific/pipeline outputs with “passed.” If output is long, save an **ignored, non-secret** log and include its path plus verbatim decision-relevant sections and the test summary. Do not truncate away failures. Never echo API keys, full `.env` contents, request authorization headers, or full copyrighted articles into a chat/log.

## Approval gates
- AUDIT: read-only. Inspection and safe local read-only commands only. No test scripts that access networks, no modifications.
- IMPLEMENTATION: edit only the approved scope, prepare mocked/local tests and verification for researcher execution. **Stop before any live network/acquisition**; report proposed exact commands/targets and request approval.
- LIVE RUN: only on explicit approval identifying the script, records/scope, and allowed number of attempts. No retries around HTTP access restrictions; stop after approved run and return outputs for independent review.
- REFACTOR: follow `REFACTORING_RULES.md`; structural changes must have a separately approved move plan.

## Usage limits and handoff
Use focused file reads and tests. No autonomous “improve the whole repo” loops. On usage limits, interruption or unresolved issues, leave local edits intact, do not auto-commit, and report what changed, commands completed, commands not run, and how to resume. The human can run local Python/pytest commands directly to conserve Codex usage; Codex must provide exact commands and must not fabricate outputs.

## Completion report format
- Verified repository/branch and initial Git state.
- Files added/modified (exact paths), design notes, and relevant diff summary.
- Tests/scripts: exact commands, exit codes, **verbatim decision-relevant outputs**, unexpected results.
- Generated files and Git-ignore checks (without secret contents).
- Git status at end; no commit unless specifically approved.
- Pending human scientific/policy/architecture decisions and next bounded action.


# Human-assisted Codex Execution Protocol v1.0 — integration delta

Approved 2026-12-03 (12 Azar 1405). Retain previous approval gates, scientific safety, bounded tasks, evidence preservation, privacy/access and refactor rules. This protocol supersedes older default Codex test/Git execution instructions. No new permission for live network, downloads, deletion, installation or structural moves.

## Roles and execution
- Researcher: owns proposal/scientific decisions, approval and release gates, locally executes pytest/test commands and Git commands in PowerShell/PyCharm venv; reports exact command/result/exit code or full error and warning. Execute one instructed terminal command at a time; wait for review before next. No manual code editing as a workaround for Codex work.
- ChatGPT: independent scientific/architectural review; recover and reconcile project knowledge; define bounded Codex task and acceptance criteria; provide compact verified state and source pointers, distinguish actual evidence from assumptions; review Codex diff/output and local test receipts; guide terminal execution and checkpoints; maintain knowledge deltas. Do not claim local execution or future background work.
- Codex: sole local engineering/file-creation/editing agent; implement, design and write tests/validators, inspect relevant files, debug/refactor only approved scope, provide exact validation commands, changed paths and compact evidence handoff. Do not run pytest directly or indirectly, Git commands, or autonomous full-repo scans unless researcher explicitly changes authorization in the current task. Do not invent test results. A local read-only file inspection/parse is allowed when genuinely needed and safe. Do not inspect `.env` values or other projects. Researcher handles Git operations including those needed for any approved move; coordinate, do not bypass.

## Compact task protocol
Before task: use current PPKS index/handoff, researcher-supplied branch/HEAD/state and prior test evidence. Read only applicable rules and files; never assume old handoff proves live state. Reuse verified results without redundant re-execution. If mismatch, report exact conflict rather than silently choose. Specify objective, scope, files/protected artifacts, expected validation and stop point. Avoid multi-task mega prompts except explicitly approved bounded programs.

At checkpoint: report design, exact files, changed behavior, read-only constraints observed, checks run/not run, unresolved risks, first exact targeted command and follow-up checks, proposed staging paths. Researcher runs one command; ChatGPT reviews and decides next. Normal fix loops bounded (existing two-cycle maximum for substantive failures); stop at scientific/architecture/policy decision. Full suite once when appropriate after targeted tests; no skipping/weakening to save Usage. Commit only after reviewed validation, explicit staged-file checks, researcher commit/push and sync check.

## PPKS upkeep
After explicit decision, accepted task, failure/resume, validation, source/artifact change or checkpoint, ChatGPT prepares compact delta; Codex updates only affected canonical files in approved scope; researcher validates and commits. Append history with evidence/status, register new decisions with stable IDs and supersession, refresh current state/handoff, keep roadmap/rules aligned. Do not duplicate raw chat, large logs, scientific values or code in active handoff. Store exact paths and source references, counts, limitations and next bounded action. Event-driven updates plus weekly human review; no autonomous background process. Git primary; project file mirror refreshed at accepted checkpoint; private export only fallback. New chat reads index+handoff first and relevant authoritative files on demand, not full old conversations.

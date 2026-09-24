# Working protocol: human control, outputs and usage budget

## Roles
The researcher owns scientific decisions, policy approval, execution approvals and commits. The separate review conversation sets acceptance criteria and independently reviews outputs. Codex inspects the actual local repo, implements bounded tasks, runs approved commands and presents evidence; it **does not approve its own scientific conclusions**.

## Every task
1. Verify working directory, active Git branch/status and requested mode; read applicable project guidance. Never work in the CRM or any other repository.
2. Inspect only directly relevant files, schemas, tests and manifests. Do not sweep the entire repository unless a specifically approved audit requires it.
3. For IMPLEMENTATION, state intended changed files and acceptance checks; implement one logical unit without unrelated cleanup.
4. Run focused tests, fix normal coding issues, then run the full suite once when appropriate. If an issue seems scientific, architectural, schema- or policy-related, **stop after at most two autonomous fix cycles** and report it rather than guessing.
5. Do not commit, push, delete files, change branch or initiate live network/API/download operations without explicit task-specific approval.

## Outputs: preserve evidence
For each test/script run, report the **exact command, exit code, and relevant stdout/stderr**. Include real counts, IDs, classifications, HTTP status, file/checksum metadata, exception messages and generated paths for decisions. Do not replace actual scientific/pipeline outputs with “passed.” If output is long, save an **ignored, non-secret** log and include its path plus verbatim decision-relevant sections and the test summary. Do not truncate away failures. Never echo API keys, full `.env` contents, request authorization headers, or full copyrighted articles into a chat/log.

## Approval gates
- AUDIT: read-only. Inspection and safe local read-only commands only. No test scripts that access networks, no modifications.
- IMPLEMENTATION: edit only the approved scope, run mocked/local tests and safe verification. **Stop before any live network/acquisition**; report proposed exact commands/targets and request approval.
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

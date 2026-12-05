# Safe repository organization and refactoring

Repository cleanup is allowed only as a **separate, staged task**, never incidental to feature development. There is no guarantee of zero risk: Git checkpoints, bounded moves and checks reduce risk; they do not replace review.

## Phase A: AUDIT only
Before suggesting moves, inspect the actual directories, file ownership, import and package references, script entrypoints, tests, config, relative/absolute data paths, docs and Git-ignore rules. Identify duplicate or apparently obsolete files **without deleting them**. Produce an inventory of current→proposed paths, reasons, affected references, behavior/schema risks and a proposed ordering. Do not change anything. Do not guess that an old file is unused.

## Phase B: approval
Submit the plan for human/scientific review. Any move touching frozen pilot outputs, sample/label schemas, provenance, API/permission decisions, identifiers or training splits is high-risk and requires an explicit decision.

## Phase C: one approved move
Prepare one approved logical move; researcher executes any `git mv` commands for tracked files. Update corresponding imports, entrypoints, tests, path configuration, docs and any packaging references in the **same bounded unit**. Do not alter scientific behavior, schema meaning, public interfaces or generated pilot data merely for tidiness. Do not delete old code or data unless explicitly approved after checking references and migration needs.

## Phase D: validation and review
Provide researcher commands for targeted tests, script/CLI smoke checks that are **offline** by default, then the full suite once if appropriate. Request and report researcher-executed commands, failures, actual outputs and `git diff --stat`/rename summary; search for stale path references. Stop if behavior changes or the migration needs unapproved decisions. Human reviews and commits each accepted step.

## Current structure constraints
Keep existing broad package boundaries (`common`, `corpus`, `materials`, `ml`); corpus has `discovery`, `access`, `acquisition` subpackages. Old flat corpus code/pilot discovery are frozen pending deliberate plans; do not infer that a new directory should absorb them. A targeted organization plan for `scripts` and `tests` may be proposed, but must preserve PowerShell commands, imports, data paths and reproducibility.

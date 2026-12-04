# Repository baseline — refactor audit, Stage 1 of 4

Date: 2026-09-24. Repository: `D:\PhD\Implement\psk-tmd-ml`.

## Scope and integrity

Inventory and baseline only. The sole authorized write is this report and its parent directory. No project code/data, configuration, or existing documentation was edited. No tests, project scripts, Python interpreter, dependency installation, network requests, downloads, staging, commits, or branch changes were executed. Secret-file contents were not read. Inspection stayed in this repository. No detailed dependency analysis or individual move proposals were performed. Later stages require human review.

The task-specific permission to create this report is a narrow exception to the guidance's general read-only AUDIT rule. The current task supersedes the historical next-downloader task in CURRENT_STATE.md; no scientific/project-phase decision is inferred from that change of task.

## Guidance and execution documents read

- `AGENTS.md`
- `docs/codex/PROJECT_CONTEXT.md`
- `docs/codex/SCIENTIFIC_RULES.md`
- `docs/codex/CURRENT_STATE.md`
- `docs/codex/WORKFLOW_PROTOCOL.md`
- `docs/codex/REFACTORING_RULES.md`
- `README.md`
- `pyproject.toml`
- `requirements.txt`
- `.gitignore`
- `.gitattributes`

Source, test, and script inspection was limited to filesystem structure and filenames; their Python contents were not read in this stage. A filename search for nested AGENTS.md, Markdown, TOML, INI, CFG, YAML/YML files in those three areas returned no matches (rg exit 1: no matches, not a execution failure). No other project was inspected.

## Git baseline

`Get-Location`: `D:\PhD\Implement\psk-tmd-ml`.

`git branch --show-current` (exit 0):

```text
main
```

`git rev-parse HEAD` (exit 0):

```text
9f2544bdeea65eb1907b227adf7eca12e53fe5f9
```

Initial `git status --short --branch` (exit 0):

```text
## main...origin/main [ahead 1]
```

Initial `git status` (exit 0):

```text
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
```

Initial `git status --porcelain=v1 --untracked-files=all` returned no output. Ahead status is relative to the existing local remote-tracking reference; no fetch was performed. This differs from the preceding conversation's untracked-guidance baseline; current Git observations govern this report.

## Declared environment and configuration

- PROJECT_CONTEXT.md states Python 3.10.11 as technical context.
- pyproject.toml declares `requires-python = ">=3.10"`; it does not pin 3.10.11.
- Installed Python, executable location, and installed dependency versions were NOT measured. Existing cache and egg-info directories are filesystem observations, not proof of the active environment.
- Package: `psk-tmd-ml`, version `0.1.0`; setuptools package discovery uses `where = ["src"]`.
- Build backend: `setuptools.build_meta`; build requirements: `setuptools>=68`, `wheel`.
- Pytest configuration: `testpaths = ["tests"]`, `pythonpath = ["src"]`.
- No runtime dependency list, optional test extras, or console-script entrypoints are declared in pyproject.toml.
- requirements.txt is the separate dependency manifest. Its exact contents follow; this records declarations only, not installation success or compatibility.

```text
annotated-types==0.8.0
certifi==2026.7.22
colorama==0.4.6
exceptiongroup==1.3.1
iniconfig==2.3.0
packaging==26.3
pluggy==1.6.0
-e git+https://github.com/MohammadSAzar/Perovskite_Dichalcogenide_ML.git@413ff22abdb1a2430c599a2e3faba095b211e001#egg=psk_tmd_ml
pydantic==2.13.4
pydantic_core==2.46.4
Pygments==2.20.0
pymupdf==1.28.2
pytest==9.1.1
python-dotenv==1.2.3
tomli==2.4.1
typing-inspection==0.4.2
typing_extensions==4.16.0
```

The editable VCS requirement pins the project to an older commit string than the current HEAD. Its installation behavior and relationship to the active checkout were not analyzed; do not run installation as part of this inventory.

.gitattributes specifies `* text=auto`, with LF for `.py`, `.md`, `.txt`, `.toml`, `.yml`, and `.yaml`.

## Documented execution conventions

The root README documents research scope and a Phase 0 status, but gives no setup, environment activation, test command, or script invocation examples. pyproject.toml supplies pytest discovery/import settings, rather than a documented shell command. Guidance requires execution from the verified repository, focused offline/mocked tests, bounded fix cycles, and a full suite once when appropriate. It requires exact commands, exit codes, and decision-relevant stdout/stderr. PowerShell commands, script entrypoints, imports, and data paths must survive any later approved reorganization.

No canonical script launcher is documented in the inspected root files. Python filenames under scripts/ are inventory evidence only; names such as preview, check, or test do not establish offline safety. Any future script invocation needs content/side-effect review in a separately approved stage. Live calls require explicit script, records/scope, and attempt-count approval. Existing scientific contracts and frozen pilot outputs must not change for tidiness.

## Inventory method

All Python files were enumerated with `rg --files --hidden --no-ignore src tests scripts -g '*.py' | Sort-Object` and cross-checked using `Get-ChildItem -Recurse -Force -File -Filter *.py`. Ignored files are included. Counts include `__init__.py`; test Python file counts are not collected test-case counts. Paths below are exact repository-relative Windows paths. Directory trees include all observed directories, including caches, egg-info, and empty directories; non-Python file contents are outside this inventory.

## src Python inventory — 79 files

```text
src\psk_tmd\__init__.py
src\psk_tmd\common\__init__.py
src\psk_tmd\common\config.py
src\psk_tmd\common\constants.py
src\psk_tmd\common\exceptions.py
src\psk_tmd\common\identifiers.py
src\psk_tmd\common\logging_utils.py
src\psk_tmd\common\models.py
src\psk_tmd\common\text_utils.py
src\psk_tmd\corpus\__init__.py
src\psk_tmd\corpus\access\__init__.py
src\psk_tmd\corpus\access\acquisition_blockers.py
src\psk_tmd\corpus\access\acquisition_decision.py
src\psk_tmd\corpus\access\builders.py
src\psk_tmd\corpus\access\combined_policy.py
src\psk_tmd\corpus\access\credentials.py
src\psk_tmd\corpus\access\elsevier_api_client.py
src\psk_tmd\corpus\access\elsevier_api.py
src\psk_tmd\corpus\access\evidence.py
src\psk_tmd\corpus\access\license_policy.py
src\psk_tmd\corpus\access\license.py
src\psk_tmd\corpus\access\location.py
src\psk_tmd\corpus\access\models.py
src\psk_tmd\corpus\access\oa_eligibility.py
src\psk_tmd\corpus\access\openalex_resolution.py
src\psk_tmd\corpus\access\openalex_runner.py
src\psk_tmd\corpus\access\openalex.py
src\psk_tmd\corpus\access\policy_evidence.py
src\psk_tmd\corpus\access\policy.py
src\psk_tmd\corpus\access\provider.py
src\psk_tmd\corpus\access\resolution.py
src\psk_tmd\corpus\access\route_proposal.py
src\psk_tmd\corpus\access\route_refinement.py
src\psk_tmd\corpus\access\url_verification.py
src\psk_tmd\corpus\access\verified_resolution.py
src\psk_tmd\corpus\acquisition\__init__.py
src\psk_tmd\corpus\band_calculation.py
src\psk_tmd\corpus\band_candidates.py
src\psk_tmd\corpus\band_claim_context.py
src\psk_tmd\corpus\band_claims.py
src\psk_tmd\corpus\band_material_assignment.py
src\psk_tmd\corpus\band_reference.py
src\psk_tmd\corpus\band_structured_extraction.py
src\psk_tmd\corpus\builders.py
src\psk_tmd\corpus\cardenas_reference.py
src\psk_tmd\corpus\compound_electronegativity.py
src\psk_tmd\corpus\consistency.py
src\psk_tmd\corpus\context.py
src\psk_tmd\corpus\discovery\__init__.py
src\psk_tmd\corpus\discovery\association.py
src\psk_tmd\corpus\discovery\candidates.py
src\psk_tmd\corpus\discovery\crossref.py
src\psk_tmd\corpus\discovery\deduplication.py
src\psk_tmd\corpus\discovery\execution_plan.py
src\psk_tmd\corpus\discovery\material_signals.py
src\psk_tmd\corpus\discovery\models.py
src\psk_tmd\corpus\discovery\openalex.py
src\psk_tmd\corpus\discovery\query_strategy.py
src\psk_tmd\corpus\discovery\runner.py
src\psk_tmd\corpus\discovery\screening.py
src\psk_tmd\corpus\discovery\selection.py
src\psk_tmd\corpus\document.py
src\psk_tmd\corpus\electronegativity_qc.py
src\psk_tmd\corpus\electronegativity.py
src\psk_tmd\corpus\extraction.py
src\psk_tmd\corpus\material_band_calculation.py
src\psk_tmd\corpus\material_band_record_builder.py
src\psk_tmd\corpus\mechanism_aggregation.py
src\psk_tmd\corpus\mechanism_postprocess.py
src\psk_tmd\corpus\pair_band_alignment.py
src\psk_tmd\corpus\pair_extraction.py
src\psk_tmd\corpus\pair_label_review.py
src\psk_tmd\corpus\passages.py
src\psk_tmd\corpus\pdf_text.py
src\psk_tmd\corpus\sections.py
src\psk_tmd\corpus\storage.py
src\psk_tmd\corpus\xml_text.py
src\psk_tmd\materials\__init__.py
src\psk_tmd\ml\__init__.py
```

### src directory tree

```text
src/
  psk_tmd/
  psk_tmd_ml.egg-info/
    __pycache__/
    common/
      __pycache__/
    corpus/
      __pycache__/
      access/
        __pycache__/
      acquisition/
      discovery/
        __pycache__/
    materials/
    ml/
```

## tests Python inventory — 77 files

```text
tests\common\test_config.py
tests\common\test_constants.py
tests\common\test_exceptions.py
tests\common\test_identifiers.py
tests\common\test_logging_utils.py
tests\common\test_models.py
tests\common\test_project.py
tests\common\test_text_utils.py
tests\corpus\access\__init__.py
tests\corpus\access\test_acquisition_blockers.py
tests\corpus\access\test_acquisition_decision.py
tests\corpus\access\test_builders.py
tests\corpus\access\test_combined_policy.py
tests\corpus\access\test_credentials.py
tests\corpus\access\test_elsevier_api_client.py
tests\corpus\access\test_elsevier_api.py
tests\corpus\access\test_evidence.py
tests\corpus\access\test_license_policy.py
tests\corpus\access\test_license.py
tests\corpus\access\test_location.py
tests\corpus\access\test_models.py
tests\corpus\access\test_oa_eligibility.py
tests\corpus\access\test_openalex_resolution.py
tests\corpus\access\test_openalex_runner.py
tests\corpus\access\test_openalex.py
tests\corpus\access\test_policy_evidence.py
tests\corpus\access\test_policy.py
tests\corpus\access\test_provider.py
tests\corpus\access\test_resolution.py
tests\corpus\access\test_route_proposal.py
tests\corpus\access\test_route_refinement.py
tests\corpus\access\test_url_verification.py
tests\corpus\access\test_verified_resolution.py
tests\corpus\acquisition\__init__.py
tests\corpus\discovery\__init__.py
tests\corpus\discovery\test_association.py
tests\corpus\discovery\test_candidates.py
tests\corpus\discovery\test_crossref.py
tests\corpus\discovery\test_deduplication.py
tests\corpus\discovery\test_execution_plan.py
tests\corpus\discovery\test_material_signals.py
tests\corpus\discovery\test_models.py
tests\corpus\discovery\test_openalex.py
tests\corpus\discovery\test_query_strategy.py
tests\corpus\discovery\test_runner.py
tests\corpus\discovery\test_screening.py
tests\corpus\discovery\test_selection.py
tests\corpus\test_band_calculation.py
tests\corpus\test_band_candidates.py
tests\corpus\test_band_claim_context.py
tests\corpus\test_band_claims.py
tests\corpus\test_band_material_assignment.py
tests\corpus\test_band_reference.py
tests\corpus\test_band_structured_extraction.py
tests\corpus\test_builders.py
tests\corpus\test_cardenas_reference.py
tests\corpus\test_compound_electronegativity_real.py
tests\corpus\test_compound_electronegativity.py
tests\corpus\test_consistency.py
tests\corpus\test_context.py
tests\corpus\test_electronegativity_qc.py
tests\corpus\test_electronegativity.py
tests\corpus\test_extraction.py
tests\corpus\test_material_band_calculation.py
tests\corpus\test_material_band_record_builder.py
tests\corpus\test_mechanism_aggregation.py
tests\corpus\test_mechanism_postprocess.py
tests\corpus\test_pair_band_alignment.py
tests\corpus\test_pair_extraction.py
tests\corpus\test_pair_label_review.py
tests\corpus\test_passages.py
tests\corpus\test_pdf_text.py
tests\corpus\test_pilot_pair_label_review.py
tests\corpus\test_pubchem_reference_build.py
tests\corpus\test_sections.py
tests\corpus\test_storage.py
tests\corpus\test_xml_text.py
```

### tests directory tree

```text
tests/
  common/
    __pycache__/
  corpus/
    __pycache__/
    access/
      __pycache__/
    acquisition/
    discovery/
      __pycache__/
  materials/
  ml/
```

## scripts Python inventory — 50 files

```text
scripts\add_pilot_arxiv_license_evidence.py
scripts\apply_pilot_acquisition_blockers.py
scripts\apply_pilot_acquisition_decisions.py
scripts\apply_pilot_acquisition_route_proposals.py
scripts\apply_pilot_association_qc.py
scripts\apply_pilot_combined_policy_resolution.py
scripts\apply_pilot_elsevier_api_requests.py
scripts\apply_pilot_license_policy.py
scripts\apply_pilot_oa_acquisition_eligibility.py
scripts\apply_pilot_openalex_location_classification.py
scripts\apply_pilot_openalex_resolution.py
scripts\apply_pilot_provider_identification.py
scripts\apply_pilot_route_refinement.py
scripts\build_cardenas_electronegativity_reference.py
scripts\build_pair_mechanism_labels.py
scripts\build_pilot_initial_access_records.py
scripts\build_pilot_material_band_records.py
scripts\build_pilot_pair_band_alignments.py
scripts\build_pilot_provider_policy_evidence.py
scripts\check_elsevier_api_readiness.py
scripts\check_setup.py
scripts\compare_electronegativity_references.py
scripts\demo_logging.py
scripts\fetch_pubchem_electronegativity_reference.py
scripts\inspect_mechanism_extraction.py
scripts\inspect_pilot_band_text.py
scripts\inspect_pilot_passages.py
scripts\inspect_pilot_v0_2.py
scripts\migrate_pilot_v0_1_to_v0_2.py
scripts\preview_combined_discovery.py
scripts\preview_compound_electronegativity.py
scripts\preview_crossref_discovery.py
scripts\preview_discovery_execution_plan.py
scripts\preview_discovery_queries.py
scripts\preview_discovery_runner.py
scripts\preview_elsevier_api_smoke_test.py
scripts\preview_mechanism_records.py
scripts\preview_openalex_access_evidence.py
scripts\preview_openalex_discovery.py
scripts\preview_pair_candidates.py
scripts\preview_pair_mechanism_aggregation.py
scripts\preview_pilot_band_extraction.py
scripts\preview_pilot_url_verification.py
scripts\rescreen_pilot_discovery.py
scripts\review_pilot_discovery.py
scripts\review_pilot_pair_mechanism_labels.py
scripts\run_pilot_discovery.py
scripts\run_pilot_openalex_access.py
scripts\run_pilot_url_verification.py
scripts\standardize_pilot_material_band_records.py
```

### scripts directory tree

```text
scripts/
```

## Navigation observations — no move proposals

- `scripts/` is completely flat: 50 Python files and no subdirectories. Filenames span discovery, access policy, verification, extraction, band properties, reference building, migrations, and diagnostics. This makes selecting an entrypoint harder; no claim of duplication or obsolescence is made.
- `src/psk_tmd/corpus/` has 29 immediate Python files alongside access, acquisition, and discovery subpackages. The mix of extraction, bands, mechanisms, storage, and reference-related names adds navigation burden.
- `tests/corpus/` has 30 immediate Python files alongside three subdirectories. It has a similar mixed-topic layout.
- `src/psk_tmd/corpus/access/` and `tests/corpus/access/` each contain 25 immediate Python files. They are bounded topical directories but relatively dense.
- Discovery contains 13 Python files on each side; common contains 8 on each side. Acquisition contains one initializer on each side. Materials and ML source directories each contain one initializer; their test directories contain no Python files.
- Existing `__pycache__` and `src/psk_tmd_ml.egg-info` directories are included in the tree. They are generated/ignored navigation clutter, not deletion candidates in this audit.

## Git-ignore baseline

Exact root .gitignore contents:

```text
.venv/
venv/
.idea/
__pycache__/
*.py[cod]
.ipynb_checkpoints/
.pytest_cache/
.coverage
htmlcov/
build/
dist/
*.egg-info/
.env
.env.*
.env.local
.env.*.local
*.log
data/raw/
data/interim/
tmp/
temp/
.DS_Store
Thumbs.db
```

Relevant effects:

- Raw articles beneath `data/raw/` and generated files beneath `data/interim/` are ignored.
- There is no explicit blanket rule here for `data/processed/`, `data/external/`, or `results/`; placement of future generated outputs must be checked explicitly. Those areas were not inspected.
- Local environments `.venv/`, `venv/`, IDE state `.idea/`, bytecode/caches, build/dist, egg-info, coverage output, logs, tmp/temp are ignored by the listed patterns.
- `.env`, `.env.*`, `.env.local`, and `.env.*.local` protect matching filenames. `.env.example` also matches `.env.*`; no exception is present. No secret or example-environment contents were read.
- Ignore rules do not untrack previously tracked files and are not a general secret-detection mechanism.

Path-only `git check-ignore -v` verification (exit 0; example paths were not created):

```text
.gitignore:18:data/raw/    data/raw/example.pdf
.gitignore:19:data/interim/    data/interim/example.json
.gitignore:2:venv/    venv/example
.gitignore:1:.venv/    .venv/example
.gitignore:13:.env    .env
.gitignore:14:.env.*    .env.example
.gitignore:17:*.log    example.log
.gitignore:12:*.egg-info/    src/psk_tmd_ml.egg-info/PKG-INFO
```

## Baseline checks proposed for later approval — NOT executed

1. Reconfirm root, branch, HEAD, and exact working-tree status with `Get-Location`, `git branch --show-current`, `git rev-parse HEAD`, and `git status --porcelain=v1 --untracked-files=all`. Establish a human-approved checkpoint; no automatic commit or push.
2. Identify the intended interpreter before testing: proposed `Get-Command python`, `python --version`, and `python -m pip --version`; record actual executable/version separately from declarations. After environment selection, consider `python -m pip check`. Do not install or update dependencies as a baseline side effect.
3. Review test collection/import side effects and script entrypoints for network access, writes, credentials, and local-data assumptions in the later approved analysis stage. Do not assume collection or `--help` is safe solely from filenames.
4. Once confirmed offline and authorized, proposed `python -m pytest --collect-only -q`, then one baseline `python -m pytest -q` from the repository root with the selected interpreter. Preserve collection counts, exact exit codes, stdout/stderr, skipped tests, failures, and missing fixture/data conditions. Neither command was run here.
5. Select focused tests and offline smoke checks for an approved structural unit only after affected imports, entrypoints, and paths are known. No specific script smoke command is asserted safe yet.
6. Before any approved move, capture tracked-file/path inventories and checksums for affected frozen artifacts without displaying article or secret content; determine packaging/import and data-path baselines during later stages. No data hashes were computed here.
7. Recheck ignore coverage for exact future output paths, and compare file counts/paths and Git diff/status before and after the approved unit. Proposed `git diff --check` and `git diff --stat` are review aids, not behavioral tests.
8. Report pre-existing failures separately. At most two autonomous substantive fix cycles within approved scope; stop for scientific, schema, policy, or architecture decisions rather than silently changing behavior. Full suite once at the appropriate end, then human review.

## Unexpected issues and uncertainties

- README.md still says `Current phase: Phase 0 — Project infrastructure.` and uses Gold Dataset / Gold-to-MP/CMR terminology. CURRENT_STATE.md describes a frozen discovery/access pilot, and PROJECT_CONTEXT.md says gold was renamed corpus. Documentation is inconsistent; no phase or terminology changes were made.
- The guidance's Python 3.10.11 context is narrower than package metadata's >=3.10 requirement. Actual environment remains unverified.
- requirements.txt contains an editable remote VCS reference pinned to a different commit than HEAD. This is a reproducibility follow-up, not a dependency-analysis conclusion.
- No documented root test/script command examples or canonical launcher were found. Tests and scripts were not executed to infer conventions.
- Root guidance is tracked/clean at this baseline, unlike the preceding audit's untracked state; main is now ahead 1. No cause or author is inferred.
- No scientific, policy, provenance, or schema conclusions were reassessed. The current stage is intentionally narrower than a complete refactor dependency audit.

## Completion boundary

Only this report and its parent directory were created. No project code or data was modified, no files were staged, and no commit was made. Stage 2 has not started. Human review is required before proceeding.

Final `git status --short --branch --untracked-files=all` after report creation (exit 0):

```text
## main...origin/main [ahead 1]
?? docs/codex/refactor_audit/01_repository_baseline.md
```

Inventory verification against a fresh `rg --files --hidden --no-ignore` enumeration: src 79, tests 77, scripts 50; all three report inventories match exactly (zero path differences). Total Python files: 206.

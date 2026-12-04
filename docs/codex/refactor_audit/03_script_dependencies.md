# Script dependencies — refactor audit, Stage 3 of 4

**Status: COMPLETE — 50/50 scripts inspected and mapped; planning only.**  
Date: 2026-09-24. Repository: `D:\PhD\Implement\psk-tmd-ml`.  
Proposal: **47 moves, 3 retained root entrypoints, 10 bounded migration units**. No move or execution is authorized by this report.

## 1. Resumption and integrity baseline

Working directory verified before writing: `D:\PhD\Implement\psk-tmd-ml`.
Active branch: `main`. HEAD: `9f2544bdeea65eb1907b227adf7eca12e53fe5f9`.

Exact initial output of `git status --short --branch --untracked-files=all`:

```text
## main...origin/main [ahead 1]
?? docs/codex/refactor_audit/01_repository_baseline.md
?? docs/codex/refactor_audit/02_source_test_dependencies.md
```

`git diff --name-status` and `git diff --cached --name-status` returned no output. Stage 1 (21,342 bytes) and Stage 2 (233,936 bytes) exist; Stage 3 did not exist. No fetch was performed; ahead status describes the local remote-tracking reference.

Fresh SHA-256 comparison against the saved inspection found **zero mismatches across 79 source + 77 test + 50 script files** and no inventory additions/deletions. All 50 scripts remain flat under scripts/; directory enumeration found no subdirectories there. This reuses the prior complete script-content inspection and Stage 2 import ledger instead of regenerating either earlier report.

Earlier report hashes before this write:

| Report | SHA-256 |
|---|---|
| 01_repository_baseline.md | B04617CB0215E8379EAC82322FF1FABBB701D8D3C5630F60C71AF63AFD58D5D1 |
| 02_source_test_dependencies.md | 7FFE64884E93516810A777496A1D9F6C4B1DB6E107AB0A73B417F7833D608A1A |

No unexpected tracked source, test, script, configuration or research-data changes were found. Git does not prove historical byte identity of ignored/untracked research data; no prior data checksum manifest was provided. Research-data contents were not opened or regenerated. This is an explicit evidence limit, not a claim of a data checksum audit. There is no observed integrity discrepancy requiring a stop.

Only this report is permitted to be created, as the user's explicit exception to read-only AUDIT guidance. No Python interpreter, project script, test, installation, live request, download or API was run. No secrets or .env contents were read. No other repository was inspected.

One read-only hash-inspection shell expression initially failed to parse (exit 1): `Unexpected token '.Replace' in expression or statement.` The corrected expression completed and compared all hashes. It did not execute project code or write files. No test failures occurred because no tests ran.

## 2. Guidance and evidence read

Exact guidance:
- `AGENTS.md`
- `docs/codex/PROJECT_CONTEXT.md`
- `docs/codex/SCIENTIFIC_RULES.md`
- `docs/codex/CURRENT_STATE.md`
- `docs/codex/WORKFLOW_PROTOCOL.md`
- `docs/codex/REFACTORING_RULES.md`

Prior audit evidence:
- `docs/codex/refactor_audit/01_repository_baseline.md`: baseline and complete script inventory.
- `docs/codex/refactor_audit/02_source_test_dependencies.md`: source/test maps, affected imports, compatibility requirements, U1–U7 and identified scientific risks. Preserved unchanged.

Execution/reference evidence: `README.md`, `pyproject.toml`, `requirements.txt`, `.gitignore`, `.gitattributes`, `docs/coding_conventions.md`, `docs/data_layout.md`, `docs/identifier_philosophy.md`; scoped documentation/configuration reference searches. Only execution-related metadata names in `.idea` were searched; no secret values. No .github/, .vscode/ or .run/ execution configuration was found. All 50 script bodies were inspected. Related source imports/implementations and test references were examined only for dependencies, path behavior, side effects and validation relevance.

File/line references below refer to the unchanged current files, not proposed destinations. All relative paths are repository-relative unless explicitly marked CWD, CLI, PROJECT_ROOT or SCRIPT_ROOT.

## 3. Organization decision and execution contracts

The current root is difficult to navigate because discovery previews, policy transforms, network probes, scientific extraction, references and a historical destructive migration share one flat 50-file directory. Names beginning with preview/apply/build do not reliably indicate execution safety.

Proposed responsibilities:
- discovery/: query planning, provider discovery, screening and association QC (10).
- access/: access evidence, provider/license decisions, route preparation, readiness and live access probes (20).
- labels/: mechanism/pair candidate inspection, aggregation and explicit pilot review (7).
- electronic/: band evidence and material/pair calculations (6).
- references/: reference construction, comparison and retrieval (3).
- development/: logging demonstration (1).
- root: setup diagnostic and two historical pilot-schema utilities (3).

No speculative acquisition/ folder is proposed: current acquisition-named scripts prepare decisions/routes/request specifications in the access layer, rather than operating a production full-text downloader. Existing source corpus/acquisition/ stays intact. A future approved downloader is a separate implementation task, not an audit omission.

Keep `check_setup.py` at root for its setup entrypoint. Keep `inspect_pilot_v0_2.py` and `migrate_pilot_v0_1_to_v0_2.py` at root because both derive the repository root from their own file depth and the migration has destructive historical behavior. No script is deleted or split.

All 47 proposed moves can be byte-preserving relocations **after** relevant Stage 2 import updates and approval of entrypoint compatibility. This does not mean running them is safe. Moving changes the old file entrypoint path and sys.path[0]; it is not transparent to external callers. Names, arguments, output basenames, data locations and scientific computations must remain unchanged. No automatic CWD change, sys.path injection, package initializer, console entrypoint or conversion to python -m scripts... is proposed.

### Root and CWD meanings

- PROJECT_ROOT is imported from `src/psk_tmd/common/config.py:4`: `Path(__file__).resolve().parents[3]`. Stage 2 keeps that module in place. Script moves do not alter this root. It assumes the checked-out source layout, not an arbitrary wheel installation.
- SCRIPT_ROOT means the two historical scripts' own `Path(__file__).resolve().parents[1]` (inspect line 14, migrate line 26). Moving either one folder deeper without changing code would incorrectly target scripts/data/. They stay at root.
- CWD means the process working directory; launch from the repository root to retain existing relative data behavior. CLI paths supplied by users remain absolute or CWD-relative as supplied.
- Scripts using only embedded input and stdout have no data-root dependency, but still need the correct psk_tmd installation/import path.
- No script-to-script imports, subprocess/runpy/importlib entrypoint dispatch, sys.path modifications or chdir calls were found in the scoped source/test/script search. Direct psk_tmd imports are absolute; no wildcard script imports were found.
- 48 scripts have a main guard. check_setup and demo_logging execute top-level statements during import. Main guards do not eliminate transitive import effects (notably credentials).
- Do not use a blanket import-all, runpy or --help smoke test. Most scripts do not parse --help and would enter normal work.

### Environment declarations, not installed-environment claims

Guidance names Python 3.10.11; pyproject declares >=3.10, setuptools src discovery and pytest tests/pythonpath=src. It declares no console entrypoints or runtime dependency list. requirements.txt declares Pydantic 2.13.4, PyMuPDF 1.28.2, pytest 9.1.1, python-dotenv 1.2.3 and certifi 2026.7.22, among other pins. Its editable Git requirement references commit 413ff22abdb1a2430c599a2e3faba095b211e001, different from current HEAD. Do not install it during this audit or assume it proves the selected checkout is importable. Installed interpreter/dependencies were not measured.

The existing pytest pythonpath setting applies to pytest, not automatically to direct script invocations. Future approved validation must establish the existing environment imports this checkout, without downloads or silently rewriting packaging.

## 4. Current tree — every Python script

```text
scripts/
    add_pilot_arxiv_license_evidence.py
    apply_pilot_acquisition_blockers.py
    apply_pilot_acquisition_decisions.py
    apply_pilot_acquisition_route_proposals.py
    apply_pilot_association_qc.py
    apply_pilot_combined_policy_resolution.py
    apply_pilot_elsevier_api_requests.py
    apply_pilot_license_policy.py
    apply_pilot_oa_acquisition_eligibility.py
    apply_pilot_openalex_location_classification.py
    apply_pilot_openalex_resolution.py
    apply_pilot_provider_identification.py
    apply_pilot_route_refinement.py
    build_cardenas_electronegativity_reference.py
    build_pair_mechanism_labels.py
    build_pilot_initial_access_records.py
    build_pilot_material_band_records.py
    build_pilot_pair_band_alignments.py
    build_pilot_provider_policy_evidence.py
    check_elsevier_api_readiness.py
    check_setup.py
    compare_electronegativity_references.py
    demo_logging.py
    fetch_pubchem_electronegativity_reference.py
    inspect_mechanism_extraction.py
    inspect_pilot_band_text.py
    inspect_pilot_passages.py
    inspect_pilot_v0_2.py
    migrate_pilot_v0_1_to_v0_2.py
    preview_combined_discovery.py
    preview_compound_electronegativity.py
    preview_crossref_discovery.py
    preview_discovery_execution_plan.py
    preview_discovery_queries.py
    preview_discovery_runner.py
    preview_elsevier_api_smoke_test.py
    preview_mechanism_records.py
    preview_openalex_access_evidence.py
    preview_openalex_discovery.py
    preview_pair_candidates.py
    preview_pair_mechanism_aggregation.py
    preview_pilot_band_extraction.py
    preview_pilot_url_verification.py
    rescreen_pilot_discovery.py
    review_pilot_discovery.py
    review_pilot_pair_mechanism_labels.py
    run_pilot_discovery.py
    run_pilot_openalex_access.py
    run_pilot_url_verification.py
    standardize_pilot_material_band_records.py
```

## 5. Proposed tree — every Python script

```text
scripts/
    check_setup.py
    inspect_pilot_v0_2.py
    migrate_pilot_v0_1_to_v0_2.py
    access/
        add_pilot_arxiv_license_evidence.py
        apply_pilot_acquisition_blockers.py
        apply_pilot_acquisition_decisions.py
        apply_pilot_acquisition_route_proposals.py
        apply_pilot_combined_policy_resolution.py
        apply_pilot_elsevier_api_requests.py
        apply_pilot_license_policy.py
        apply_pilot_oa_acquisition_eligibility.py
        apply_pilot_openalex_location_classification.py
        apply_pilot_openalex_resolution.py
        apply_pilot_provider_identification.py
        apply_pilot_route_refinement.py
        build_pilot_initial_access_records.py
        build_pilot_provider_policy_evidence.py
        check_elsevier_api_readiness.py
        preview_elsevier_api_smoke_test.py
        preview_openalex_access_evidence.py
        preview_pilot_url_verification.py
        run_pilot_openalex_access.py
        run_pilot_url_verification.py
    development/
        demo_logging.py
    discovery/
        apply_pilot_association_qc.py
        preview_combined_discovery.py
        preview_crossref_discovery.py
        preview_discovery_execution_plan.py
        preview_discovery_queries.py
        preview_discovery_runner.py
        preview_openalex_discovery.py
        rescreen_pilot_discovery.py
        review_pilot_discovery.py
        run_pilot_discovery.py
    electronic/
        build_pilot_material_band_records.py
        build_pilot_pair_band_alignments.py
        inspect_pilot_band_text.py
        preview_compound_electronegativity.py
        preview_pilot_band_extraction.py
        standardize_pilot_material_band_records.py
    labels/
        build_pair_mechanism_labels.py
        inspect_mechanism_extraction.py
        inspect_pilot_passages.py
        preview_mechanism_records.py
        preview_pair_candidates.py
        preview_pair_mechanism_aggregation.py
        review_pilot_pair_mechanism_labels.py
    references/
        build_cardenas_electronegativity_reference.py
        compare_electronegativity_references.py
        fetch_pubchem_electronegativity_reference.py
```

## 6. Exhaustive migration map

Risk combines path exposure with scientific/data/execution consequence; it is not a claim that a mechanical move changes science. All scripts require psk_tmd to resolve to this checkout. The detailed entries following the map enumerate imports, I/O, external dependencies, execution restrictions and evidence.

| # | Current exact path | Proposed exact path | Responsibility | Risk |
|---|---|---|---|---|
| 1 | `scripts/add_pilot_arxiv_license_evidence.py` | `scripts/access/add_pilot_arxiv_license_evidence.py` | Append the manually verified article-specific arXiv license evidence | HIGH |
| 2 | `scripts/apply_pilot_acquisition_blockers.py` | `scripts/access/apply_pilot_acquisition_blockers.py` | Assess blockers on acquisition decisions | HIGH |
| 3 | `scripts/apply_pilot_acquisition_decisions.py` | `scripts/access/apply_pilot_acquisition_decisions.py` | Resolve acquisition decisions from combined policy | HIGH |
| 4 | `scripts/apply_pilot_acquisition_route_proposals.py` | `scripts/access/apply_pilot_acquisition_route_proposals.py` | Propose access routes from classified locations | HIGH |
| 5 | `scripts/apply_pilot_association_qc.py` | `scripts/discovery/apply_pilot_association_qc.py` | Apply title-association QC | HIGH |
| 6 | `scripts/apply_pilot_combined_policy_resolution.py` | `scripts/access/apply_pilot_combined_policy_resolution.py` | Combine provider, article-license and provider-policy evidence | HIGH |
| 7 | `scripts/apply_pilot_elsevier_api_requests.py` | `scripts/access/apply_pilot_elsevier_api_requests.py` | Build Elsevier request specifications without sending requests | HIGH |
| 8 | `scripts/apply_pilot_license_policy.py` | `scripts/access/apply_pilot_license_policy.py` | Build article-license policy assessments | HIGH |
| 9 | `scripts/apply_pilot_oa_acquisition_eligibility.py` | `scripts/access/apply_pilot_oa_acquisition_eligibility.py` | Resolve OA eligibility separately from retrieval | HIGH |
| 10 | `scripts/apply_pilot_openalex_location_classification.py` | `scripts/access/apply_pilot_openalex_location_classification.py` | Classify candidate access locations | HIGH |
| 11 | `scripts/apply_pilot_openalex_resolution.py` | `scripts/access/apply_pilot_openalex_resolution.py` | Resolve original OpenAlex evidence against access records | HIGH |
| 12 | `scripts/apply_pilot_provider_identification.py` | `scripts/access/apply_pilot_provider_identification.py` | Identify provider from route and verification results | HIGH |
| 13 | `scripts/apply_pilot_route_refinement.py` | `scripts/access/apply_pilot_route_refinement.py` | Refine access routes using provider identity | HIGH |
| 14 | `scripts/build_cardenas_electronegativity_reference.py` | `scripts/references/build_cardenas_electronegativity_reference.py` | Serialize embedded Cardenas reference | HIGH |
| 15 | `scripts/build_pair_mechanism_labels.py` | `scripts/labels/build_pair_mechanism_labels.py` | Aggregate supplied sample/assessment records into pair labels | HIGH |
| 16 | `scripts/build_pilot_initial_access_records.py` | `scripts/access/build_pilot_initial_access_records.py` | Create access records from actionable screened candidates | HIGH |
| 17 | `scripts/build_pilot_material_band_records.py` | `scripts/electronic/build_pilot_material_band_records.py` | Extract pilot PDF evidence and construct per-material band records | HIGH |
| 18 | `scripts/build_pilot_pair_band_alignments.py` | `scripts/electronic/build_pilot_pair_band_alignments.py` | Construct curated eligible pair-band alignments | HIGH |
| 19 | `scripts/build_pilot_provider_policy_evidence.py` | `scripts/access/build_pilot_provider_policy_evidence.py` | Serialize embedded reviewed provider-policy evidence | HIGH |
| 20 | `scripts/check_elsevier_api_readiness.py` | `scripts/access/check_elsevier_api_readiness.py` | Check local API-key readiness without a network request | HIGH |
| 21 | `scripts/check_setup.py` | `scripts/check_setup.py` | Print interpreter and package-location setup diagnostics | LOW |
| 22 | `scripts/compare_electronegativity_references.py` | `scripts/references/compare_electronegativity_references.py` | Compare Cardenas and PubChem references with QC threshold | MEDIUM |
| 23 | `scripts/demo_logging.py` | `scripts/development/demo_logging.py` | Demonstrate project-wide logging | HIGH |
| 24 | `scripts/fetch_pubchem_electronegativity_reference.py` | `scripts/references/fetch_pubchem_electronegativity_reference.py` | Fetch PubChem periodic table and build reference | HIGH |
| 25 | `scripts/inspect_mechanism_extraction.py` | `scripts/labels/inspect_mechanism_extraction.py` | Inspect PDF mechanism extraction | MEDIUM |
| 26 | `scripts/inspect_pilot_band_text.py` | `scripts/electronic/inspect_pilot_band_text.py` | Print selected band-related pilot PDF text | MEDIUM |
| 27 | `scripts/inspect_pilot_passages.py` | `scripts/labels/inspect_pilot_passages.py` | Compare selected PDF passages with curated pilot evidence | MEDIUM |
| 28 | `scripts/inspect_pilot_v0_2.py` | `scripts/inspect_pilot_v0_2.py` | Validate and inspect historical pilot tables | LOW |
| 29 | `scripts/migrate_pilot_v0_1_to_v0_2.py` | `scripts/migrate_pilot_v0_1_to_v0_2.py` | Migrate historical pilot schemas with backup | CRITICAL |
| 30 | `scripts/preview_combined_discovery.py` | `scripts/discovery/preview_combined_discovery.py` | Query Crossref and OpenAlex, deduplicate and screen | HIGH |
| 31 | `scripts/preview_compound_electronegativity.py` | `scripts/electronic/preview_compound_electronegativity.py` | Calculate embedded five-compound reference examples | MEDIUM |
| 32 | `scripts/preview_crossref_discovery.py` | `scripts/discovery/preview_crossref_discovery.py` | Preview live Crossref discovery | HIGH |
| 33 | `scripts/preview_discovery_execution_plan.py` | `scripts/discovery/preview_discovery_execution_plan.py` | Display generated query execution/pilot plan | LOW |
| 34 | `scripts/preview_discovery_queries.py` | `scripts/discovery/preview_discovery_queries.py` | Display generated discovery queries and counts | LOW |
| 35 | `scripts/preview_discovery_runner.py` | `scripts/discovery/preview_discovery_runner.py` | Run a bounded live discovery plan and summarize selections | HIGH |
| 36 | `scripts/preview_elsevier_api_smoke_test.py` | `scripts/access/preview_elsevier_api_smoke_test.py` | Perform a live Elsevier article API probe | HIGH |
| 37 | `scripts/preview_mechanism_records.py` | `scripts/labels/preview_mechanism_records.py` | Build transient mechanism-record previews from PDF | MEDIUM |
| 38 | `scripts/preview_openalex_access_evidence.py` | `scripts/access/preview_openalex_access_evidence.py` | Resolve live OpenAlex evidence for selected access IDs | HIGH |
| 39 | `scripts/preview_openalex_discovery.py` | `scripts/discovery/preview_openalex_discovery.py` | Preview live OpenAlex discovery | HIGH |
| 40 | `scripts/preview_pair_candidates.py` | `scripts/labels/preview_pair_candidates.py` | Preview extracted material-pair candidates | MEDIUM |
| 41 | `scripts/preview_pair_mechanism_aggregation.py` | `scripts/labels/preview_pair_mechanism_aggregation.py` | Preview saved sample/assessment aggregation | MEDIUM |
| 42 | `scripts/preview_pilot_band_extraction.py` | `scripts/electronic/preview_pilot_band_extraction.py` | Preview structured band evidence for fixed pilot pairs | MEDIUM |
| 43 | `scripts/preview_pilot_url_verification.py` | `scripts/access/preview_pilot_url_verification.py` | Probe selected access URLs | HIGH |
| 44 | `scripts/rescreen_pilot_discovery.py` | `scripts/discovery/rescreen_pilot_discovery.py` | Rescreen saved discovery candidates | HIGH |
| 45 | `scripts/review_pilot_discovery.py` | `scripts/discovery/review_pilot_discovery.py` | Summarize saved initial screened discovery | LOW |
| 46 | `scripts/review_pilot_pair_mechanism_labels.py` | `scripts/labels/review_pilot_pair_mechanism_labels.py` | Apply embedded pilot label-review notes | HIGH |
| 47 | `scripts/run_pilot_discovery.py` | `scripts/discovery/run_pilot_discovery.py` | Execute discovery plan, deduplicate, screen, select and save audit artifacts | HIGH |
| 48 | `scripts/run_pilot_openalex_access.py` | `scripts/access/run_pilot_openalex_access.py` | Run live OpenAlex lookups and serialize evidence/call audit | HIGH |
| 49 | `scripts/run_pilot_url_verification.py` | `scripts/access/run_pilot_url_verification.py` | Probe route URLs and serialize verification | HIGH |
| 50 | `scripts/standardize_pilot_material_band_records.py` | `scripts/electronic/standardize_pilot_material_band_records.py` | Standardize band calculations against Cardenas reference | HIGH |

## 7. Per-script dependency and execution ledger

For every entry, **stdout diagnostics are an output in addition to listed files**. Empty file-output lists mean no explicit persistent output observed, not an assertion that imports or network operations are safe. Local writers may create output parents and overwrite existing JSON; demo logging appends. No proposed move authorizes those writes. Exceptions and per-record failures must retain current behavior.

Inputs/outputs below are fully specified paths; brace notation on the historical migration is an explicit finite filename set, not an omitted inventory. PROJECT_ROOT and SCRIPT_ROOT both currently resolve to the verified repository; CWD must be the repository root for documented relative paths.

### 01. add_pilot_arxiv_license_evidence.py

- **Current → proposed:** `scripts/add_pilot_arxiv_license_evidence.py` → `scripts/access/add_pilot_arxiv_license_evidence.py`.
- **Responsibility / reason:** Append the manually verified article-specific arXiv license evidence. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. ACC-000021/CND-000143, arXiv 2111.03139; reject duplicate target evidence; preserve evidence numbering and recorded date. This is recorded human evidence, not a new live license verification.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/openalex_access_evidence.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/access_evidence_with_arxiv_license.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** No third-party dependency beyond the project package observed on the traversed import path. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:312`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/add_pilot_arxiv_license_evidence.py:1
import json
# scripts/add_pilot_arxiv_license_evidence.py:3
from datetime import ( date, )
# scripts/add_pilot_arxiv_license_evidence.py:6
from pathlib import ( Path, )
# scripts/add_pilot_arxiv_license_evidence.py:10
from psk_tmd.common.config import ( PROJECT_ROOT, )
```

Static path/call evidence (selected lines; full body inspected):

```text
11: PROJECT_ROOT,
19: PROJECT_ROOT
29: / "openalex_access_evidence.json"
34: / "access_evidence_with_arxiv_license.json"
78: path.write_text(
306: PROJECT_ROOT
```

### 02. apply_pilot_acquisition_blockers.py

- **Current → proposed:** `scripts/apply_pilot_acquisition_blockers.py` → `scripts/access/apply_pilot_acquisition_blockers.py`.
- **Responsibility / reason:** Assess blockers on acquisition decisions. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Preserve current record ordering, schema fields, identifiers, summary counts and errors.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/acquisition_decisions.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/acquisition_blockers.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/acquisition_blocker_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:313`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:589`, `docs/codex/refactor_audit/02_source_test_dependencies.md:592`, `docs/codex/refactor_audit/02_source_test_dependencies.md:600`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/apply_pilot_acquisition_blockers.py:1
import json
# scripts/apply_pilot_acquisition_blockers.py:3
from pathlib import ( Path, )
# scripts/apply_pilot_acquisition_blockers.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/apply_pilot_acquisition_blockers.py:10
from psk_tmd.corpus.access.acquisition_blockers import ( assess_acquisition_blockers, )
# scripts/apply_pilot_acquisition_blockers.py:13
from psk_tmd.corpus.access.combined_policy import ( CombinedPolicyResolution, )
# scripts/apply_pilot_acquisition_blockers.py:16
from psk_tmd.corpus.access.models import ( AcquisitionRoute, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
25: PROJECT_ROOT
35: / "acquisition_decisions.json"
40: / "acquisition_blockers.json"
45: / "acquisition_blocker_summary.json"
69: path.parent.mkdir(
74: path.write_text(
662: PROJECT_ROOT
668: PROJECT_ROOT
```

### 03. apply_pilot_acquisition_decisions.py

- **Current → proposed:** `scripts/apply_pilot_acquisition_decisions.py` → `scripts/access/apply_pilot_acquisition_decisions.py`.
- **Responsibility / reason:** Resolve acquisition decisions from combined policy. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Preserve current record ordering, schema fields, identifiers, summary counts and errors.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/combined_policy_resolutions.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/acquisition_decisions.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/acquisition_decision_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:314`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:590`, `docs/codex/refactor_audit/02_source_test_dependencies.md:592`, `docs/codex/refactor_audit/02_source_test_dependencies.md:600`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/apply_pilot_acquisition_decisions.py:1
import json
# scripts/apply_pilot_acquisition_decisions.py:3
from pathlib import ( Path, )
# scripts/apply_pilot_acquisition_decisions.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/apply_pilot_acquisition_decisions.py:10
from psk_tmd.corpus.access.acquisition_decision import ( resolve_acquisition_decision, )
# scripts/apply_pilot_acquisition_decisions.py:13
from psk_tmd.corpus.access.combined_policy import ( CombinedPolicyResolution, )
# scripts/apply_pilot_acquisition_decisions.py:16
from psk_tmd.corpus.access.models import ( AcquisitionRoute, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
25: PROJECT_ROOT
35: / "combined_policy_resolutions.json"
40: / "acquisition_decisions.json"
45: / "acquisition_decision_summary.json"
69: path.parent.mkdir(
74: path.write_text(
693: PROJECT_ROOT
699: PROJECT_ROOT
```

### 04. apply_pilot_acquisition_route_proposals.py

- **Current → proposed:** `scripts/apply_pilot_acquisition_route_proposals.py` → `scripts/access/apply_pilot_acquisition_route_proposals.py`.
- **Responsibility / reason:** Propose access routes from classified locations. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Preserve current record ordering, schema fields, identifiers, summary counts and errors.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/openalex_location_classifications.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/acquisition_route_proposals.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/acquisition_route_proposal_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:315`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:599`, `docs/codex/refactor_audit/02_source_test_dependencies.md:609`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/apply_pilot_acquisition_route_proposals.py:1
import json
# scripts/apply_pilot_acquisition_route_proposals.py:3
from pathlib import ( Path, )
# scripts/apply_pilot_acquisition_route_proposals.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/apply_pilot_acquisition_route_proposals.py:10
from psk_tmd.corpus.access.location import ( AccessLocationClassification, AccessLocationType, )
# scripts/apply_pilot_acquisition_route_proposals.py:14
from psk_tmd.corpus.access.route_proposal import ( propose_acquisition_route, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
23: PROJECT_ROOT
29: / "openalex_location_classifications.json"
33: PROJECT_ROOT
43: / "acquisition_route_proposals.json"
48: / "acquisition_route_proposal_summary.json"
72: path.parent.mkdir(
77: path.write_text(
385: PROJECT_ROOT
391: PROJECT_ROOT
```

### 05. apply_pilot_association_qc.py

- **Current → proposed:** `scripts/apply_pilot_association_qc.py` → `scripts/discovery/apply_pilot_association_qc.py`.
- **Responsibility / reason:** Apply title-association QC. Keep provider discovery and its query/screen/QC stages together.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Frozen screening decision outputs.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/discovery/pilot_v0_1/screened_discovery_candidates_rescreened.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/discovery/pilot_v0_1/screened_discovery_candidates_association_qc.json`; `PROJECT_ROOT/data/interim/corpus/discovery/pilot_v0_1/association_qc_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:316`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:615`, `docs/codex/refactor_audit/02_source_test_dependencies.md:621`, `docs/codex/refactor_audit/02_source_test_dependencies.md:625`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/apply_pilot_association_qc.py:1
import json
# scripts/apply_pilot_association_qc.py:3
from pathlib import ( Path, )
# scripts/apply_pilot_association_qc.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/apply_pilot_association_qc.py:10
from psk_tmd.corpus.discovery.association import ( detect_title_association, resolve_association_status, )
# scripts/apply_pilot_association_qc.py:14
from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )
# scripts/apply_pilot_association_qc.py:17
from psk_tmd.corpus.discovery.screening import ( DiscoveryScreeningResult, DiscoveryScreeningStatus, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
27: PROJECT_ROOT
37: / "screened_discovery_candidates_rescreened.json"
42: / "screened_discovery_candidates_association_qc.json"
47: / "association_qc_summary.json"
71: path.write_text(
598: PROJECT_ROOT
604: PROJECT_ROOT
```

### 06. apply_pilot_combined_policy_resolution.py

- **Current → proposed:** `scripts/apply_pilot_combined_policy_resolution.py` → `scripts/access/apply_pilot_combined_policy_resolution.py`.
- **Responsibility / reason:** Combine provider, article-license and provider-policy evidence. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Preserve current record ordering, schema fields, identifiers, summary counts and errors.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/provider_identifications.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/license_policy_assessments.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/provider_policy_evidence.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/combined_policy_resolutions.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/combined_policy_resolution_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:317`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:592`, `docs/codex/refactor_audit/02_source_test_dependencies.md:605`, `docs/codex/refactor_audit/02_source_test_dependencies.md:606`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/apply_pilot_combined_policy_resolution.py:1
import json
# scripts/apply_pilot_combined_policy_resolution.py:3
from pathlib import ( Path, )
# scripts/apply_pilot_combined_policy_resolution.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/apply_pilot_combined_policy_resolution.py:10
from psk_tmd.corpus.access.combined_policy import ( build_combined_policy_resolution, )
# scripts/apply_pilot_combined_policy_resolution.py:13
from psk_tmd.corpus.access.policy import ( TDMPolicyAssessment, )
# scripts/apply_pilot_combined_policy_resolution.py:16
from psk_tmd.corpus.access.policy_evidence import ( PolicyEvidenceRecord, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
25: PROJECT_ROOT
35: / "provider_identifications.json"
40: / "license_policy_assessments.json"
45: / "provider_policy_evidence.json"
50: / "combined_policy_resolutions.json"
55: / "combined_policy_resolution_summary.json"
79: path.parent.mkdir(
84: path.write_text(
708: PROJECT_ROOT
714: PROJECT_ROOT
```

### 07. apply_pilot_elsevier_api_requests.py

- **Current → proposed:** `scripts/apply_pilot_elsevier_api_requests.py` → `scripts/access/apply_pilot_elsevier_api_requests.py`.
- **Responsibility / reason:** Build Elsevier request specifications without sending requests. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Specification/header names are not credential values. This builder does not perform the live API smoke test.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/route_refinements.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/elsevier_api_requests.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/elsevier_api_request_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:318`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:595`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/apply_pilot_elsevier_api_requests.py:1
import json
# scripts/apply_pilot_elsevier_api_requests.py:3
from pathlib import ( Path, )
# scripts/apply_pilot_elsevier_api_requests.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/apply_pilot_elsevier_api_requests.py:10
from psk_tmd.corpus.access.elsevier_api import ( build_elsevier_article_api_request, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
19: PROJECT_ROOT
29: / "route_refinements.json"
34: / "elsevier_api_requests.json"
39: / "elsevier_api_request_summary.json"
63: path.parent.mkdir(
68: path.write_text(
407: PROJECT_ROOT
413: PROJECT_ROOT
```

### 08. apply_pilot_license_policy.py

- **Current → proposed:** `scripts/apply_pilot_license_policy.py` → `scripts/access/apply_pilot_license_policy.py`.
- **Responsibility / reason:** Build article-license policy assessments. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Preserve current record ordering, schema fields, identifiers, summary counts and errors.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/access_evidence_with_arxiv_license.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/license_policy_assessments.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/license_policy_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:319`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:596`, `docs/codex/refactor_audit/02_source_test_dependencies.md:597`, `docs/codex/refactor_audit/02_source_test_dependencies.md:598`, `docs/codex/refactor_audit/02_source_test_dependencies.md:600`, `docs/codex/refactor_audit/02_source_test_dependencies.md:606`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/apply_pilot_license_policy.py:1
import json
# scripts/apply_pilot_license_policy.py:3
from pathlib import ( Path, )
# scripts/apply_pilot_license_policy.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/apply_pilot_license_policy.py:10
from psk_tmd.corpus.access.evidence import ( AccessEvidenceRecord, AccessEvidenceType, )
# scripts/apply_pilot_license_policy.py:14
from psk_tmd.corpus.access.license import ( normalize_license, )
# scripts/apply_pilot_license_policy.py:17
from psk_tmd.corpus.access.license_policy import ( build_license_policy_assessment, )
# scripts/apply_pilot_license_policy.py:20
from psk_tmd.corpus.access.models import ( TDMStatus, )
# scripts/apply_pilot_license_policy.py:23
from psk_tmd.corpus.access.policy import ( AIUseStatus, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
32: PROJECT_ROOT
38: / "access_evidence_with_arxiv_license.json"
42: PROJECT_ROOT
52: / "license_policy_assessments.json"
57: / "license_policy_summary.json"
81: path.parent.mkdir(
86: path.write_text(
657: PROJECT_ROOT
663: PROJECT_ROOT
```

### 09. apply_pilot_oa_acquisition_eligibility.py

- **Current → proposed:** `scripts/apply_pilot_oa_acquisition_eligibility.py` → `scripts/access/apply_pilot_oa_acquisition_eligibility.py`.
- **Responsibility / reason:** Resolve OA eligibility separately from retrieval. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Preserve record intersections, optional verification handling, and automated/manual-review distinctions; does not download articles.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/openalex_location_classifications.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/url_verification_results.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/combined_policy_resolutions.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/route_refinements.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/oa_acquisition_eligibility.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/oa_acquisition_eligibility_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:320`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:601`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/apply_pilot_oa_acquisition_eligibility.py:1
import json
# scripts/apply_pilot_oa_acquisition_eligibility.py:3
from pathlib import ( Path, )
# scripts/apply_pilot_oa_acquisition_eligibility.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/apply_pilot_oa_acquisition_eligibility.py:10
from psk_tmd.corpus.access.oa_eligibility import ( resolve_oa_eligibility, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
19: PROJECT_ROOT
29: / "openalex_location_classifications.json"
34: / "url_verification_results.json"
39: / "combined_policy_resolutions.json"
44: / "route_refinements.json"
49: / "oa_acquisition_eligibility.json"
54: / "oa_acquisition_eligibility_summary.json"
78: path.parent.mkdir(
83: path.write_text(
469: PROJECT_ROOT
475: PROJECT_ROOT
```

### 10. apply_pilot_openalex_location_classification.py

- **Current → proposed:** `scripts/apply_pilot_openalex_location_classification.py` → `scripts/access/apply_pilot_openalex_location_classification.py`.
- **Responsibility / reason:** Classify candidate access locations. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Preserve current record ordering, schema fields, identifiers, summary counts and errors.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/openalex_access_review_queue.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/openalex_location_classifications.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/openalex_location_classification_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:321`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:599`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/apply_pilot_openalex_location_classification.py:1
import json
# scripts/apply_pilot_openalex_location_classification.py:3
from pathlib import ( Path, )
# scripts/apply_pilot_openalex_location_classification.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/apply_pilot_openalex_location_classification.py:10
from psk_tmd.corpus.access.location import ( AccessLocationType, classify_access_location, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
20: PROJECT_ROOT
26: / "openalex_access_review_queue.json"
30: PROJECT_ROOT
40: / "openalex_location_classifications.json"
45: / "openalex_location_classification_summary.json"
69: path.parent.mkdir(
74: path.write_text(
359: PROJECT_ROOT
365: PROJECT_ROOT
```

### 11. apply_pilot_openalex_resolution.py

- **Current → proposed:** `scripts/apply_pilot_openalex_resolution.py` → `scripts/access/apply_pilot_openalex_resolution.py`.
- **Responsibility / reason:** Resolve original OpenAlex evidence against access records. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Uses original evidence file, not augmented arXiv-license evidence; do not silently redirect.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/initial_access_records.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/openalex_access_evidence.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/openalex_access_resolutions.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/openalex_access_review_queue.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/openalex_resolution_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:322`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:596`, `docs/codex/refactor_audit/02_source_test_dependencies.md:600`, `docs/codex/refactor_audit/02_source_test_dependencies.md:602`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/apply_pilot_openalex_resolution.py:1
import json
# scripts/apply_pilot_openalex_resolution.py:3
from pathlib import ( Path, )
# scripts/apply_pilot_openalex_resolution.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/apply_pilot_openalex_resolution.py:10
from psk_tmd.corpus.access.evidence import ( AccessEvidenceRecord, )
# scripts/apply_pilot_openalex_resolution.py:13
from psk_tmd.corpus.access.models import ( AccessRecord, AccessStatus, )
# scripts/apply_pilot_openalex_resolution.py:17
from psk_tmd.corpus.access.openalex_resolution import ( propose_openalex_resolution, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
26: PROJECT_ROOT
32: / "initial_access_records.json"
36: PROJECT_ROOT
42: / "openalex_access_evidence.json"
46: PROJECT_ROOT
56: / "openalex_access_resolutions.json"
61: / "openalex_access_review_queue.json"
66: / "openalex_resolution_summary.json"
90: path.parent.mkdir(
95: path.write_text(
687: PROJECT_ROOT
693: PROJECT_ROOT
699: PROJECT_ROOT
```

### 12. apply_pilot_provider_identification.py

- **Current → proposed:** `scripts/apply_pilot_provider_identification.py` → `scripts/access/apply_pilot_provider_identification.py`.
- **Responsibility / reason:** Identify provider from route and verification results. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Preserve current record ordering, schema fields, identifiers, summary counts and errors.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/acquisition_route_proposals.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/url_verification_results.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/provider_identifications.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/provider_identification_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:323`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:607`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/apply_pilot_provider_identification.py:1
import json
# scripts/apply_pilot_provider_identification.py:3
from pathlib import ( Path, )
# scripts/apply_pilot_provider_identification.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/apply_pilot_provider_identification.py:10
from psk_tmd.corpus.access.provider import ( identify_provider, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
19: PROJECT_ROOT
29: / "acquisition_route_proposals.json"
34: / "url_verification_results.json"
39: / "provider_identifications.json"
44: / "provider_identification_summary.json"
68: path.parent.mkdir(
73: path.write_text(
663: PROJECT_ROOT
669: PROJECT_ROOT
```

### 13. apply_pilot_route_refinement.py

- **Current → proposed:** `scripts/apply_pilot_route_refinement.py` → `scripts/access/apply_pilot_route_refinement.py`.
- **Responsibility / reason:** Refine access routes using provider identity. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Preserve current record ordering, schema fields, identifiers, summary counts and errors.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/acquisition_decisions.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/provider_identifications.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/route_refinements.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/route_refinement_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:324`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:600`, `docs/codex/refactor_audit/02_source_test_dependencies.md:610`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/apply_pilot_route_refinement.py:1
import json
# scripts/apply_pilot_route_refinement.py:3
from pathlib import ( Path, )
# scripts/apply_pilot_route_refinement.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/apply_pilot_route_refinement.py:10
from psk_tmd.corpus.access.models import ( AcquisitionRoute, )
# scripts/apply_pilot_route_refinement.py:13
from psk_tmd.corpus.access.route_refinement import ( refine_acquisition_route, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
22: PROJECT_ROOT
32: / "acquisition_decisions.json"
37: / "provider_identifications.json"
42: / "route_refinements.json"
47: / "route_refinement_summary.json"
71: path.parent.mkdir(
76: path.write_text(
594: PROJECT_ROOT
600: PROJECT_ROOT
```

### 14. build_cardenas_electronegativity_reference.py

- **Current → proposed:** `scripts/build_cardenas_electronegativity_reference.py` → `scripts/references/build_cardenas_electronegativity_reference.py`.
- **Responsibility / reason:** Serialize embedded Cardenas reference. Separate reference acquisition/construction/QC from material-band orchestration.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Preserve current record ordering, schema fields, identifiers, summary counts and errors.
- **Input paths:** No input file; embedded configuration/reference/query data or environment as specified.
- **Output paths / side effects:** `CWD/data/external/electronegativity/cardenas2016_absolute_electronegativity.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** CWD/CLI-relative paths as listed; preserve repository-root launch convention.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.cardenas_reference` → `psk_tmd.corpus.electronic.cardenas_reference` (current line 5)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:325`, `docs/codex/refactor_audit/02_source_test_dependencies.md:121`, `docs/codex/refactor_audit/02_source_test_dependencies.md:568`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2024`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/build_cardenas_electronegativity_reference.py:1
import json
# scripts/build_cardenas_electronegativity_reference.py:3
from pathlib import Path
# scripts/build_cardenas_electronegativity_reference.py:5
from psk_tmd.corpus.cardenas_reference import ( CARDENAS_METHOD, CARDENAS_SOURCE_NAME, CARDENAS_SOURCE_REFERENCE, build_cardenas_reference, )
```

Static path/call evidence (selected lines; full body inspected):

```text
50: output_path.parent.mkdir(
55: with output_path.open(
76: "data/external/"
79: "electronegativity.json"
```

### 15. build_pair_mechanism_labels.py

- **Current → proposed:** `scripts/build_pair_mechanism_labels.py` → `scripts/labels/build_pair_mechanism_labels.py`.
- **Responsibility / reason:** Aggregate supplied sample/assessment records into pair labels. Group by label/candidate review responsibility, even where document/extraction imports cross source groups.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. All three options required; relative CLI paths use CWD. Reject unresolved sample IDs; no automatic detailed-mechanism to ML-class mapping.
- **Input paths:** `CLI --samples PATH`; `CLI --assessments PATH`
- **Output paths / side effects:** `CLI --output PATH`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** CWD/CLI-relative paths as listed; preserve repository-root launch convention.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.mechanism_aggregation` → `psk_tmd.corpus.labels.mechanism_aggregation` (current line 13)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:326`, `docs/codex/refactor_audit/02_source_test_dependencies.md:557`, `docs/codex/refactor_audit/02_source_test_dependencies.md:567`, `docs/codex/refactor_audit/02_source_test_dependencies.md:578`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2030`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/build_pair_mechanism_labels.py:1
import argparse
# scripts/build_pair_mechanism_labels.py:2
import json
# scripts/build_pair_mechanism_labels.py:4
from pathlib import Path
# scripts/build_pair_mechanism_labels.py:6
from psk_tmd.common.models import ( ExperimentalSample, MechanismAssessment, )
# scripts/build_pair_mechanism_labels.py:10
from psk_tmd.corpus.builders import ( build_pair_mechanism_label, )
# scripts/build_pair_mechanism_labels.py:13
from psk_tmd.corpus.mechanism_aggregation import ( aggregate_mechanisms_by_pair, )
```

Static path/call evidence (selected lines; full body inspected):

```text
24: with path.open(
89: path.parent.mkdir(
94: with path.open(
122: parser.add_argument(
131: parser.add_argument(
141: parser.add_argument(
```

### 16. build_pilot_initial_access_records.py

- **Current → proposed:** `scripts/build_pilot_initial_access_records.py` → `scripts/access/build_pilot_initial_access_records.py`.
- **Responsibility / reason:** Create access records from actionable screened candidates. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Preserve PASS/REVIEW inclusion and deterministic identifiers.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/discovery/pilot_v0_1/screened_discovery_candidates_association_qc.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/initial_access_records.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/initial_access_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:327`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:591`, `docs/codex/refactor_audit/02_source_test_dependencies.md:616`, `docs/codex/refactor_audit/02_source_test_dependencies.md:621`, `docs/codex/refactor_audit/02_source_test_dependencies.md:625`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/build_pilot_initial_access_records.py:1
import json
# scripts/build_pilot_initial_access_records.py:3
from pathlib import ( Path, )
# scripts/build_pilot_initial_access_records.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/build_pilot_initial_access_records.py:10
from psk_tmd.corpus.access.builders import ( build_initial_access_records, )
# scripts/build_pilot_initial_access_records.py:13
from psk_tmd.corpus.discovery.candidates import ( DiscoveryCandidate, DiscoverySourceRank, )
# scripts/build_pilot_initial_access_records.py:17
from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )
# scripts/build_pilot_initial_access_records.py:20
from psk_tmd.corpus.discovery.screening import ( DiscoveryScreeningResult, DiscoveryScreeningStatus, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
30: PROJECT_ROOT
36: / "screened_discovery_candidates_association_qc.json"
40: PROJECT_ROOT
50: / "initial_access_records.json"
55: / "initial_access_summary.json"
79: path.parent.mkdir(
84: path.write_text(
508: PROJECT_ROOT
514: PROJECT_ROOT
```

### 17. build_pilot_material_band_records.py

- **Current → proposed:** `scripts/build_pilot_material_band_records.py` → `scripts/electronic/build_pilot_material_band_records.py`.
- **Responsibility / reason:** Extract pilot PDF evidence and construct per-material band records. Keep pilot band evidence and electronic calculations together.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Embedded PairRecord/formulas/PDF association; expected eight records. Preserve role, evidence and assignment heuristics.
- **Input paths:** `PROJECT_ROOT/data/raw/literature/2019.Mao.pdf`; `PROJECT_ROOT/data/raw/literature/2020.Jiang.pdf`; `PROJECT_ROOT/data/raw/literature/2022.Rashki.pdf`; `PROJECT_ROOT/data/raw/literature/2023.Qin.pdf`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/pilot_v0_3/material_band_records.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic`, `pymupdf` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.band_structured_extraction` → `psk_tmd.corpus.electronic.band_structured_extraction` (current line 13); `psk_tmd.corpus.material_band_record_builder` → `psk_tmd.corpus.electronic.material_band_record_builder` (current line 16); `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` (current line 19)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:328`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:557`, `docs/codex/refactor_audit/02_source_test_dependencies.md:566`, `docs/codex/refactor_audit/02_source_test_dependencies.md:577`, `docs/codex/refactor_audit/02_source_test_dependencies.md:584`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2039`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/build_pilot_material_band_records.py:1
import json
# scripts/build_pilot_material_band_records.py:3
from dataclasses import dataclass
# scripts/build_pilot_material_band_records.py:4
from pathlib import Path
# scripts/build_pilot_material_band_records.py:6
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/build_pilot_material_band_records.py:9
from psk_tmd.common.models import ( MaterialBandRecord, PairRecord, )
# scripts/build_pilot_material_band_records.py:13
from psk_tmd.corpus.band_structured_extraction import ( extract_structured_band_values, )
# scripts/build_pilot_material_band_records.py:16
from psk_tmd.corpus.material_band_record_builder import ( build_pair_material_band_records, )
# scripts/build_pilot_material_band_records.py:19
from psk_tmd.corpus.pdf_text import ( extract_pdf_text, )
```

Static path/call evidence (selected lines; full body inspected):

```text
7: PROJECT_ROOT,
52: PROJECT_ROOT
56: / "2019.Mao.pdf"
70: PROJECT_ROOT
74: / "2020.Jiang.pdf"
88: PROJECT_ROOT
92: / "2022.Rashki.pdf"
106: PROJECT_ROOT
110: / "2023.Qin.pdf"
127: PROJECT_ROOT
132: / "material_band_records.json"
297: OUTPUT_PATH.parent.mkdir(
309: OUTPUT_PATH.write_text(
```

### 18. build_pilot_pair_band_alignments.py

- **Current → proposed:** `scripts/build_pilot_pair_band_alignments.py` → `scripts/electronic/build_pilot_pair_band_alignments.py`.
- **Responsibility / reason:** Construct curated eligible pair-band alignments. Keep pilot band evidence and electronic calculations together.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Embedded PAIR-0001..0004; type-I pair excluded from eligible offsets; expected three eligible records. Do not infer fresh ML classes.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/pilot_v0_3/material_band_records_standardized.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/pilot_v0_3/pair_band_alignments.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.pair_band_alignment` → `psk_tmd.corpus.electronic.pair_band_alignment` (current line 17)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:329`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:553`, `docs/codex/refactor_audit/02_source_test_dependencies.md:557`, `docs/codex/refactor_audit/02_source_test_dependencies.md:580`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2050`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/build_pilot_pair_band_alignments.py:1
import json
# scripts/build_pilot_pair_band_alignments.py:3
from dataclasses import dataclass
# scripts/build_pilot_pair_band_alignments.py:4
from pathlib import Path
# scripts/build_pilot_pair_band_alignments.py:6
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/build_pilot_pair_band_alignments.py:9
from psk_tmd.common.constants import ( ChargeTransferClass, ManualReviewStatus, )
# scripts/build_pilot_pair_band_alignments.py:13
from psk_tmd.common.models import ( MaterialBandRecord, PairBandAlignmentRecord, )
# scripts/build_pilot_pair_band_alignments.py:17
from psk_tmd.corpus.pair_band_alignment import ( build_pair_band_alignment, is_band_offset_eligible, )
```

Static path/call evidence (selected lines; full body inspected):

```text
7: PROJECT_ROOT,
27: PROJECT_ROOT
32: / "material_band_records_standardized.json"
40: PROJECT_ROOT
45: / "pair_band_alignments.json"
359: OUTPUT_PATH.write_text(
```

### 19. build_pilot_provider_policy_evidence.py

- **Current → proposed:** `scripts/build_pilot_provider_policy_evidence.py` → `scripts/access/build_pilot_provider_policy_evidence.py`.
- **Responsibility / reason:** Serialize embedded reviewed provider-policy evidence. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Embedded dated decisions are not current online policy verification; preserve conditional arXiv access.
- **Input paths:** No input file; embedded configuration/reference/query data or environment as specified.
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/provider_policy_evidence.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/provider_policy_evidence_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:330`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:605`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/build_pilot_provider_policy_evidence.py:1
import json
# scripts/build_pilot_provider_policy_evidence.py:3
from datetime import ( date, )
# scripts/build_pilot_provider_policy_evidence.py:6
from pathlib import ( Path, )
# scripts/build_pilot_provider_policy_evidence.py:10
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/build_pilot_provider_policy_evidence.py:13
from psk_tmd.corpus.access.policy_evidence import ( PolicyDecision, PolicyEvidenceRecord, PolicyProviderType, PolicyScope, )
```

Static path/call evidence (selected lines; full body inspected):

```text
11: PROJECT_ROOT,
25: PROJECT_ROOT
35: / "provider_policy_evidence.json"
40: / "provider_policy_evidence_summary.json"
503: path.parent.mkdir(
508: path.write_text(
734: PROJECT_ROOT
740: PROJECT_ROOT
```

### 20. check_elsevier_api_readiness.py

- **Current → proposed:** `scripts/check_elsevier_api_readiness.py` → `scripts/access/check_elsevier_api_readiness.py`.
- **Responsibility / reason:** Check local API-key readiness without a network request. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LOCAL CREDENTIAL READ — RESTRICTED; HIGH. Credential module loads .env at import; execution reads local credential state. No secret contents were inspected in this audit.
- **Input paths:** No input file; embedded configuration/reference/query data or environment as specified.
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Embedded inputs/stdout only; no file-root calculation.
- **Network / credentials:** No request; local credential readiness inspection and transitive dotenv load. Credential execution restricted.
- **External dependencies:** `dotenv`, `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:331`, `docs/codex/refactor_audit/02_source_test_dependencies.md:593`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/check_elsevier_api_readiness.py:1
from psk_tmd.corpus.access.credentials import ( check_elsevier_api_key, )
```

Static path/call evidence (selected lines; full body inspected):

```text
No explicit file path, filesystem writer or network call in this entrypoint; see imports and behavior above.
```

### 21. check_setup.py

- **Current → proposed:** `scripts/check_setup.py` → `scripts/check_setup.py`.
- **Responsibility / reason:** Print interpreter and package-location setup diagnostics. Retain stable setup/historical entrypoint and root assumptions.
- **Execution / risk:** LOCAL READ/STDOUT — NOT EXECUTED; LOW. TOP-LEVEL print statements, no main guard. Stay root to preserve setup invocation.
- **Input paths:** No input file; embedded configuration/reference/query data or environment as specified.
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Embedded inputs/stdout only; no file-root calculation.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** No third-party dependency beyond the project package observed on the traversed import path. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:332`, `docs/codex/refactor_audit/02_source_test_dependencies.md:550`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Retain current file path; no entrypoint update proposed.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/check_setup.py:1
import sys
# scripts/check_setup.py:3
import psk_tmd
```

Static path/call evidence (selected lines; full body inspected):

```text
No explicit file path, filesystem writer or network call in this entrypoint; see imports and behavior above.
```

### 22. compare_electronegativity_references.py

- **Current → proposed:** `scripts/compare_electronegativity_references.py` → `scripts/references/compare_electronegativity_references.py`.
- **Responsibility / reason:** Compare Cardenas and PubChem references with QC threshold. Separate reference acquisition/construction/QC from material-band orchestration.
- **Execution / risk:** LOCAL READ/STDOUT — NOT EXECUTED; MEDIUM. QC threshold 0.25; preserve units and source identity.
- **Input paths:** `CWD/data/external/electronegativity/cardenas2016_absolute_electronegativity.json`; `CWD/data/external/electronegativity/pubchem_absolute_electronegativity.json`
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** CWD/CLI-relative paths as listed; preserve repository-root launch convention.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.electronegativity_qc` → `psk_tmd.corpus.electronic.electronegativity_qc` (current line 3)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:333`, `docs/codex/refactor_audit/02_source_test_dependencies.md:121`, `docs/codex/refactor_audit/02_source_test_dependencies.md:573`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2060`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/compare_electronegativity_references.py:1
from pathlib import Path
# scripts/compare_electronegativity_references.py:3
from psk_tmd.corpus.electronegativity_qc import ( compare_electronegativity_references, get_flagged_comparisons, load_electronegativity_reference, )
```

Static path/call evidence (selected lines; full body inspected):

```text
14: "data/external/"
17: "electronegativity.json"
21: "data/external/"
24: "electronegativity.json"
```

### 23. demo_logging.py

- **Current → proposed:** `scripts/demo_logging.py` → `scripts/development/demo_logging.py`.
- **Responsibility / reason:** Demonstrate project-wide logging. Place the logging demonstration with development utilities.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. TOP-LEVEL execution configures logging, creates parent directory and opens/appends log; emits messages; force=True changes root logging handlers. Do not import for audit.
- **Input paths:** No input file; embedded configuration/reference/query data or environment as specified.
- **Output paths / side effects:** `CWD/results/logs/demo.log`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** CWD/CLI-relative paths as listed; preserve repository-root launch convention.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** No third-party dependency beyond the project package observed on the traversed import path. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:334`, `docs/codex/refactor_audit/02_source_test_dependencies.md:556`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/demo_logging.py:1
import logging
# scripts/demo_logging.py:3
from psk_tmd.common.logging_utils import setup_logging
```

Static path/call evidence (selected lines; full body inspected):

```text
6: # setup_logging()
7: setup_logging(
8: log_file="results/logs/demo.log"
```

### 24. fetch_pubchem_electronegativity_reference.py

- **Current → proposed:** `scripts/fetch_pubchem_electronegativity_reference.py` → `scripts/references/fetch_pubchem_electronegativity_reference.py`.
- **Responsibility / reason:** Fetch PubChem periodic table and build reference. Separate reference acquisition/construction/QC from material-band orchestration.
- **Execution / risk:** LIVE NETWORK — RESTRICTED; HIGH. Live urllib request, timeout 30; retrieval date varies. Local build_output_payload remains defined but main uses imported build_electronegativity_reference_payload; do not remove as cleanup.
- **Input paths:** `https://pubchem.ncbi.nlm.nih.gov/rest/pug/periodictable/JSON`
- **Output paths / side effects:** `CWD/data/external/electronegativity/pubchem_absolute_electronegativity.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** CWD/CLI-relative paths as listed; preserve repository-root launch convention.
- **Network / credentials:** Live request(s); no secret lookup coded by this script. Provider availability/authentication cannot be established offline. Explicit scoped approval required.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.electronegativity` → `psk_tmd.corpus.electronic.electronegativity` (current line 7)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:335`, `docs/codex/refactor_audit/02_source_test_dependencies.md:121`, `docs/codex/refactor_audit/02_source_test_dependencies.md:574`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2065`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/fetch_pubchem_electronegativity_reference.py:1
import json
# scripts/fetch_pubchem_electronegativity_reference.py:3
from datetime import date
# scripts/fetch_pubchem_electronegativity_reference.py:4
from pathlib import Path
# scripts/fetch_pubchem_electronegativity_reference.py:5
from urllib.request import urlopen
# scripts/fetch_pubchem_electronegativity_reference.py:7
from psk_tmd.corpus.electronegativity import ( build_electronegativity_reference_payload, parse_pubchem_periodic_table, )
```

Static path/call evidence (selected lines; full body inspected):

```text
25: with urlopen(
94: output_path.parent.mkdir(
99: with output_path.open(
120: "data/external/"
123: "electronegativity.json"
```

### 25. inspect_mechanism_extraction.py

- **Current → proposed:** `scripts/inspect_mechanism_extraction.py` → `scripts/labels/inspect_mechanism_extraction.py`.
- **Responsibility / reason:** Inspect PDF mechanism extraction. Group by label/candidate review responsibility, even where document/extraction imports cross source groups.
- **Execution / risk:** LOCAL READ/STDOUT — NOT EXECUTED; MEDIUM. Relative PDF path uses CWD; prints claims/evidence.
- **Input paths:** `CLI positional pdf_path`
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** CWD/CLI-relative paths as listed; preserve repository-root launch convention.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic`, `pymupdf` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.extraction` → `psk_tmd.corpus.extraction.mechanism` (current line 5); `psk_tmd.corpus.passages` → `psk_tmd.corpus.extraction.passages` (current line 8); `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` (current line 11)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:336`, `docs/codex/refactor_audit/02_source_test_dependencies.md:575`, `docs/codex/refactor_audit/02_source_test_dependencies.md:583`, `docs/codex/refactor_audit/02_source_test_dependencies.md:584`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2073`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/inspect_mechanism_extraction.py:1
import argparse
# scripts/inspect_mechanism_extraction.py:3
from pathlib import Path
# scripts/inspect_mechanism_extraction.py:5
from psk_tmd.corpus.extraction import ( extract_mechanism_candidates, )
# scripts/inspect_mechanism_extraction.py:8
from psk_tmd.corpus.passages import ( select_relevant_passages, )
# scripts/inspect_mechanism_extraction.py:11
from psk_tmd.corpus.pdf_text import ( extract_pdf_text, )
```

Static path/call evidence (selected lines; full body inspected):

```text
245: parser.add_argument(
```

### 26. inspect_pilot_band_text.py

- **Current → proposed:** `scripts/inspect_pilot_band_text.py` → `scripts/electronic/inspect_pilot_band_text.py`.
- **Responsibility / reason:** Print selected band-related pilot PDF text. Keep pilot band evidence and electronic calculations together.
- **Execution / risk:** LOCAL READ/STDOUT — NOT EXECUTED; MEDIUM. First 80 relevant lines per paper; stdout encoding reconfigured. Output can contain article text; not suitable for unrestricted logs.
- **Input paths:** `PROJECT_ROOT/data/raw/literature/2019.Mao.pdf`; `PROJECT_ROOT/data/raw/literature/2020.Jiang.pdf`; `PROJECT_ROOT/data/raw/literature/2022.Rashki.pdf`; `PROJECT_ROOT/data/raw/literature/2023.Qin.pdf`
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pymupdf`, `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` (current line 9)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:337`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:584`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2081`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/inspect_pilot_band_text.py:1
import sys
# scripts/inspect_pilot_band_text.py:2
import re
# scripts/inspect_pilot_band_text.py:4
from pathlib import Path
# scripts/inspect_pilot_band_text.py:6
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/inspect_pilot_band_text.py:9
from psk_tmd.corpus.pdf_text import ( extract_pdf_text, )
```

Static path/call evidence (selected lines; full body inspected):

```text
7: PROJECT_ROOT,
20: PROJECT_ROOT
24: / "2019.Mao.pdf",
28: PROJECT_ROOT
32: / "2020.Jiang.pdf",
36: PROJECT_ROOT
40: / "2022.Rashki.pdf",
44: PROJECT_ROOT
48: / "2023.Qin.pdf",
```

### 27. inspect_pilot_passages.py

- **Current → proposed:** `scripts/inspect_pilot_passages.py` → `scripts/labels/inspect_pilot_passages.py`.
- **Responsibility / reason:** Compare selected PDF passages with curated pilot evidence. Group by label/candidate review responsibility, even where document/extraction imports cross source groups.
- **Execution / risk:** LOCAL READ/STDOUT — NOT EXECUTED; MEDIUM. --paper-id required; --pilot-dir defaults to CWD/data/processed/corpus/pilot.
- **Input paths:** `CLI positional pdf_path`; `CLI --pilot-dir/samples.json`; `CLI --pilot-dir/mechanism_assessments.json`; `CLI --pilot-dir/mechanism_evidence.json`
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** CWD/CLI-relative paths as listed; preserve repository-root launch convention.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic`, `pymupdf` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.passages` → `psk_tmd.corpus.extraction.passages` (current line 8); `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` (current line 13)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:338`, `docs/codex/refactor_audit/02_source_test_dependencies.md:122`, `docs/codex/refactor_audit/02_source_test_dependencies.md:583`, `docs/codex/refactor_audit/02_source_test_dependencies.md:584`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2089`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/inspect_pilot_passages.py:1
import re
# scripts/inspect_pilot_passages.py:2
import argparse
# scripts/inspect_pilot_passages.py:3
import json
# scripts/inspect_pilot_passages.py:5
from collections import Counter
# scripts/inspect_pilot_passages.py:6
from pathlib import Path
# scripts/inspect_pilot_passages.py:8
from psk_tmd.corpus.passages import ( PassageCategory, RelevantPassage, select_relevant_passages, )
# scripts/inspect_pilot_passages.py:13
from psk_tmd.corpus.pdf_text import extract_pdf_text
```

Static path/call evidence (selected lines; full body inspected):

```text
27: with path.open(
51: pilot_dir / "samples.json"
56: / "mechanism_assessments.json"
81: / "mechanism_evidence.json"
463: parser.add_argument(
469: parser.add_argument(
478: parser.add_argument(
482: "data/processed/corpus/pilot"
```

### 28. inspect_pilot_v0_2.py

- **Current → proposed:** `scripts/inspect_pilot_v0_2.py` → `scripts/inspect_pilot_v0_2.py`.
- **Responsibility / reason:** Validate and inspect historical pilot tables. Retain stable setup/historical entrypoint and root assumptions.
- **Execution / risk:** LOCAL READ/STDOUT — NOT EXECUTED; LOW. Own PROJECT_ROOT = __file__.parents[1]; stay root. Prints curated record detail; not executed.
- **Input paths:** `SCRIPT_ROOT/data/processed/corpus/pilot/papers.json`; `SCRIPT_ROOT/data/processed/corpus/pilot/sample_series.json`; `SCRIPT_ROOT/data/processed/corpus/pilot/samples.json`; `SCRIPT_ROOT/data/processed/corpus/pilot/synthesis_records.json`; `SCRIPT_ROOT/data/processed/corpus/pilot/mechanism_assessments.json`; `SCRIPT_ROOT/data/processed/corpus/pilot/mechanism_evidence.json`; `SCRIPT_ROOT/data/processed/corpus/pilot/photocatalytic_tests.json`; `SCRIPT_ROOT/data/processed/corpus/pilot/extraction_records.json`; `SCRIPT_ROOT/data/processed/corpus/pilot/disagreement_records.json`. Registry evidence: `src/psk_tmd/corpus/storage.py:26–35`. The inspector also checks existence of `SCRIPT_ROOT/data/processed/corpus/pilot/synthesis_steps.json` without reading it.
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Own __file__.parents[1]; retained at root.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:339`, `docs/codex/refactor_audit/02_source_test_dependencies.md:586`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Retain current file path; no entrypoint update proposed.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/inspect_pilot_v0_2.py:1
import json
# scripts/inspect_pilot_v0_2.py:3
from pathlib import Path
# scripts/inspect_pilot_v0_2.py:5
from psk_tmd.corpus.storage import ( validate_pilot_directory, validate_pilot_relationships, )
```

Static path/call evidence (selected lines; full body inspected):

```text
14: PROJECT_ROOT = Path(__file__).resolve().parents[1]
17: PROJECT_ROOT
31: with path.open("r", encoding="utf-8") as file:
49: sample_series = load_json("sample_series.json")
50: samples = load_json("samples.json")
51: synthesis = load_json("synthesis_records.json")
52: assessments = load_json("mechanism_assessments.json")
53: evidence = load_json("mechanism_evidence.json")
54: tests = load_json("photocatalytic_tests.json")
55: extractions = load_json("extraction_records.json")
56: disagreements = load_json("disagreement_records.json")
207: obsolete_path = PILOT_DIR / "synthesis_steps.json"
```

### 29. migrate_pilot_v0_1_to_v0_2.py

- **Current → proposed:** `scripts/migrate_pilot_v0_1_to_v0_2.py` → `scripts/migrate_pilot_v0_1_to_v0_2.py`.
- **Responsibility / reason:** Migrate historical pilot schemas with backup. Retain stable setup/historical entrypoint and root assumptions.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; CRITICAL. CRITICAL: refuses existing backup, copies seven inputs, rewrites nine tables, deletes synthesis_steps.json at line 740, validates afterward. Embedded scientific schema migration; stay root, not a smoke test.
- **Input paths:** `SCRIPT_ROOT/data/processed/corpus/pilot/{papers,samples,synthesis_steps,mechanism_assessments,mechanism_evidence,photocatalytic_tests,extraction_records}.json`
- **Output paths / side effects:** `SCRIPT_ROOT/data/interim/corpus/pilot_v0_1_backup/{papers,samples,synthesis_steps,mechanism_assessments,mechanism_evidence,photocatalytic_tests,extraction_records}.json`; `SCRIPT_ROOT/data/processed/corpus/pilot/{papers,sample_series,samples,synthesis_records,mechanism_assessments,mechanism_evidence,photocatalytic_tests,extraction_records,disagreement_records}.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Own __file__.parents[1]; retained at root.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:340`, `docs/codex/refactor_audit/02_source_test_dependencies.md:557`, `docs/codex/refactor_audit/02_source_test_dependencies.md:586`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Retain current file path; no entrypoint update proposed.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/migrate_pilot_v0_1_to_v0_2.py:1
import json
# scripts/migrate_pilot_v0_1_to_v0_2.py:2
import shutil
# scripts/migrate_pilot_v0_1_to_v0_2.py:4
from pathlib import Path
# scripts/migrate_pilot_v0_1_to_v0_2.py:6
from psk_tmd.common.models import ( DisagreementRecord, ExperimentalSample, ExtractionRecord, MechanismAssessment, MechanismEvidence, PaperRecord, PhotocatalyticTest, SampleSeries, SynthesisRecord, )
# scripts/migrate_pilot_v0_1_to_v0_2.py:17
from psk_tmd.corpus.storage import ( validate_pilot_directory, validate_pilot_relationships, )
```

Static path/call evidence (selected lines; full body inspected):

```text
26: PROJECT_ROOT = Path(__file__).resolve().parents[1]
29: PROJECT_ROOT
37: PROJECT_ROOT
51: with path.open("r", encoding="utf-8") as file:
68: with path.open("w", encoding="utf-8") as file:
82: "papers.json",
83: "samples.json",
84: "synthesis_steps.json",
85: "mechanism_assessments.json",
86: "mechanism_evidence.json",
87: "photocatalytic_tests.json",
88: "extraction_records.json",
96: BACKUP_DIR.mkdir(
105: shutil.copy2(
641: papers = load_json("papers.json")
642: samples = load_json("samples.json")
644: "mechanism_assessments.json"
647: "mechanism_evidence.json"
650: "photocatalytic_tests.json"
653: "extraction_records.json"
699: "papers.json",
703: "sample_series.json",
707: "samples.json",
711: "synthesis_records.json",
715: "mechanism_assessments.json",
719: "mechanism_evidence.json",
723: "photocatalytic_tests.json",
727: "extraction_records.json",
731: "disagreement_records.json",
737: / "synthesis_steps.json"
740: old_synthesis_path.unlink()
```

### 30. preview_combined_discovery.py

- **Current → proposed:** `scripts/preview_combined_discovery.py` → `scripts/discovery/preview_combined_discovery.py`.
- **Responsibility / reason:** Query Crossref and OpenAlex, deduplicate and screen. Keep provider discovery and its query/screen/QC stages together.
- **Execution / risk:** LIVE NETWORK — RESTRICTED; HIGH. Live query perovskite MoS2 photocatalysis; limits 10 per provider.
- **Input paths:** No input file; embedded configuration/reference/query data or environment as specified.
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Embedded inputs/stdout only; no file-root calculation.
- **Network / credentials:** Live request(s); no secret lookup coded by this script. Provider availability/authentication cannot be established offline. Explicit scoped approval required.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:341`, `docs/codex/refactor_audit/02_source_test_dependencies.md:617`, `docs/codex/refactor_audit/02_source_test_dependencies.md:618`, `docs/codex/refactor_audit/02_source_test_dependencies.md:622`, `docs/codex/refactor_audit/02_source_test_dependencies.md:625`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/preview_combined_discovery.py:1
from psk_tmd.corpus.discovery.crossref import ( discover_crossref_records, )
# scripts/preview_combined_discovery.py:4
from psk_tmd.corpus.discovery.deduplication import ( deduplicate_discovery_records, )
# scripts/preview_combined_discovery.py:7
from psk_tmd.corpus.discovery.openalex import ( discover_openalex_records, )
# scripts/preview_combined_discovery.py:10
from psk_tmd.corpus.discovery.screening import ( screen_discovery_record, )
```

Static path/call evidence (selected lines; full body inspected):

```text
25: discover_crossref_records(
33: discover_openalex_records(
```

### 31. preview_compound_electronegativity.py

- **Current → proposed:** `scripts/preview_compound_electronegativity.py` → `scripts/electronic/preview_compound_electronegativity.py`.
- **Responsibility / reason:** Calculate embedded five-compound reference examples. Keep pilot band evidence and electronic calculations together.
- **Execution / risk:** LOCAL READ/STDOUT — NOT EXECUTED; MEDIUM. Uses embedded Cardenas lookup, not a disk reference; preserve geometric-mean calculation and explicit composition.
- **Input paths:** No input file; embedded configuration/reference/query data or environment as specified.
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Embedded inputs/stdout only; no file-root calculation.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.cardenas_reference` → `psk_tmd.corpus.electronic.cardenas_reference` (current line 1); `psk_tmd.corpus.compound_electronegativity` → `psk_tmd.corpus.electronic.compound_electronegativity` (current line 4)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:342`, `docs/codex/refactor_audit/02_source_test_dependencies.md:568`, `docs/codex/refactor_audit/02_source_test_dependencies.md:569`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2099`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/preview_compound_electronegativity.py:1
from psk_tmd.corpus.cardenas_reference import ( build_cardenas_lookup, )
# scripts/preview_compound_electronegativity.py:4
from psk_tmd.corpus.compound_electronegativity import ( calculate_compound_absolute_electronegativity, )
```

Static path/call evidence (selected lines; full body inspected):

```text
No explicit file path, filesystem writer or network call in this entrypoint; see imports and behavior above.
```

### 32. preview_crossref_discovery.py

- **Current → proposed:** `scripts/preview_crossref_discovery.py` → `scripts/discovery/preview_crossref_discovery.py`.
- **Responsibility / reason:** Preview live Crossref discovery. Keep provider discovery and its query/screen/QC stages together.
- **Execution / risk:** LIVE NETWORK — RESTRICTED; HIGH. Live query perovskite MoS2 photocatalysis; rows=10.
- **Input paths:** No input file; embedded configuration/reference/query data or environment as specified.
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Embedded inputs/stdout only; no file-root calculation.
- **Network / credentials:** Live request(s); no secret lookup coded by this script. Provider availability/authentication cannot be established offline. Explicit scoped approval required.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:343`, `docs/codex/refactor_audit/02_source_test_dependencies.md:617`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/preview_crossref_discovery.py:1
from psk_tmd.corpus.discovery.crossref import ( discover_crossref_records, )
```

Static path/call evidence (selected lines; full body inspected):

```text
11: discover_crossref_records(
```

### 33. preview_discovery_execution_plan.py

- **Current → proposed:** `scripts/preview_discovery_execution_plan.py` → `scripts/discovery/preview_discovery_execution_plan.py`.
- **Responsibility / reason:** Display generated query execution/pilot plan. Keep provider discovery and its query/screen/QC stages together.
- **Execution / risk:** LOCAL READ/STDOUT — NOT EXECUTED; LOW. Pure planning preview; no provider call.
- **Input paths:** No input file; embedded configuration/reference/query data or environment as specified.
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Embedded inputs/stdout only; no file-root calculation.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** No third-party dependency beyond the project package observed on the traversed import path. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:344`, `docs/codex/refactor_audit/02_source_test_dependencies.md:619`, `docs/codex/refactor_audit/02_source_test_dependencies.md:623`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/preview_discovery_execution_plan.py:1
from collections import ( Counter, )
# scripts/preview_discovery_execution_plan.py:5
from psk_tmd.corpus.discovery.execution_plan import ( build_execution_plan, select_pilot_queries, )
# scripts/preview_discovery_execution_plan.py:9
from psk_tmd.corpus.discovery.query_strategy import ( build_default_discovery_queries, )
```

Static path/call evidence (selected lines; full body inspected):

```text
No explicit file path, filesystem writer or network call in this entrypoint; see imports and behavior above.
```

### 34. preview_discovery_queries.py

- **Current → proposed:** `scripts/preview_discovery_queries.py` → `scripts/discovery/preview_discovery_queries.py`.
- **Responsibility / reason:** Display generated discovery queries and counts. Keep provider discovery and its query/screen/QC stages together.
- **Execution / risk:** LOCAL READ/STDOUT — NOT EXECUTED; LOW. Pure planning preview; no provider call.
- **Input paths:** No input file; embedded configuration/reference/query data or environment as specified.
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Embedded inputs/stdout only; no file-root calculation.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** No third-party dependency beyond the project package observed on the traversed import path. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:345`, `docs/codex/refactor_audit/02_source_test_dependencies.md:623`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/preview_discovery_queries.py:1
from collections import ( Counter, )
# scripts/preview_discovery_queries.py:5
from psk_tmd.corpus.discovery.query_strategy import ( build_default_discovery_queries, )
```

Static path/call evidence (selected lines; full body inspected):

```text
No explicit file path, filesystem writer or network call in this entrypoint; see imports and behavior above.
```

### 35. preview_discovery_runner.py

- **Current → proposed:** `scripts/preview_discovery_runner.py` → `scripts/discovery/preview_discovery_runner.py`.
- **Responsibility / reason:** Run a bounded live discovery plan and summarize selections. Keep provider discovery and its query/screen/QC stages together.
- **Execution / risk:** LIVE NETWORK — RESTRICTED; HIGH. First three plan entries; result_limit 5; delay 1 second. Preview name is not a dry-run guarantee.
- **Input paths:** No input file; embedded configuration/reference/query data or environment as specified.
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Embedded inputs/stdout only; no file-root calculation.
- **Network / credentials:** Live request(s); no secret lookup coded by this script. Provider availability/authentication cannot be established offline. Explicit scoped approval required.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:346`, `docs/codex/refactor_audit/02_source_test_dependencies.md:616`, `docs/codex/refactor_audit/02_source_test_dependencies.md:619`, `docs/codex/refactor_audit/02_source_test_dependencies.md:623`, `docs/codex/refactor_audit/02_source_test_dependencies.md:624`, `docs/codex/refactor_audit/02_source_test_dependencies.md:625`, `docs/codex/refactor_audit/02_source_test_dependencies.md:626`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/preview_discovery_runner.py:1
from collections import ( Counter, )
# scripts/preview_discovery_runner.py:5
from psk_tmd.corpus.discovery.candidates import ( build_discovery_candidates, )
# scripts/preview_discovery_runner.py:8
from psk_tmd.corpus.discovery.execution_plan import ( build_execution_plan, select_pilot_queries, )
# scripts/preview_discovery_runner.py:12
from psk_tmd.corpus.discovery.query_strategy import ( build_default_discovery_queries, )
# scripts/preview_discovery_runner.py:15
from psk_tmd.corpus.discovery.runner import ( run_discovery_plan, )
# scripts/preview_discovery_runner.py:18
from psk_tmd.corpus.discovery.screening import ( screen_discovery_record, )
# scripts/preview_discovery_runner.py:21
from psk_tmd.corpus.discovery.selection import ( select_discovery_candidates, )
```

Static path/call evidence (selected lines; full body inspected):

```text
134: run_discovery_plan(
```

### 36. preview_elsevier_api_smoke_test.py

- **Current → proposed:** `scripts/preview_elsevier_api_smoke_test.py` → `scripts/access/preview_elsevier_api_smoke_test.py`.
- **Responsibility / reason:** Perform a live Elsevier article API probe. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LIVE NETWORK — RESTRICTED; HIGH. ACC-000003. Requires explicit new approved rationale after recorded HTTP 403 failures; credential import loads .env.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/elsevier_api_requests.json`
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** Live Elsevier API; local key required; credential module imports dotenv and reads .env. No live retries without a new approved rationale.
- **External dependencies:** `pydantic`, `certifi`, `dotenv` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:347`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:594`, `docs/codex/refactor_audit/02_source_test_dependencies.md:595`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/preview_elsevier_api_smoke_test.py:1
import json
# scripts/preview_elsevier_api_smoke_test.py:3
from pathlib import ( Path, )
# scripts/preview_elsevier_api_smoke_test.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/preview_elsevier_api_smoke_test.py:10
from psk_tmd.corpus.access.elsevier_api import ( build_elsevier_article_api_request, )
# scripts/preview_elsevier_api_smoke_test.py:13
from psk_tmd.corpus.access.elsevier_api_client import ( fetch_elsevier_article, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
22: PROJECT_ROOT
28: / "elsevier_api_requests.json"
89: fetch_elsevier_article(
```

### 37. preview_mechanism_records.py

- **Current → proposed:** `scripts/preview_mechanism_records.py` → `scripts/labels/preview_mechanism_records.py`.
- **Responsibility / reason:** Build transient mechanism-record previews from PDF. Group by label/candidate review responsibility, even where document/extraction imports cross source groups.
- **Execution / risk:** LOCAL READ/STDOUT — NOT EXECUTED; MEDIUM. --sample-id required; --series-id default None; --assessment-id MEA-PREVIEW-0001; EVD-PREVIEW identifiers; stdout JSON, no saved labels.
- **Input paths:** `CLI positional pdf_path`
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** CWD/CLI-relative paths as listed; preserve repository-root launch convention.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic`, `pymupdf` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.extraction` → `psk_tmd.corpus.extraction.mechanism` (current line 9); `psk_tmd.corpus.passages` → `psk_tmd.corpus.extraction.passages` (current line 12); `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` (current line 15); `psk_tmd.corpus.mechanism_postprocess` → `psk_tmd.corpus.extraction.mechanism_postprocess` (current line 18)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:348`, `docs/codex/refactor_audit/02_source_test_dependencies.md:567`, `docs/codex/refactor_audit/02_source_test_dependencies.md:575`, `docs/codex/refactor_audit/02_source_test_dependencies.md:579`, `docs/codex/refactor_audit/02_source_test_dependencies.md:583`, `docs/codex/refactor_audit/02_source_test_dependencies.md:584`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2104`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/preview_mechanism_records.py:1
import argparse
# scripts/preview_mechanism_records.py:2
import json
# scripts/preview_mechanism_records.py:4
from pathlib import Path
# scripts/preview_mechanism_records.py:6
from psk_tmd.corpus.builders import ( build_mechanism_records, )
# scripts/preview_mechanism_records.py:9
from psk_tmd.corpus.extraction import ( extract_mechanism_candidates, )
# scripts/preview_mechanism_records.py:12
from psk_tmd.corpus.passages import ( select_relevant_passages, )
# scripts/preview_mechanism_records.py:15
from psk_tmd.corpus.pdf_text import ( extract_pdf_text, )
# scripts/preview_mechanism_records.py:18
from psk_tmd.corpus.mechanism_postprocess import ( postprocess_mechanism_extraction, )
```

Static path/call evidence (selected lines; full body inspected):

```text
87: parser.add_argument(
93: parser.add_argument(
102: parser.add_argument(
111: parser.add_argument(
```

### 38. preview_openalex_access_evidence.py

- **Current → proposed:** `scripts/preview_openalex_access_evidence.py` → `scripts/access/preview_openalex_access_evidence.py`.
- **Responsibility / reason:** Resolve live OpenAlex evidence for selected access IDs. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LIVE NETWORK — RESTRICTED; HIGH. ACC-000003, ACC-000006, ACC-000027; timeout 30 seconds; date-dependent evidence; catches per-record failures.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/initial_access_records.json`
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** Live request(s); no secret lookup coded by this script. Provider availability/authentication cannot be established offline. Explicit scoped approval required.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:349`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:600`, `docs/codex/refactor_audit/02_source_test_dependencies.md:604`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/preview_openalex_access_evidence.py:1
import json
# scripts/preview_openalex_access_evidence.py:3
from datetime import ( date, )
# scripts/preview_openalex_access_evidence.py:6
from pathlib import ( Path, )
# scripts/preview_openalex_access_evidence.py:10
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/preview_openalex_access_evidence.py:13
from psk_tmd.corpus.access.models import ( AccessRecord, )
# scripts/preview_openalex_access_evidence.py:16
from psk_tmd.corpus.access.openalex import ( resolve_openalex_evidence, )
```

Static path/call evidence (selected lines; full body inspected):

```text
11: PROJECT_ROOT,
25: PROJECT_ROOT
31: / "initial_access_records.json"
201: f"{INPUT_PATH.relative_to(PROJECT_ROOT)}"
238: resolve_openalex_evidence(
```

### 39. preview_openalex_discovery.py

- **Current → proposed:** `scripts/preview_openalex_discovery.py` → `scripts/discovery/preview_openalex_discovery.py`.
- **Responsibility / reason:** Preview live OpenAlex discovery. Keep provider discovery and its query/screen/QC stages together.
- **Execution / risk:** LIVE NETWORK — RESTRICTED; HIGH. Live query perovskite MoS2 photocatalysis; per_page=10.
- **Input paths:** No input file; embedded configuration/reference/query data or environment as specified.
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Embedded inputs/stdout only; no file-root calculation.
- **Network / credentials:** Live request(s); no secret lookup coded by this script. Provider availability/authentication cannot be established offline. Explicit scoped approval required.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:350`, `docs/codex/refactor_audit/02_source_test_dependencies.md:622`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/preview_openalex_discovery.py:1
from psk_tmd.corpus.discovery.openalex import ( discover_openalex_records, )
```

Static path/call evidence (selected lines; full body inspected):

```text
11: discover_openalex_records(
```

### 40. preview_pair_candidates.py

- **Current → proposed:** `scripts/preview_pair_candidates.py` → `scripts/labels/preview_pair_candidates.py`.
- **Responsibility / reason:** Preview extracted material-pair candidates. Group by label/candidate review responsibility, even where document/extraction imports cross source groups.
- **Execution / risk:** LOCAL READ/STDOUT — NOT EXECUTED; MEDIUM. --pair-id defaults PAIR-PREVIEW-0001; preserve composition extraction and evidence.
- **Input paths:** `CLI positional pdf_path`
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** CWD/CLI-relative paths as listed; preserve repository-root launch convention.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic`, `pymupdf` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.pair_extraction` → `psk_tmd.corpus.extraction.pair_extraction` (current line 7); `psk_tmd.corpus.passages` → `psk_tmd.corpus.extraction.passages` (current line 8); `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` (current line 9)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:351`, `docs/codex/refactor_audit/02_source_test_dependencies.md:567`, `docs/codex/refactor_audit/02_source_test_dependencies.md:581`, `docs/codex/refactor_audit/02_source_test_dependencies.md:583`, `docs/codex/refactor_audit/02_source_test_dependencies.md:584`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2115`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/preview_pair_candidates.py:1
import argparse
# scripts/preview_pair_candidates.py:2
import json
# scripts/preview_pair_candidates.py:4
from pathlib import Path
# scripts/preview_pair_candidates.py:6
from psk_tmd.corpus.builders import build_pair_record
# scripts/preview_pair_candidates.py:7
from psk_tmd.corpus.pair_extraction import extract_pair_candidates
# scripts/preview_pair_candidates.py:8
from psk_tmd.corpus.passages import select_relevant_passages
# scripts/preview_pair_candidates.py:9
from psk_tmd.corpus.pdf_text import extract_pdf_text
```

Static path/call evidence (selected lines; full body inspected):

```text
75: parser.add_argument(
81: parser.add_argument(
```

### 41. preview_pair_mechanism_aggregation.py

- **Current → proposed:** `scripts/preview_pair_mechanism_aggregation.py` → `scripts/labels/preview_pair_mechanism_aggregation.py`.
- **Responsibility / reason:** Preview saved sample/assessment aggregation. Group by label/candidate review responsibility, even where document/extraction imports cross source groups.
- **Execution / risk:** LOCAL READ/STDOUT — NOT EXECUTED; MEDIUM. Preserve current record ordering, schema fields, identifiers, summary counts and errors.
- **Input paths:** `CWD/data/processed/corpus/pilot/samples.json`; `CWD/data/processed/corpus/pilot/mechanism_assessments.json`
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** CWD/CLI-relative paths as listed; preserve repository-root launch convention.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.mechanism_aggregation` → `psk_tmd.corpus.labels.mechanism_aggregation` (current line 9)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:352`, `docs/codex/refactor_audit/02_source_test_dependencies.md:122`, `docs/codex/refactor_audit/02_source_test_dependencies.md:557`, `docs/codex/refactor_audit/02_source_test_dependencies.md:578`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2125`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/preview_pair_mechanism_aggregation.py:1
import json
# scripts/preview_pair_mechanism_aggregation.py:3
from pathlib import Path
# scripts/preview_pair_mechanism_aggregation.py:5
from psk_tmd.common.models import ( ExperimentalSample, MechanismAssessment, )
# scripts/preview_pair_mechanism_aggregation.py:9
from psk_tmd.corpus.mechanism_aggregation import ( aggregate_mechanisms_by_pair, )
```

Static path/call evidence (selected lines; full body inspected):

```text
20: with path.open(
194: "data/processed/corpus/pilot"
199: / "samples.json"
204: / "mechanism_assessments.json"
```

### 42. preview_pilot_band_extraction.py

- **Current → proposed:** `scripts/preview_pilot_band_extraction.py` → `scripts/electronic/preview_pilot_band_extraction.py`.
- **Responsibility / reason:** Preview structured band evidence for fixed pilot pairs. Keep pilot band evidence and electronic calculations together.
- **Execution / risk:** LOCAL READ/STDOUT — NOT EXECUTED; MEDIUM. Embedded PairRecord associations; prints evidence without persistence.
- **Input paths:** `PROJECT_ROOT/data/raw/literature/2019.Mao.pdf`; `PROJECT_ROOT/data/raw/literature/2020.Jiang.pdf`; `PROJECT_ROOT/data/raw/literature/2022.Rashki.pdf`; `PROJECT_ROOT/data/raw/literature/2023.Qin.pdf`
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic`, `pymupdf` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.band_structured_extraction` → `psk_tmd.corpus.electronic.band_structured_extraction` (current line 10); `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` (current line 14)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:353`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:557`, `docs/codex/refactor_audit/02_source_test_dependencies.md:566`, `docs/codex/refactor_audit/02_source_test_dependencies.md:584`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2132`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/preview_pilot_band_extraction.py:1
from dataclasses import dataclass
# scripts/preview_pilot_band_extraction.py:2
from pathlib import Path
# scripts/preview_pilot_band_extraction.py:4
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/preview_pilot_band_extraction.py:7
from psk_tmd.common.models import ( PairRecord, )
# scripts/preview_pilot_band_extraction.py:10
from psk_tmd.corpus.band_structured_extraction import ( StructuredBandValue, extract_structured_band_values, )
# scripts/preview_pilot_band_extraction.py:14
from psk_tmd.corpus.pdf_text import ( extract_pdf_text, )
```

Static path/call evidence (selected lines; full body inspected):

```text
5: PROJECT_ROOT,
36: PROJECT_ROOT
40: / "2019.Mao.pdf"
53: PROJECT_ROOT
57: / "2020.Jiang.pdf"
70: PROJECT_ROOT
74: / "2022.Rashki.pdf"
87: PROJECT_ROOT
91: / "2023.Qin.pdf"
```

### 43. preview_pilot_url_verification.py

- **Current → proposed:** `scripts/preview_pilot_url_verification.py` → `scripts/access/preview_pilot_url_verification.py`.
- **Responsibility / reason:** Probe selected access URLs. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LIVE NETWORK — RESTRICTED; HIGH. ACC-000021, ACC-000024, ACC-000003; timeout 30 seconds, 8192-byte prefix.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/acquisition_route_proposals.json`
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** Live request(s); no secret lookup coded by this script. Provider availability/authentication cannot be established offline. Explicit scoped approval required.
- **External dependencies:** `pydantic`, `certifi` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:354`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:611`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/preview_pilot_url_verification.py:1
import json
# scripts/preview_pilot_url_verification.py:3
from pathlib import ( Path, )
# scripts/preview_pilot_url_verification.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/preview_pilot_url_verification.py:10
from psk_tmd.corpus.access.url_verification import ( verify_url, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
19: PROJECT_ROOT
25: / "acquisition_route_proposals.json"
121: f"{INPUT_PATH.relative_to(PROJECT_ROOT)}"
185: verify_url(
```

### 44. rescreen_pilot_discovery.py

- **Current → proposed:** `scripts/rescreen_pilot_discovery.py` → `scripts/discovery/rescreen_pilot_discovery.py`.
- **Responsibility / reason:** Rescreen saved discovery candidates. Keep provider discovery and its query/screen/QC stages together.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Frozen outputs; do not rerun for a move.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/discovery/pilot_v0_1/screened_discovery_candidates.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/discovery/pilot_v0_1/screened_discovery_candidates_rescreened.json`; `PROJECT_ROOT/data/interim/corpus/discovery/pilot_v0_1/rescreen_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:355`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:621`, `docs/codex/refactor_audit/02_source_test_dependencies.md:625`, `docs/codex/refactor_audit/02_source_test_dependencies.md:626`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/rescreen_pilot_discovery.py:1
import json
# scripts/rescreen_pilot_discovery.py:3
from pathlib import ( Path, )
# scripts/rescreen_pilot_discovery.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/rescreen_pilot_discovery.py:10
from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )
# scripts/rescreen_pilot_discovery.py:13
from psk_tmd.corpus.discovery.screening import ( screen_discovery_record, )
# scripts/rescreen_pilot_discovery.py:16
from psk_tmd.corpus.discovery.selection import ( select_discovery_candidates, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
25: PROJECT_ROOT
35: / "screened_discovery_candidates.json"
40: / "screened_discovery_candidates_rescreened.json"
45: / "rescreen_summary.json"
69: path.write_text(
527: PROJECT_ROOT
533: PROJECT_ROOT
```

### 45. review_pilot_discovery.py

- **Current → proposed:** `scripts/review_pilot_discovery.py` → `scripts/discovery/review_pilot_discovery.py`.
- **Responsibility / reason:** Summarize saved initial screened discovery. Keep provider discovery and its query/screen/QC stages together.
- **Execution / risk:** LOCAL READ/STDOUT — NOT EXECUTED; LOW. Reads initial file, not latest association-QC file; historical view must stay explicit.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/discovery/pilot_v0_1/screened_discovery_candidates.json`
- **Output paths / side effects:** stdout only; no explicit file persistence.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** No third-party dependency beyond the project package observed on the traversed import path. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:356`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/review_pilot_discovery.py:1
import json
# scripts/review_pilot_discovery.py:3
from pathlib import ( Path, )
# scripts/review_pilot_discovery.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
16: PROJECT_ROOT
22: / "screened_discovery_candidates.json"
327: f"{INPUT_PATH.relative_to(PROJECT_ROOT)}"
```

### 46. review_pilot_pair_mechanism_labels.py

- **Current → proposed:** `scripts/review_pilot_pair_mechanism_labels.py` → `scripts/labels/review_pilot_pair_mechanism_labels.py`.
- **Responsibility / reason:** Apply embedded pilot label-review notes. Group by label/candidate review responsibility, even where document/extraction imports cross source groups.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Local review_pilot_labels shadows import. Preserve PAIR-0001..0004 notes and validations; accept helper clears disagreement flag. Scientific review needed separately, no silent fix.
- **Input paths:** `CWD/data/interim/corpus/pilot_v0_3/pair_mechanism_labels.json`
- **Output paths / side effects:** `CWD/data/interim/corpus/pilot_v0_3/pair_mechanism_labels_reviewed.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** CWD/CLI-relative paths as listed; preserve repository-root launch convention.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.pair_label_review` → `psk_tmd.corpus.labels.pair_label_review` (current line 6); `psk_tmd.corpus.pair_label_review` → `psk_tmd.corpus.labels.pair_label_review` (current line 7)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:357`, `docs/codex/refactor_audit/02_source_test_dependencies.md:122`, `docs/codex/refactor_audit/02_source_test_dependencies.md:557`, `docs/codex/refactor_audit/02_source_test_dependencies.md:582`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2141`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/review_pilot_pair_mechanism_labels.py:1
import json
# scripts/review_pilot_pair_mechanism_labels.py:3
from pathlib import Path
# scripts/review_pilot_pair_mechanism_labels.py:5
from psk_tmd.common.models import PairMechanismLabel
# scripts/review_pilot_pair_mechanism_labels.py:6
from psk_tmd.corpus.pair_label_review import accept_pair_mechanism_label
# scripts/review_pilot_pair_mechanism_labels.py:7
from psk_tmd.corpus.pair_label_review import ( review_pilot_labels, )
```

Static path/call evidence (selected lines; full body inspected):

```text
46: with path.open(
74: def review_pilot_labels(
149: path.parent.mkdir(
161: with path.open(
182: "data/interim/corpus/"
184: "pair_mechanism_labels.json"
188: "data/interim/corpus/"
190: "pair_mechanism_labels_reviewed.json"
```

### 47. run_pilot_discovery.py

- **Current → proposed:** `scripts/run_pilot_discovery.py` → `scripts/discovery/run_pilot_discovery.py`.
- **Responsibility / reason:** Execute discovery plan, deduplicate, screen, select and save audit artifacts. Keep provider discovery and its query/screen/QC stages together.
- **Execution / risk:** LIVE NETWORK — RESTRICTED; HIGH. Live providers; result_limit 10 and delay 1 second. Frozen pilot must not be regenerated.
- **Input paths:** No input file; embedded configuration/reference/query data or environment as specified.
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/discovery/pilot_v0_1/raw_discovery_hits.json`; `PROJECT_ROOT/data/interim/corpus/discovery/pilot_v0_1/screened_discovery_candidates.json`; `PROJECT_ROOT/data/interim/corpus/discovery/pilot_v0_1/run_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** Live request(s); no secret lookup coded by this script. Provider availability/authentication cannot be established offline. Explicit scoped approval required.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:358`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:616`, `docs/codex/refactor_audit/02_source_test_dependencies.md:619`, `docs/codex/refactor_audit/02_source_test_dependencies.md:623`, `docs/codex/refactor_audit/02_source_test_dependencies.md:624`, `docs/codex/refactor_audit/02_source_test_dependencies.md:625`, `docs/codex/refactor_audit/02_source_test_dependencies.md:626`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/run_pilot_discovery.py:1
import json
# scripts/run_pilot_discovery.py:3
from datetime import ( datetime, timezone, )
# scripts/run_pilot_discovery.py:7
from pathlib import ( Path, )
# scripts/run_pilot_discovery.py:11
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/run_pilot_discovery.py:14
from psk_tmd.corpus.discovery.candidates import ( DiscoveryCandidate, build_discovery_candidates, )
# scripts/run_pilot_discovery.py:18
from psk_tmd.corpus.discovery.execution_plan import ( build_execution_plan, select_pilot_queries, )
# scripts/run_pilot_discovery.py:22
from psk_tmd.corpus.discovery.query_strategy import ( build_default_discovery_queries, )
# scripts/run_pilot_discovery.py:25
from psk_tmd.corpus.discovery.runner import ( DiscoveryHit, run_discovery_plan, )
# scripts/run_pilot_discovery.py:29
from psk_tmd.corpus.discovery.screening import ( DiscoveryScreeningResult, screen_discovery_record, )
# scripts/run_pilot_discovery.py:33
from psk_tmd.corpus.discovery.selection import ( select_discovery_candidates, )
```

Static path/call evidence (selected lines; full body inspected):

```text
12: PROJECT_ROOT,
42: PROJECT_ROOT
52: / "raw_discovery_hits.json"
57: / "screened_discovery_candidates.json"
62: / "run_summary.json"
215: path.parent.mkdir(
220: path.write_text(
296: run_discovery_plan(
534: PROJECT_ROOT
540: PROJECT_ROOT
546: PROJECT_ROOT
```

### 48. run_pilot_openalex_access.py

- **Current → proposed:** `scripts/run_pilot_openalex_access.py` → `scripts/access/run_pilot_openalex_access.py`.
- **Responsibility / reason:** Run live OpenAlex lookups and serialize evidence/call audit. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LIVE NETWORK — RESTRICTED; HIGH. Processes input records; delay 1 second, timeout 30 seconds. Re-execution can replace frozen outputs and change dates/evidence.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/initial_access_records.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/openalex_access_evidence.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/openalex_access_call_results.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/openalex_access_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** Live request(s); no secret lookup coded by this script. Provider availability/authentication cannot be established offline. Explicit scoped approval required.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:359`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:600`, `docs/codex/refactor_audit/02_source_test_dependencies.md:603`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/run_pilot_openalex_access.py:1
import json
# scripts/run_pilot_openalex_access.py:3
from datetime import ( date, )
# scripts/run_pilot_openalex_access.py:6
from pathlib import ( Path, )
# scripts/run_pilot_openalex_access.py:10
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/run_pilot_openalex_access.py:13
from psk_tmd.corpus.access.models import ( AccessRecord, )
# scripts/run_pilot_openalex_access.py:16
from psk_tmd.corpus.access.openalex_runner import ( OpenAlexAccessCallResult, run_openalex_access_lookups, )
```

Static path/call evidence (selected lines; full body inspected):

```text
11: PROJECT_ROOT,
26: PROJECT_ROOT
32: / "initial_access_records.json"
36: PROJECT_ROOT
46: / "openalex_access_evidence.json"
51: / "openalex_access_call_results.json"
56: / "openalex_access_summary.json"
84: path.parent.mkdir(
89: path.write_text(
207: run_openalex_access_lookups(
450: PROJECT_ROOT
456: PROJECT_ROOT
462: PROJECT_ROOT
```

### 49. run_pilot_url_verification.py

- **Current → proposed:** `scripts/run_pilot_url_verification.py` → `scripts/access/run_pilot_url_verification.py`.
- **Responsibility / reason:** Probe route URLs and serialize verification. Keep evidence/policy/route preparation and access probes together; do not misclassify decision building as downloading.
- **Execution / risk:** LIVE NETWORK — RESTRICTED; HIGH. Timeout 30 seconds, prefix 8192 bytes. Not an offline preview or approved download.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/acquisition_route_proposals.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/url_verification_results.json`; `PROJECT_ROOT/data/interim/corpus/access/pilot_v0_1/url_verification_summary.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** Live request(s); no secret lookup coded by this script. Provider availability/authentication cannot be established offline. Explicit scoped approval required.
- **External dependencies:** `pydantic`, `certifi` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** None directly changing; keep existing source module paths. Shared contract dependencies remain unchanged.
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:360`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:611`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/run_pilot_url_verification.py:1
import json
# scripts/run_pilot_url_verification.py:3
from pathlib import ( Path, )
# scripts/run_pilot_url_verification.py:7
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/run_pilot_url_verification.py:10
from psk_tmd.corpus.access.url_verification import ( verify_url, )
```

Static path/call evidence (selected lines; full body inspected):

```text
8: PROJECT_ROOT,
19: PROJECT_ROOT
25: / "acquisition_route_proposals.json"
29: PROJECT_ROOT
39: / "url_verification_results.json"
44: / "url_verification_summary.json"
72: path.parent.mkdir(
77: path.write_text(
148: verify_url(
508: PROJECT_ROOT
514: PROJECT_ROOT
```

### 50. standardize_pilot_material_band_records.py

- **Current → proposed:** `scripts/standardize_pilot_material_band_records.py` → `scripts/electronic/standardize_pilot_material_band_records.py`.
- **Responsibility / reason:** Standardize band calculations against Cardenas reference. Keep pilot band evidence and electronic calculations together.
- **Execution / risk:** LOCAL FILE MUTATION — RESTRICTED; HIGH. Embedded LaNiO3/MoS2/CaTiO3/WS2/PbTiO3 stoichiometry; unknown composition rejected; reported fields snapshot checked. No generic parent-formula fallback.
- **Input paths:** `PROJECT_ROOT/data/interim/corpus/pilot_v0_3/material_band_records.json`; `PROJECT_ROOT/data/external/electronegativity/cardenas2016_absolute_electronegativity.json`
- **Output paths / side effects:** `PROJECT_ROOT/data/interim/corpus/pilot_v0_3/material_band_records_standardized.json`. File mutation restricted; do not regenerate during refactoring.
- **CWD / file assumptions:** Imported common.config PROJECT_ROOT; script depth does not change data roots.
- **Network / credentials:** No live request or credential lookup observed in this script's execution path.
- **External dependencies:** `pydantic` through the direct/transitive source import graph. Standard-library imports are included below. certifi is optional in the URL/API SSL helpers, not a credential.
- **Stage 2 affected imports:** `psk_tmd.corpus.material_band_calculation` → `psk_tmd.corpus.electronic.material_band_calculation` (current line 13)
- **Affected entrypoint references:** `docs/codex/refactor_audit/01_repository_baseline.md:361`, `docs/codex/refactor_audit/02_source_test_dependencies.md:552`, `docs/codex/refactor_audit/02_source_test_dependencies.md:557`, `docs/codex/refactor_audit/02_source_test_dependencies.md:576`, `docs/codex/refactor_audit/02_source_test_dependencies.md:2149`. These matches are historical Stage 1/2 audit evidence, not runtime callers; do not rewrite the baselines. No operational source/test/script/config/documentation caller was found. External shell commands/shortcuts remain a human-review question.
- **Compatibility:** Old direct file invocation will stop resolving if no compatibility entrypoint is approved. Update approved operational commands to the exact proposed path; preserve arguments and CWD. Do not add forwarding wrappers implicitly.

Exact imports (line = first line of original statement; multiline statements normalized only for display):

```python
# scripts/standardize_pilot_material_band_records.py:1
import json
# scripts/standardize_pilot_material_band_records.py:3
from copy import deepcopy
# scripts/standardize_pilot_material_band_records.py:4
from pathlib import Path
# scripts/standardize_pilot_material_band_records.py:6
from psk_tmd.common.config import ( PROJECT_ROOT, )
# scripts/standardize_pilot_material_band_records.py:9
from psk_tmd.common.models import ( ElementElectronegativityRecord, MaterialBandRecord, )
# scripts/standardize_pilot_material_band_records.py:13
from psk_tmd.corpus.material_band_calculation import ( standardize_material_band_record, )
```

Static path/call evidence (selected lines; full body inspected):

```text
7: PROJECT_ROOT,
22: PROJECT_ROOT
27: / "material_band_records.json"
35: PROJECT_ROOT
40: / "material_band_records_standardized.json"
48: PROJECT_ROOT
52: / "cardenas2016_absolute_electronegativity.json"
458: path.parent.mkdir(
470: path.write_text(
```

## 8. Verified exceptional behavior and execution restrictions

### Network-active previews: verified calls, not assumptions

The following eleven scripts reach live clients when main executes. They are execution-restricted even where they only print results:

| Script | Call-site evidence | Effect |
|---|---|---|
| `scripts/fetch_pubchem_electronegativity_reference.py` |  | Live response plus persistent output files |
| `scripts/preview_combined_discovery.py` | `scripts/preview_combined_discovery.py:25`; `scripts/preview_combined_discovery.py:33` | Live response, stdout only |
| `scripts/preview_crossref_discovery.py` | `scripts/preview_crossref_discovery.py:11` | Live response, stdout only |
| `scripts/preview_discovery_runner.py` | `scripts/preview_discovery_runner.py:134` | Live response, stdout only |
| `scripts/preview_elsevier_api_smoke_test.py` | `scripts/preview_elsevier_api_smoke_test.py:89` | Live response, stdout only |
| `scripts/preview_openalex_access_evidence.py` | `scripts/preview_openalex_access_evidence.py:238` | Live response, stdout only |
| `scripts/preview_openalex_discovery.py` | `scripts/preview_openalex_discovery.py:11` | Live response, stdout only |
| `scripts/preview_pilot_url_verification.py` | `scripts/preview_pilot_url_verification.py:185` | Live response, stdout only |
| `scripts/run_pilot_discovery.py` | `scripts/run_pilot_discovery.py:296` | Live response plus persistent output files |
| `scripts/run_pilot_openalex_access.py` | `scripts/run_pilot_openalex_access.py:207` | Live response plus persistent output files |
| `scripts/run_pilot_url_verification.py` | `scripts/run_pilot_url_verification.py:148` | Live response plus persistent output files |

Underlying network evidence includes discovery/crossref.py:489, discovery/openalex.py:574, access/openalex.py:109, access/url_verification.py:306 and access/elsevier_api_client.py:303 under src/psk_tmd/corpus/. PubChem directly uses urllib.request.urlopen. Optional OpenAlex API-key parameters exist in source clients, but these scripts do not supply a credential. No current online service requirement is inferred from that fact.

The two query/plan previews (`preview_discovery_queries.py`, `preview_discovery_execution_plan.py`) do not call providers. Request-spec generation (`apply_pilot_elsevier_api_requests.py`) is also offline, but writes files. No broad rule based on filename prefix is safe.

### demo_logging.py import-time file write

`scripts/demo_logging.py:7` calls setup_logging at module scope; line 8 sets `results/logs/demo.log`. Lines 13–16 emit log messages. There is no main guard. `src/psk_tmd/common/logging_utils.py:32–46` creates the parent, opens a FileHandler and configures root logging with force=True. FileHandler's default append behavior and logging handler replacement must be preserved in a structural move. The logger name also depends on the import/execution context; do not substitute an import-based runner for direct execution.

The existing logging test exercises the source helper, not this script's import-time file behavior. Syntax parsing is the safe audit check. Adding a main guard or changing log placement would be separate behavioral work.

### Locally shadowed label-review helper

`scripts/review_pilot_pair_mechanism_labels.py:7–9` imports review_pilot_labels, then line 74 defines a local function with that same name. The call at line 198 resolves to the local definition. It checks PILOT_REVIEW_NOTES for each input pair, calls accept_pair_mechanism_label and rejects missing expected pair IDs. The imported review function is shadowed; moving the import alone does not make it authoritative at runtime.

`src/psk_tmd/corpus/pair_label_review.py:60` sets has_disagreement to False in acceptance. This remains the Stage 2 scientific-review issue. Tests of the source review helper do not prove equivalence of the locally defined script helper or its pilot I/O. Do not remove the local function, remove its import as cleanup, consolidate notes, alter accepted classes or clear/restore disagreement as part of a move. Unit S6 remains held with U4 pending review.

### Historical migration and ambiguity

`scripts/migrate_pilot_v0_1_to_v0_2.py:26` calculates root from its own depth; line 105 copies backup files; line 740 deletes synthesis_steps.json after writing replacement tables. The backup-exists guard and later validation do not make this a reversible smoke test. No relocation or execution is proposed.

`scripts/inspect_pilot_v0_2.py` inspects the corresponding historical schema. Both scripts stay root rather than inventing a new migrations/ hierarchy. They may be historical, but obsolescence and external use were not established.

Other deliberately unresolved multi-responsibility scripts:
- run_pilot_discovery combines provider execution, selection, serialization and summaries; no split.
- pilot electronic builders combine embedded scientific fixtures, extraction, assertions and persistence; no split or fixture externalization.
- build_pilot_provider_policy_evidence combines dated human evidence and serialization; do not reinterpret it as a live policy fetch.
- fetch_pubchem_electronegativity_reference defines a local build_output_payload while main uses the imported builder. Apparent duplication is not deletion authorization.
- review_pilot_discovery reads the original screened candidates, while later association-QC produces another file. Keep this historical-view behavior; whether a separate updated review command is wanted requires review.

## 9. Script-path references and Stage 2 dependency reconciliation

A literal basename search covered all 50 names in src/, tests/, scripts/, README.md, docs/, configs/, pyproject.toml, .gitignore, .gitattributes and selected .idea XML/configuration files. Both slash styles and script-import/dispatch patterns were also searched. All found basename references were in Stage 1/2 audit reports; each entry above lists exact file/line references. No operational source/test/script/README/configuration reference requiring an edit was found. This report now adds historical current/proposed references intentionally.

No script-specific run configurations were found in the inspected .idea execution fields; no .github, .vscode or .run directory was present. This is not proof that external IDE state, terminal history, personal shortcuts, schedulers or notebooks never call these paths. Those are outside scope and unknown. Human review must settle whether old entrypoint compatibility is required.

Stage 1/2 reports are immutable historical audit evidence and must not be bulk-rewritten during moves. An old-path search is expected to find these reports, this report and any explicitly approved compatibility shim. An allowlist must classify matches individually; do not exclude all docs or all tests merely to get zero matches.

Sixteen scripts have direct imports affected by Stage 2; the other 34 have no directly moving imports. All imports, including unchanged dependencies, are enumerated above. Exact affected ledger:

| Current script and line | Old source module | Proposed canonical source module |
|---|---|---|
| `scripts/build_cardenas_electronegativity_reference.py:5` | `psk_tmd.corpus.cardenas_reference` | `psk_tmd.corpus.electronic.cardenas_reference` |
| `scripts/build_pair_mechanism_labels.py:13` | `psk_tmd.corpus.mechanism_aggregation` | `psk_tmd.corpus.labels.mechanism_aggregation` |
| `scripts/build_pilot_material_band_records.py:13` | `psk_tmd.corpus.band_structured_extraction` | `psk_tmd.corpus.electronic.band_structured_extraction` |
| `scripts/build_pilot_material_band_records.py:16` | `psk_tmd.corpus.material_band_record_builder` | `psk_tmd.corpus.electronic.material_band_record_builder` |
| `scripts/build_pilot_material_band_records.py:19` | `psk_tmd.corpus.pdf_text` | `psk_tmd.corpus.documents.pdf_text` |
| `scripts/build_pilot_pair_band_alignments.py:17` | `psk_tmd.corpus.pair_band_alignment` | `psk_tmd.corpus.electronic.pair_band_alignment` |
| `scripts/compare_electronegativity_references.py:3` | `psk_tmd.corpus.electronegativity_qc` | `psk_tmd.corpus.electronic.electronegativity_qc` |
| `scripts/fetch_pubchem_electronegativity_reference.py:7` | `psk_tmd.corpus.electronegativity` | `psk_tmd.corpus.electronic.electronegativity` |
| `scripts/inspect_mechanism_extraction.py:5` | `psk_tmd.corpus.extraction` | `psk_tmd.corpus.extraction.mechanism` |
| `scripts/inspect_mechanism_extraction.py:8` | `psk_tmd.corpus.passages` | `psk_tmd.corpus.extraction.passages` |
| `scripts/inspect_mechanism_extraction.py:11` | `psk_tmd.corpus.pdf_text` | `psk_tmd.corpus.documents.pdf_text` |
| `scripts/inspect_pilot_band_text.py:9` | `psk_tmd.corpus.pdf_text` | `psk_tmd.corpus.documents.pdf_text` |
| `scripts/inspect_pilot_passages.py:8` | `psk_tmd.corpus.passages` | `psk_tmd.corpus.extraction.passages` |
| `scripts/inspect_pilot_passages.py:13` | `psk_tmd.corpus.pdf_text` | `psk_tmd.corpus.documents.pdf_text` |
| `scripts/preview_compound_electronegativity.py:1` | `psk_tmd.corpus.cardenas_reference` | `psk_tmd.corpus.electronic.cardenas_reference` |
| `scripts/preview_compound_electronegativity.py:4` | `psk_tmd.corpus.compound_electronegativity` | `psk_tmd.corpus.electronic.compound_electronegativity` |
| `scripts/preview_mechanism_records.py:9` | `psk_tmd.corpus.extraction` | `psk_tmd.corpus.extraction.mechanism` |
| `scripts/preview_mechanism_records.py:12` | `psk_tmd.corpus.passages` | `psk_tmd.corpus.extraction.passages` |
| `scripts/preview_mechanism_records.py:15` | `psk_tmd.corpus.pdf_text` | `psk_tmd.corpus.documents.pdf_text` |
| `scripts/preview_mechanism_records.py:18` | `psk_tmd.corpus.mechanism_postprocess` | `psk_tmd.corpus.extraction.mechanism_postprocess` |
| `scripts/preview_pair_candidates.py:7` | `psk_tmd.corpus.pair_extraction` | `psk_tmd.corpus.extraction.pair_extraction` |
| `scripts/preview_pair_candidates.py:8` | `psk_tmd.corpus.passages` | `psk_tmd.corpus.extraction.passages` |
| `scripts/preview_pair_candidates.py:9` | `psk_tmd.corpus.pdf_text` | `psk_tmd.corpus.documents.pdf_text` |
| `scripts/preview_pair_mechanism_aggregation.py:9` | `psk_tmd.corpus.mechanism_aggregation` | `psk_tmd.corpus.labels.mechanism_aggregation` |
| `scripts/preview_pilot_band_extraction.py:10` | `psk_tmd.corpus.band_structured_extraction` | `psk_tmd.corpus.electronic.band_structured_extraction` |
| `scripts/preview_pilot_band_extraction.py:14` | `psk_tmd.corpus.pdf_text` | `psk_tmd.corpus.documents.pdf_text` |
| `scripts/review_pilot_pair_mechanism_labels.py:6` | `psk_tmd.corpus.pair_label_review` | `psk_tmd.corpus.labels.pair_label_review` |
| `scripts/review_pilot_pair_mechanism_labels.py:7` | `psk_tmd.corpus.pair_label_review` | `psk_tmd.corpus.labels.pair_label_review` |
| `scripts/standardize_pilot_material_band_records.py:13` | `psk_tmd.corpus.material_band_calculation` | `psk_tmd.corpus.electronic.material_band_calculation` |

Stage 2's source destinations remain provisional. This script proposal does not add source moves or change the 26-source/28-test count. Script references to builders, storage, common/config/models and discovery/access stay at existing source paths.

Prefer completing each approved source unit first, updating its script import consumers **at their current entrypoints in the same unit**, then relocating scripts byte-for-byte in a separate approved script unit. U1–U7 need not all precede independent discovery/access work, but S4 must wait for its document/electronic dependencies and S5 for its document/extraction/aggregation dependencies. If the researcher changes ordering, the affected-import ledger must be addressed atomically, not deferred until every script has moved.

Stage 2 compatibility wrappers do not replace canonical internal-import updates. extraction.py becomes extraction/mechanism.py with the approved package export policy; retaining both extraction.py and extraction/ is not acceptable. Script entrypoint shims are a distinct question from source import wrappers. None are approved or counted in the proposed 50-file tree.

## 10. Scientific, serialized and frozen-pilot invariants

The accepted project is corpus/label evidence first, then separate MP/CMR material pipelines, features, provenance-aware mapping/integration and leakage-safe ML before experiment selection. This reorganization does not advance project phase or authorize material mapping, acquisition or ML.

Preserve:
- Actual doped/substituted/defective compositions, PSK/TMD roles and pair identities; no ideal-parent collapse or representative-sample selection.
- Sample/condition-specific claims, paper/series/sample/pair provenance and contradictory evidence. Detailed MechanismLabel values remain separate from curated ChargeTransferClass; unresolved ML remains None, with no automatic Z/S mapping.
- Existing PPR/PAIR/MEA/EVD/CND/ACC/AEV identifiers, prefixes, ordering and linkage; JSON schemas, enum values, null handling, output filenames and explicit preview IDs.
- Reported versus calculated band fields, reference scales, pH/sign conventions, eligibility, material roles, stoichiometry, constants, provenance and expected pilot counts. A structural change must not silently fix numerical/scientific issues.
- MP and CMR separation and attribution. Current script grouping is not authorization to merge either source or create new mapping scripts.
- Frozen discovery pilot_v0_1, access pilot_v0_1, electronic/label pilot_v0_3, processed historical pilot and its backup locations. Keep original versus augmented evidence inputs as coded.
- Discovery relevance independent of access. OA-first/repository-first acquisition is permission-aware: CC/OA/HTTP 200 does not establish automated-access permission.

CURRENT_STATE records two automated pilot candidates: ACC-000021 (arXiv) and ACC-000024 (Springer Nature). It records nine resolved eligibility entries, six OA-eligible and two verified PDFs, with seven manual-review outcomes. These are historical reported evidence, not results revalidated by this audit. ACC-000003 Elsevier remains restricted after recorded 403s. Do not run previews as a way to refresh or bypass those decisions.

Human researcher owns scientific/policy decisions, execution permission and commits. The independent scientific-review conversation sets acceptance criteria and reviews evidence. Codex supplies bounded implementation/inspection and does not approve its own scientific conclusions.

## 11. Ordered bounded migration units

Each unit below requires separate approval, reviewed baseline and a stop for review afterward. Ten units account for all 47 proposed moves exactly once. Three retained root scripts are outside move units. Directory creation, tracked file moves, any approved invocation-reference update and validation belong to that unit only. No speculative cleanup.

### S1 — Development logging demonstration (1 scripts)

After common logging baseline review; preserve import-time behavior, never import as smoke test.

- `scripts/demo_logging.py` → `scripts/development/demo_logging.py`.

Static syntax validation after the approved move (proposed, **not run**; parses source without importing/executing it or writing bytecode):

```powershell
python -c "import ast, pathlib; paths = ['scripts/development/demo_logging.py']; [ast.parse(pathlib.Path(p).read_text(encoding='utf-8-sig'), filename=p) for p in paths]; print('parsed_scripts=' + str(len(paths)))"
```

Preserve byte hashes across this script-only move; if an import update is also approved, compare it against the exact Stage 2 ledger and reject every unrelated change. Review the per-script I/O/default/call evidence above. Do not execute a moved script to validate a move.

### S2 — Local reference utilities (2 scripts)

After Stage 2 U5 import updates; preserve CWD-relative reference paths.

- `scripts/build_cardenas_electronegativity_reference.py` → `scripts/references/build_cardenas_electronegativity_reference.py`.
- `scripts/compare_electronegativity_references.py` → `scripts/references/compare_electronegativity_references.py`.

Static syntax validation after the approved move (proposed, **not run**; parses source without importing/executing it or writing bytecode):

```powershell
python -c "import ast, pathlib; paths = ['scripts/references/build_cardenas_electronegativity_reference.py','scripts/references/compare_electronegativity_references.py']; [ast.parse(pathlib.Path(p).read_text(encoding='utf-8-sig'), filename=p) for p in paths]; print('parsed_scripts=' + str(len(paths)))"
```

Preserve byte hashes across this script-only move; if an import update is also approved, compare it against the exact Stage 2 ledger and reject every unrelated change. Review the per-script I/O/default/call evidence above. Do not execute a moved script to validate a move.

### S3 — Live reference fetch entrypoint (1 scripts)

After U5; static-only validation, no PubChem fetch.

- `scripts/fetch_pubchem_electronegativity_reference.py` → `scripts/references/fetch_pubchem_electronegativity_reference.py`.

Static syntax validation after the approved move (proposed, **not run**; parses source without importing/executing it or writing bytecode):

```powershell
python -c "import ast, pathlib; paths = ['scripts/references/fetch_pubchem_electronegativity_reference.py']; [ast.parse(pathlib.Path(p).read_text(encoding='utf-8-sig'), filename=p) for p in paths]; print('parsed_scripts=' + str(len(paths)))"
```

Preserve byte hashes across this script-only move; if an import update is also approved, compare it against the exact Stage 2 ledger and reject every unrelated change. Review the per-script I/O/default/call evidence above. Do not execute a moved script to validate a move.

### S4 — Electronic pilot utilities (6 scripts)

After U1/U5/U6/U7; preserve embedded pairs/formulas and all pilot I/O.

- `scripts/build_pilot_material_band_records.py` → `scripts/electronic/build_pilot_material_band_records.py`.
- `scripts/build_pilot_pair_band_alignments.py` → `scripts/electronic/build_pilot_pair_band_alignments.py`.
- `scripts/inspect_pilot_band_text.py` → `scripts/electronic/inspect_pilot_band_text.py`.
- `scripts/preview_compound_electronegativity.py` → `scripts/electronic/preview_compound_electronegativity.py`.
- `scripts/preview_pilot_band_extraction.py` → `scripts/electronic/preview_pilot_band_extraction.py`.
- `scripts/standardize_pilot_material_band_records.py` → `scripts/electronic/standardize_pilot_material_band_records.py`.

Static syntax validation after the approved move (proposed, **not run**; parses source without importing/executing it or writing bytecode):

```powershell
python -c "import ast, pathlib; paths = ['scripts/electronic/build_pilot_material_band_records.py','scripts/electronic/build_pilot_pair_band_alignments.py','scripts/electronic/inspect_pilot_band_text.py','scripts/electronic/preview_compound_electronegativity.py','scripts/electronic/preview_pilot_band_extraction.py','scripts/electronic/standardize_pilot_material_band_records.py']; [ast.parse(pathlib.Path(p).read_text(encoding='utf-8-sig'), filename=p) for p in paths]; print('parsed_scripts=' + str(len(paths)))"
```

Preserve byte hashes across this script-only move; if an import update is also approved, compare it against the exact Stage 2 ledger and reject every unrelated change. Review the per-script I/O/default/call evidence above. Do not execute a moved script to validate a move.

### S5 — Extraction and aggregation label utilities (6 scripts)

After U1/U2/U3; preserve CLI defaults, extraction exports and evidence identity.

- `scripts/build_pair_mechanism_labels.py` → `scripts/labels/build_pair_mechanism_labels.py`.
- `scripts/inspect_mechanism_extraction.py` → `scripts/labels/inspect_mechanism_extraction.py`.
- `scripts/inspect_pilot_passages.py` → `scripts/labels/inspect_pilot_passages.py`.
- `scripts/preview_mechanism_records.py` → `scripts/labels/preview_mechanism_records.py`.
- `scripts/preview_pair_candidates.py` → `scripts/labels/preview_pair_candidates.py`.
- `scripts/preview_pair_mechanism_aggregation.py` → `scripts/labels/preview_pair_mechanism_aggregation.py`.

Static syntax validation after the approved move (proposed, **not run**; parses source without importing/executing it or writing bytecode):

```powershell
python -c "import ast, pathlib; paths = ['scripts/labels/build_pair_mechanism_labels.py','scripts/labels/inspect_mechanism_extraction.py','scripts/labels/inspect_pilot_passages.py','scripts/labels/preview_mechanism_records.py','scripts/labels/preview_pair_candidates.py','scripts/labels/preview_pair_mechanism_aggregation.py']; [ast.parse(pathlib.Path(p).read_text(encoding='utf-8-sig'), filename=p) for p in paths]; print('parsed_scripts=' + str(len(paths)))"
```

Preserve byte hashes across this script-only move; if an import update is also approved, compare it against the exact Stage 2 ledger and reject every unrelated change. Review the per-script I/O/default/call evidence above. Do not execute a moved script to validate a move.

### S6 — Pilot label-review entrypoint (1 scripts)

HOLD with Stage 2 U4 pending explicit scientific review; preserve local helper and current behavior in a structural move.

- `scripts/review_pilot_pair_mechanism_labels.py` → `scripts/labels/review_pilot_pair_mechanism_labels.py`.

Static syntax validation after the approved move (proposed, **not run**; parses source without importing/executing it or writing bytecode):

```powershell
python -c "import ast, pathlib; paths = ['scripts/labels/review_pilot_pair_mechanism_labels.py']; [ast.parse(pathlib.Path(p).read_text(encoding='utf-8-sig'), filename=p) for p in paths]; print('parsed_scripts=' + str(len(paths)))"
```

Preserve byte hashes across this script-only move; if an import update is also approved, compare it against the exact Stage 2 ledger and reject every unrelated change. Review the per-script I/O/default/call evidence above. Do not execute a moved script to validate a move.

### S7 — Offline discovery utilities (5 scripts)

Independent of source moves; frozen artifacts are inputs/outputs, not validation fixtures to regenerate.

- `scripts/apply_pilot_association_qc.py` → `scripts/discovery/apply_pilot_association_qc.py`.
- `scripts/preview_discovery_execution_plan.py` → `scripts/discovery/preview_discovery_execution_plan.py`.
- `scripts/preview_discovery_queries.py` → `scripts/discovery/preview_discovery_queries.py`.
- `scripts/rescreen_pilot_discovery.py` → `scripts/discovery/rescreen_pilot_discovery.py`.
- `scripts/review_pilot_discovery.py` → `scripts/discovery/review_pilot_discovery.py`.

Static syntax validation after the approved move (proposed, **not run**; parses source without importing/executing it or writing bytecode):

```powershell
python -c "import ast, pathlib; paths = ['scripts/discovery/apply_pilot_association_qc.py','scripts/discovery/preview_discovery_execution_plan.py','scripts/discovery/preview_discovery_queries.py','scripts/discovery/rescreen_pilot_discovery.py','scripts/discovery/review_pilot_discovery.py']; [ast.parse(pathlib.Path(p).read_text(encoding='utf-8-sig'), filename=p) for p in paths]; print('parsed_scripts=' + str(len(paths)))"
```

Preserve byte hashes across this script-only move; if an import update is also approved, compare it against the exact Stage 2 ledger and reject every unrelated change. Review the per-script I/O/default/call evidence above. Do not execute a moved script to validate a move.

### S8 — Live discovery entrypoints (5 scripts)

Independent of source moves; no provider execution, including previews.

- `scripts/preview_combined_discovery.py` → `scripts/discovery/preview_combined_discovery.py`.
- `scripts/preview_crossref_discovery.py` → `scripts/discovery/preview_crossref_discovery.py`.
- `scripts/preview_discovery_runner.py` → `scripts/discovery/preview_discovery_runner.py`.
- `scripts/preview_openalex_discovery.py` → `scripts/discovery/preview_openalex_discovery.py`.
- `scripts/run_pilot_discovery.py` → `scripts/discovery/run_pilot_discovery.py`.

Static syntax validation after the approved move (proposed, **not run**; parses source without importing/executing it or writing bytecode):

```powershell
python -c "import ast, pathlib; paths = ['scripts/discovery/preview_combined_discovery.py','scripts/discovery/preview_crossref_discovery.py','scripts/discovery/preview_discovery_runner.py','scripts/discovery/preview_openalex_discovery.py','scripts/discovery/run_pilot_discovery.py']; [ast.parse(pathlib.Path(p).read_text(encoding='utf-8-sig'), filename=p) for p in paths]; print('parsed_scripts=' + str(len(paths)))"
```

Preserve byte hashes across this script-only move; if an import update is also approved, compare it against the exact Stage 2 ledger and reject every unrelated change. Review the per-script I/O/default/call evidence above. Do not execute a moved script to validate a move.

### S9 — Offline access preparation (14 scripts)

Keep discovery/access/acquisition source boundaries. Preserve policy sequence and recorded licenses.

- `scripts/add_pilot_arxiv_license_evidence.py` → `scripts/access/add_pilot_arxiv_license_evidence.py`.
- `scripts/apply_pilot_acquisition_blockers.py` → `scripts/access/apply_pilot_acquisition_blockers.py`.
- `scripts/apply_pilot_acquisition_decisions.py` → `scripts/access/apply_pilot_acquisition_decisions.py`.
- `scripts/apply_pilot_acquisition_route_proposals.py` → `scripts/access/apply_pilot_acquisition_route_proposals.py`.
- `scripts/apply_pilot_combined_policy_resolution.py` → `scripts/access/apply_pilot_combined_policy_resolution.py`.
- `scripts/apply_pilot_elsevier_api_requests.py` → `scripts/access/apply_pilot_elsevier_api_requests.py`.
- `scripts/apply_pilot_license_policy.py` → `scripts/access/apply_pilot_license_policy.py`.
- `scripts/apply_pilot_oa_acquisition_eligibility.py` → `scripts/access/apply_pilot_oa_acquisition_eligibility.py`.
- `scripts/apply_pilot_openalex_location_classification.py` → `scripts/access/apply_pilot_openalex_location_classification.py`.
- `scripts/apply_pilot_openalex_resolution.py` → `scripts/access/apply_pilot_openalex_resolution.py`.
- `scripts/apply_pilot_provider_identification.py` → `scripts/access/apply_pilot_provider_identification.py`.
- `scripts/apply_pilot_route_refinement.py` → `scripts/access/apply_pilot_route_refinement.py`.
- `scripts/build_pilot_initial_access_records.py` → `scripts/access/build_pilot_initial_access_records.py`.
- `scripts/build_pilot_provider_policy_evidence.py` → `scripts/access/build_pilot_provider_policy_evidence.py`.

Static syntax validation after the approved move (proposed, **not run**; parses source without importing/executing it or writing bytecode):

```powershell
python -c "import ast, pathlib; paths = ['scripts/access/add_pilot_arxiv_license_evidence.py','scripts/access/apply_pilot_acquisition_blockers.py','scripts/access/apply_pilot_acquisition_decisions.py','scripts/access/apply_pilot_acquisition_route_proposals.py','scripts/access/apply_pilot_combined_policy_resolution.py','scripts/access/apply_pilot_elsevier_api_requests.py','scripts/access/apply_pilot_license_policy.py','scripts/access/apply_pilot_oa_acquisition_eligibility.py','scripts/access/apply_pilot_openalex_location_classification.py','scripts/access/apply_pilot_openalex_resolution.py','scripts/access/apply_pilot_provider_identification.py','scripts/access/apply_pilot_route_refinement.py','scripts/access/build_pilot_initial_access_records.py','scripts/access/build_pilot_provider_policy_evidence.py']; [ast.parse(pathlib.Path(p).read_text(encoding='utf-8-sig'), filename=p) for p in paths]; print('parsed_scripts=' + str(len(paths)))"
```

Preserve byte hashes across this script-only move; if an import update is also approved, compare it against the exact Stage 2 ledger and reject every unrelated change. Review the per-script I/O/default/call evidence above. Do not execute a moved script to validate a move.

### S10 — Credential and live access entrypoints (6 scripts)

Static-only checks; no key-read, URL verification, OpenAlex or Elsevier execution.

- `scripts/check_elsevier_api_readiness.py` → `scripts/access/check_elsevier_api_readiness.py`.
- `scripts/preview_elsevier_api_smoke_test.py` → `scripts/access/preview_elsevier_api_smoke_test.py`.
- `scripts/preview_openalex_access_evidence.py` → `scripts/access/preview_openalex_access_evidence.py`.
- `scripts/preview_pilot_url_verification.py` → `scripts/access/preview_pilot_url_verification.py`.
- `scripts/run_pilot_openalex_access.py` → `scripts/access/run_pilot_openalex_access.py`.
- `scripts/run_pilot_url_verification.py` → `scripts/access/run_pilot_url_verification.py`.

Static syntax validation after the approved move (proposed, **not run**; parses source without importing/executing it or writing bytecode):

```powershell
python -c "import ast, pathlib; paths = ['scripts/access/check_elsevier_api_readiness.py','scripts/access/preview_elsevier_api_smoke_test.py','scripts/access/preview_openalex_access_evidence.py','scripts/access/preview_pilot_url_verification.py','scripts/access/run_pilot_openalex_access.py','scripts/access/run_pilot_url_verification.py']; [ast.parse(pathlib.Path(p).read_text(encoding='utf-8-sig'), filename=p) for p in paths]; print('parsed_scripts=' + str(len(paths)))"
```

Preserve byte hashes across this script-only move; if an import update is also approved, compare it against the exact Stage 2 ledger and reject every unrelated change. Review the per-script I/O/default/call evidence above. Do not execute a moved script to validate a move.

## 12. Offline validation plan — commands NOT executed

### Baseline, static and reference checks

First approve a human-managed checkpoint and the specific move map, source/entrypoint compatibility and interpreter. Do not auto-commit the current untracked audit reports. No installation or network command is part of validation.

```powershell
Set-Location -LiteralPath 'D:\PhD\Implement\psk-tmd-ml'
Get-Location
git branch --show-current
git rev-parse HEAD
git status --short --branch --untracked-files=all
git diff --name-status
git diff --cached --name-status
```

After each approved unit, inspect the rename/add/delete list against only that unit; staged moves may require both cached and uncached diffs:

```powershell
git diff --check
git diff --cached --check
git diff --stat
git diff --cached --stat
git diff --name-status --find-renames
git diff --cached --name-status --find-renames
git status --short --branch --untracked-files=all
```

Use the per-unit parsing commands above for all six proposed groups, including the live/credential groups. AST parsing validates syntax only. Do not use py_compile/compileall (bytecode artifacts), import-all or script --help. Check that argparse option strings/defaults, top-level statements, path roots, embedded pilot IDs/formulas, output names and network limits are unchanged by reviewing the move diff against this baseline.

The SHA ledger below enables Get-FileHash comparisons at each new path after a pure script move. If Stage 2 has already changed imports, take a fresh pre-script-move SHA baseline and use this ledger only as the original historical baseline. Do not compare against obsolete hashes and dismiss mismatches.

Exact complete basename search after all moves; inspect both operational and historical matches:

```powershell
$refactorScriptNames = 'add_pilot_arxiv_license_evidence\.py|apply_pilot_acquisition_blockers\.py|apply_pilot_acquisition_decisions\.py|apply_pilot_acquisition_route_proposals\.py|apply_pilot_association_qc\.py|apply_pilot_combined_policy_resolution\.py|apply_pilot_elsevier_api_requests\.py|apply_pilot_license_policy\.py|apply_pilot_oa_acquisition_eligibility\.py|apply_pilot_openalex_location_classification\.py|apply_pilot_openalex_resolution\.py|apply_pilot_provider_identification\.py|apply_pilot_route_refinement\.py|build_cardenas_electronegativity_reference\.py|build_pair_mechanism_labels\.py|build_pilot_initial_access_records\.py|build_pilot_material_band_records\.py|build_pilot_pair_band_alignments\.py|build_pilot_provider_policy_evidence\.py|check_elsevier_api_readiness\.py|check_setup\.py|compare_electronegativity_references\.py|demo_logging\.py|fetch_pubchem_electronegativity_reference\.py|inspect_mechanism_extraction\.py|inspect_pilot_band_text\.py|inspect_pilot_passages\.py|inspect_pilot_v0_2\.py|migrate_pilot_v0_1_to_v0_2\.py|preview_combined_discovery\.py|preview_compound_electronegativity\.py|preview_crossref_discovery\.py|preview_discovery_execution_plan\.py|preview_discovery_queries\.py|preview_discovery_runner\.py|preview_elsevier_api_smoke_test\.py|preview_mechanism_records\.py|preview_openalex_access_evidence\.py|preview_openalex_discovery\.py|preview_pair_candidates\.py|preview_pair_mechanism_aggregation\.py|preview_pilot_band_extraction\.py|preview_pilot_url_verification\.py|rescreen_pilot_discovery\.py|review_pilot_discovery\.py|review_pilot_pair_mechanism_labels\.py|run_pilot_discovery\.py|run_pilot_openalex_access\.py|run_pilot_url_verification\.py|standardize_pilot_material_band_records\.py'
rg -n -o $refactorScriptNames src tests scripts README.md docs configs pyproject.toml .gitignore .gitattributes .idea --glob '*.py' --glob '*.md' --glob '*.toml' --glob '*.xml' --glob '*.iml' --glob '*.json' --glob '*.yml' --glob '*.yaml'
rg -n 'scripts[/\\]|from scripts|import scripts|importlib|runpy|subprocess|sys\.path|chdir' src tests scripts README.md docs configs -g '*.py' -g '*.md' -g '*.toml' -g '*.json' -g '*.yml' -g '*.yaml'
```

For each moved script, distinguish old scripts/name.py from canonical scripts/group/name.py and intentional history. Review concatenated strings and execution configuration, not just direct imports. Reuse Stage 2's exact old-source-module search and allowlist, including the extraction package boundary. rg exit 1 means no matches; exit >1 is a search failure. Never treat a search failure or a truncated output as proof of absence.

### Targeted source tests for script groups

These are supporting tests of library behavior, not complete CLI coverage. No test directly imports or launches scripts in the inspected dependency graph. Passing library tests cannot validate the local label-review shadow helper, all embedded pilot constants, CLI invocation paths or full generated-output equivalence. Data regeneration is not a substitute for tests.

Run the following selections through the guarded harness below only after approval. Paths shown assume Stage 2 source/test moves have completed; discovery/access/common/storage paths stay unchanged. If a group moves earlier, use the exact corresponding current test paths from Stage 2, not guessed mixed paths.

| Script group / units | pytest argument selection after Stage 2 | Key invariants / coverage limit |
|---|---|---|
| development S1 | tests/common/test_logging_utils.py | Library logging; no import-time script execution. |
| references S2/S3 | tests/corpus/electronic/test_cardenas_reference.py tests/corpus/electronic/test_electronegativity.py tests/corpus/electronic/test_electronegativity_qc.py tests/corpus/electronic/test_pubchem_reference_build.py | Embedded/reference payloads, units, missing values; no PubChem HTTP request. |
| electronic S4 | tests/corpus/electronic tests/corpus/documents/test_pdf_text.py | Numeric/sign/reference/role/evidence behavior, synthetic PDF input; no raw-pilot regeneration. |
| labels S5 | tests/corpus/extraction tests/corpus/labels/test_mechanism_aggregation.py tests/corpus/test_builders.py tests/corpus/documents/test_pdf_text.py | Composition/evidence/aggregation linkage; CLI coverage remains static. |
| labels S6 | tests/corpus/labels/test_pair_label_review.py tests/corpus/labels/test_pilot_pair_label_review.py | Source review semantics; local shadowed script function remains a separate untested surface. HOLD applies. |
| discovery S7/S8 | tests/corpus/discovery | Query/dedup/screen/selection plus mocked provider/runner calls; preserve frozen artifacts. |
| access S9/S10 | tests/corpus/access | Evidence/policy/route/eligibility and mocked clients; block dotenv before collection. |
| retained root scripts | tests/corpus/test_storage.py tests/common/test_config.py | Schema/root assumptions; does not authorize historical migration. |

Guarded PowerShell harness, parameterized only by the selection set at the first line. The exact command shown runs the access-group tests; substitute the argument selections above as separate quoted array entries for each group. Use the same approved guard for baseline and post-move tests. It blocks the observed urllib client path and dotenv load, disables external pytest-plugin autoload, and does not claim to sandbox unknown future libraries.

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/access')
$refactorPriorPluginSetting = $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD
try {
    $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD = '1'
    $refactorOfflineCheck = @'
import sys
import dotenv
import urllib.request

def prohibit_network(*args, **kwargs):
    raise RuntimeError("Live network disabled for refactor validation")

dotenv.load_dotenv = lambda *args, **kwargs: False
urllib.request.urlopen = prohibit_network

import pytest
raise SystemExit(pytest.main(sys.argv[1:]))
'@
    $refactorOfflineCheck | python - @refactorTestArgs
    $refactorOfflineExit = $LASTEXITCODE
    Write-Output "pytest_exit=$refactorOfflineExit"
} finally {
    $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD = $refactorPriorPluginSetting
}
```

Collection baseline and after the approved series: set `$refactorTestArgs = @('--collect-only', '-q')` and use that exact harness. Full suite once at the agreed end: `$refactorTestArgs = @('-q')` with the same harness. Do not execute either in this audit. Compare collection counts and node IDs to the approved baseline, allowing only Stage 2's mapped test-path changes; script moves alone should not change test collection. Retain every skip/failure and duplicate-module error. Test/cache/temp files would be created by later tests and require later execution permission.

No passing baseline is claimed. Unknown installed dependencies, a guard-triggered request or a pre-existing failure must be reported with exact command, exit code and relevant stdout/stderr. No automatic installation, live retry, fixture rewrite or disabling assertion is permitted. At most two autonomous fix cycles for an approved substantive implementation failure, then stop; scientific/schema/policy uncertainty goes to human review rather than a guessed fix.

Preserve decision-relevant counts, IDs, file paths, exceptions and test summaries verbatim. If later output is long, use only an approved ignored non-secret log, never full article text, secret values or authorization headers. This audit creates no such log. On usage interruption, save a clearly marked incomplete designated report with exact coverage/pending sections; do not auto-commit.

## 13. Ignore rules and approval boundaries

Existing .gitignore covers data/raw/, data/interim/, .venv/, venv/, .idea/, __pycache__/, *.py[cod], .pytest_cache/, *.log, .env, .env.*, .env.local and .env.*.local. These cover raw articles, interim pilot artifacts, local environments, log files and secret filenames. They do **not** blanket-ignore data/processed/ or data/external/; pilot schema migration and reference-builder outputs may therefore affect tracked/unignored research data. Ignore status is not execution permission, nor a backup strategy. No .env content was opened.

This report authorizes no live acquisition, even for the two recorded automated OA candidates. Any future live permission must specify script, records, request scope and allowed attempts. Elsevier needs a new approved rationale; no retries to bypass 403/rate restrictions. No commits, staging, pushes, branch changes, moves, data deletion or refactoring occur here. The researcher reviews/commits an independently approved bounded unit; no broad repository refactor is inferred.

## 14. Discrepancies and unresolved human-review questions

Observed:
1. README still says Phase 0 and Gold Dataset terminology, while guidance describes the later corpus/access pilot. Do not rewrite it in this audit.
2. Requirements' editable Git commit differs from current HEAD; installed environment is unverified. This is a reproducibility question, not proof of a broken environment.
3. Preview naming conceals live execution. Documentation or explicit dry-run interfaces would be separate behavior/documentation work, not implied by relocation.
4. Stage 2 correctly identifies the review-script import dependency but its runtime helper is locally shadowed. Source-helper tests alone do not cover that script. The disagreement-clearing concern remains unresolved.
5. Historical review scripts and frozen builders intentionally read different pipeline snapshots. Repointing them to the newest data would change behavior.
6. Existing schema migration deletes data and hardcodes scientific transformations; keep it root and restricted.
7. No production downloader script exists among these 50. Proposed access grouping does not change the OA-downloader implementation boundary.

Review decisions before any migration:
- Approve or revise six destination groups, 47 moves and three retained root entrypoints; is omission of an empty acquisition/ folder accepted?
- Must old script file paths continue working for external callers? If so, identify callers and explicitly approve bounded shims or command updates; wrappers are not included in current counts.
- Approve ordering relative to Stage 2 and its extraction/export compatibility policy. Do source U1–U7 precede dependent script units as proposed?
- Resolve/record scientific acceptance authority and disagreement handling for U4/S6; should this held unit remain outside the first approved migration series?
- Confirm the intended historical role of the root migration/inspector and original discovery review. No obsolescence or removal is inferred.
- Approve the interpreter and guarded offline validation baseline, including the known gap in script-level coverage. No raw article or frozen-data regeneration should be needed for structural validation.
- External invocation dependencies and historical ignored-data byte identity remain unverified; provide an existing manifest or invocation inventory if stronger assurance is required.

Stop after review of this report. Do not begin Stage 4.

## 15. Original script SHA-256 ledger

All 50 hashes were freshly verified against the saved inspection before report creation. This ledger is for exact script-content integrity, not generated-data integrity.

| Current script | SHA-256 |
|---|---|
| `scripts/add_pilot_arxiv_license_evidence.py` | 68AF366FD44B007E0A366D092A4E3D8F79F0FC05528830B5E3030C0B01D1C756 |
| `scripts/apply_pilot_acquisition_blockers.py` | 3AE618EBCBF0A8F07A67ED0227B0E000BC95815F8A84DDD06A2667DE47177926 |
| `scripts/apply_pilot_acquisition_decisions.py` | 501B161E7FABBB33E7B11BA0BD1CDA02ACBD1298B352BA6725B0089A0D9C9708 |
| `scripts/apply_pilot_acquisition_route_proposals.py` | 0D2090295527BF46CDFE345E785C42FD39F4ABEB428D7FA11382019B72A1888B |
| `scripts/apply_pilot_association_qc.py` | F989A7BC97ED7A77818D850EE6B9BF92FE5C4FF32276A83DE8F3CF67E49C8C69 |
| `scripts/apply_pilot_combined_policy_resolution.py` | 0A3D2B82D57C9FFA9D53641DA9CC9A67E06C8A11612AFE41D415990E9FD12AEC |
| `scripts/apply_pilot_elsevier_api_requests.py` | 3A9F2683FB77B034D8A2E3D4D336B4D579DD6F57A3AD8D6B33572A75420F4766 |
| `scripts/apply_pilot_license_policy.py` | 315E8F376068E941F544ACC0FFEF81D43D17E5ADB86D5A81D60F2D72DFF0214C |
| `scripts/apply_pilot_oa_acquisition_eligibility.py` | 463F0F4812BD5238E66F351821928EA29AA1271C5E8FEBDC138BEE80FB5ABAE4 |
| `scripts/apply_pilot_openalex_location_classification.py` | C43734A95A81CD3B1D55222BB95494786264E115AEE1F0BC91B0D7BD3E4A3C53 |
| `scripts/apply_pilot_openalex_resolution.py` | ACF31BFE3541BC2FE8F2F04756205BE271B9F243C66CFFDED2111DC2BDC7708D |
| `scripts/apply_pilot_provider_identification.py` | D1EF06EB5C7F93658E62BEFD2DE1A68473742B5692FBDBE2AB3066CC49661905 |
| `scripts/apply_pilot_route_refinement.py` | 0EAB4B66A9EABEB32083370E83AAE5A363D355E1D56215568E4DC7FF1A9CB6E7 |
| `scripts/build_cardenas_electronegativity_reference.py` | A04C9D14091543C9D7246538567F05259A5CF1E15EA98FD5C52CA4204A47A8EF |
| `scripts/build_pair_mechanism_labels.py` | 271376C94E54D00448664C86E1D6A09DCFFC8E2E934AEF601FBCC9FC44A9106E |
| `scripts/build_pilot_initial_access_records.py` | 15C0E1788A9C8414E95E23B950A59755B625EC815A3B91DD6E6BD50DEBB267D8 |
| `scripts/build_pilot_material_band_records.py` | 47F9B4029F2D269BEF232B96F8F7214BC1E74E0E608125A00AAD053CC957150C |
| `scripts/build_pilot_pair_band_alignments.py` | CE88A388C475E0C35D0B52A543FBD7C115214BE8F6922F32AD2EB5B9BDB9CB1C |
| `scripts/build_pilot_provider_policy_evidence.py` | A6E793BB821E543DB107F449534E7F63B155359B4D5FE9006D146DA4B9930E60 |
| `scripts/check_elsevier_api_readiness.py` | BE2936FAFAEC2F925AC77155B0F9D602049D4E52D080E44BCE6F464B81FB8D74 |
| `scripts/check_setup.py` | 980500C41F78693B5836639873DC23288DFFE031309409269A08CF9698B9F619 |
| `scripts/compare_electronegativity_references.py` | 331A5D55951F49E0932A0256ECC69B9AE38B321DE383D318E6176A6C98B751E6 |
| `scripts/demo_logging.py` | 00231DF539286684A1F1E4917DDAA2F09CF0B971D6A5041FD5F09A34F8C697F1 |
| `scripts/fetch_pubchem_electronegativity_reference.py` | F3628B463B7FF4D6D1A9D4A0888024838FEF7D7EF9C2F853D3E5872B7F85D89D |
| `scripts/inspect_mechanism_extraction.py` | 1569C95612C6DE193ADE01693C5F1830FE328ACE0AC06EB3D172B41B6E6F75E0 |
| `scripts/inspect_pilot_band_text.py` | 900352332E0E2EF19E025608D0E6BB5FBAC83B263830D3EB1DD23EF8897F4B9D |
| `scripts/inspect_pilot_passages.py` | 95889522A4D6978174313846C8508C954C9D9974036001CC50A7689EC1C9D7F2 |
| `scripts/inspect_pilot_v0_2.py` | 122C3C6B2197CD34F4B5E2DBBDD880932713B78A3400899CC373B5360D9404AD |
| `scripts/migrate_pilot_v0_1_to_v0_2.py` | 5C6F638B563A0D53CE791440CDD65D7E07B58FDC135A200B345B4FC36DA7BE7B |
| `scripts/preview_combined_discovery.py` | 75E50A924936C4E1835797A4243B30CAA2B64364F479A93531966C24C1A10CD4 |
| `scripts/preview_compound_electronegativity.py` | 0C8B926787989A4D1EFED5C269B7E29ED771A49D8B785B780E05B59BFCE60E52 |
| `scripts/preview_crossref_discovery.py` | 20F22676D2E18147958A2E2EA576F57EB199255514C13E5A826D8EC1B8A783C9 |
| `scripts/preview_discovery_execution_plan.py` | 049336F72955FB40CAE92CC14B8D97D9E5B645901F1E8CE473CD9FA149A2ABF8 |
| `scripts/preview_discovery_queries.py` | AE3417183AB0854A6C1D2BD9BE6B1D5725D255286DEDB095995F6408F762D0BB |
| `scripts/preview_discovery_runner.py` | D142207C96E26074B7701B7CC6B43214306D32BC093248B11638C23B68D47C65 |
| `scripts/preview_elsevier_api_smoke_test.py` | 0CBD088309718D55FFB5AB282BD272F744BDB02BFE0F6B60DC49CCB26139E16C |
| `scripts/preview_mechanism_records.py` | 3A1FBA496728C9509097103C7AE2191BFF3F5C824F6C64318F0CB73508E9342B |
| `scripts/preview_openalex_access_evidence.py` | E3BD7010F998EB88B8EC0994CAC81307CE90E2CE897568897993D1E094AE2F5D |
| `scripts/preview_openalex_discovery.py` | D6E6DD35914440BD8BD0C627D082D01E2D8076106BD697E0F09569D2F794E45C |
| `scripts/preview_pair_candidates.py` | 89C01FC9FBC596B656972DF7181EED2CD845179AFED6ED14E5949FEAEC22C468 |
| `scripts/preview_pair_mechanism_aggregation.py` | 4D6E3199D23724C44C19C366DD2CDB884033AE0FAFEDAE6934E91E53AA329563 |
| `scripts/preview_pilot_band_extraction.py` | 50A2F27F9FB4CB5E7BA3DEE10B04E4EEA55AD19280648829802B5ED1F79C2B79 |
| `scripts/preview_pilot_url_verification.py` | D5F77B0D2EB4E44662E2C58081D0E7F9FF3D41A5D906DAF7C0EBABCFDD297F1A |
| `scripts/rescreen_pilot_discovery.py` | 5B7EB163F3E18D0182E0FB2C982E55E331375872B2BF3F36C39F95233A91F6AE |
| `scripts/review_pilot_discovery.py` | AA7B0015F6F70F10E679B3221B071D6B03C25A19B87D95CD418D8A76D5F86D48 |
| `scripts/review_pilot_pair_mechanism_labels.py` | BEEAA910489FB5F3BA70DF42AAF555643F8031C11CCEBD44C494180FAB7CA540 |
| `scripts/run_pilot_discovery.py` | 66B2037CA909237BEE550B60A77E133E1F842763C272B1B7C2FD718F99CC5DA4 |
| `scripts/run_pilot_openalex_access.py` | 075BB0B0DA2C5787EC904C2C4D2EACA4823CA5594269E876B259487385CBEDBA |
| `scripts/run_pilot_url_verification.py` | C9A90D76AAB5899DBDF6E870085D60B2B12A3E498AD42FE2C79230051493A6C7 |
| `scripts/standardize_pilot_material_band_records.py` | 1C670844628B522F4BA089ED508DF44CB7327FF894E85A833B36688BEE5B1A50 |

## 16. Completion verification

Coverage: 50/50 complete bodies inspected, exact current/proposed paths mapped, imports/I/O/path assumptions/side effects/restrictions/references/risks recorded. Proposed moves: 47; retained: 3; direct Stage 2 import consumers: 16; live scripts: 11; bounded units: 10. No omissions or pending script-analysis sections. Human decisions above remain pending; implementation is not started.

Final verification after creation: all 206 source/test/script hashes and both prior report hashes still match the pre-write snapshot. `git diff --name-status` and `git diff --cached --name-status` returned no output (exit 0). Only the designated Stage 3 report was created in this task; no project code, test, script, configuration, credential or research-data file was modified. No tests/project scripts or live calls ran.

Exact final `git status --short --branch --untracked-files=all` (exit 0):

```text
## main...origin/main [ahead 1]
?? docs/codex/refactor_audit/01_repository_baseline.md
?? docs/codex/refactor_audit/02_source_test_dependencies.md
?? docs/codex/refactor_audit/03_script_dependencies.md
```

Stage 3 is complete. Stop for human review; Stage 4 and all refactoring remain unstarted.



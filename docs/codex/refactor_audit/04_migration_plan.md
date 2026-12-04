# Coordinated migration plan — Stage 4 of 4

**COMPLETE — planning only. No file moves are approved.**

Repository: `D:\PhD\Implement\psk-tmd-ml`. Date: 2026-09-24.

This plan consolidates the completed Stage 1 baseline, Stage 2 source/test dependency audit and Stage 3 script audit. It does not regenerate those inventories, redo the dependency audit, rewrite historical reports, execute a validation baseline or authorize refactoring.

Status vocabulary:
- **APPROVED** means an explicit existing user/guidance constraint or this report-only task. It never means a move is approved.
- **PROVISIONAL** means an architecture, move, validation procedure or compatibility option requiring a new explicit human decision.
- **ON HOLD** means a unit cannot proceed pending human review. Label-review source/tests and script are held.
- **No execution, move, wrapper, initializer, commit or branch creation is approved by this document.**

## A. Baseline

### A1. Verified repository and Git state — APPROVED inspection scope

Working directory: `D:\PhD\Implement\psk-tmd-ml`. Git branch: `main`. HEAD:

```text
9f2544bdeea65eb1907b227adf7eca12e53fe5f9
```

Exact initial `git status --untracked-files=all` (exit 0):

```text
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	docs/codex/refactor_audit/01_repository_baseline.md
	docs/codex/refactor_audit/02_source_test_dependencies.md
	docs/codex/refactor_audit/03_script_dependencies.md

nothing added to commit but untracked files present (use "git add" to track)
```

Both `git diff --name-status` and `git diff --cached --name-status` returned no output. The branch's ahead count uses the existing local origin/main reference; no fetch occurred.

Verification reused saved mappings/hashes: **79 source, 77 test, 50 script Python files; zero missing, added or mismatched files**. All 156 source/test content hashes equal the saved Stage 2 inspection hashes carried into Stage 3; all 50 script hashes equal the saved Stage 3 report ledger. The exact mappings in Stage 2 and Stage 3 agree with the saved structured ledgers. The original Stage 1 path inventory agrees. Counts include package initializers, not collected test-case counts. No inventory was regenerated as a new audit deliverable.

Stage 2's report records successful per-file hash verification but does not print all 156 hashes. This resumed session retains those actual inspection hashes; they were compared directly with current files. For future independent resumption, checkpoint F must persist an approved durable hash manifest rather than depend on session memory.

All three prior reports exist and state completion. Stage 4 did not exist before this task. Prior reports' pre-write SHA-256:

| Report | SHA-256 |
|---|---|
| `docs/codex/refactor_audit/01_repository_baseline.md` | B04617CB0215E8379EAC82322FF1FABBB701D8D3C5630F60C71AF63AFD58D5D1 |
| `docs/codex/refactor_audit/02_source_test_dependencies.md` | 7FFE64884E93516810A777496A1D9F6C4B1DB6E107AB0A73B417F7833D608A1A |
| `docs/codex/refactor_audit/03_script_dependencies.md` | 510CE12EC3D1DC59BC60615F68BF7A50DC91048C814609F31C05820DBEB5ED37 |

No unexpected tracked source/test/script/configuration/data change was observed. This verifies the static code baseline; it does not establish a passing runtime baseline. Historical ignored-data byte identity cannot be reconstructed without a prior manifest. No research-data contents or secrets were inspected here; protected-data hashing belongs to the separately approved future checkpoint F. Do not confuse that pending runtime/data checkpoint with evidence of a detected code modification.

### A2. Exact guidance and prior reports read

- `AGENTS.md`
- `docs/codex/PROJECT_CONTEXT.md`
- `docs/codex/SCIENTIFIC_RULES.md`
- `docs/codex/CURRENT_STATE.md`
- `docs/codex/WORKFLOW_PROTOCOL.md`
- `docs/codex/REFACTORING_RULES.md`
- `docs/codex/refactor_audit/01_repository_baseline.md`
- `docs/codex/refactor_audit/02_source_test_dependencies.md`
- `docs/codex/refactor_audit/03_script_dependencies.md`

Stage 2's complete static import ledger, compatibility definition inventory and source/test maps remain the detailed dependency authority. Stage 3 sections 6–9 provide the detailed per-script I/O, side effects, path assumptions and reference ledger; sections 11–12 provide its provisional units and guard.

A large combined read did not deliver all Stage 3 text; it was discarded as a complete read and replaced by four bounded reads whose combined length matched the actual file (225,729 characters; all 50 script entries). No source or report discrepancy was inferred from incomplete tool output.

Additional reads were narrowly limited to evaluating the validation guard and fixtures: credential/Elsevier tests, URL/OpenAlex runner and discovery mock references, logging/configuration tests, storage/PDF fixtures and XML/reference-QC temp-file references. These reads resolve task 10; they are not a repeated dependency audit. No project module was imported.

### A3. Reconciled totals

| Area | Existing | Proposed existing-file moves | Retained paths | Moves ON HOLD | Additional initializers |
|---|---:|---:|---:|---:|---:|
| src/ | 79 | 26 | 53 | 1 | 4 |
| tests/ | 77 | 28 | 49 | 2 | 4 |
| scripts/ | 50 | 47 | 3 | 1 | 0 |
| Total | 206 | 101 | 105 | 4 | 8 |

The full conditional plan contains 101 moves, including four held files. The non-held proposal contains **97 moves: 25 source, 26 tests, 46 scripts**. Held files stay at their current paths until the human releases both relevant units. All moves, including non-held ones, remain unapproved.

The canonical minimal final counts would be 83 source, 81 tests, 50 scripts = 214 Python files after eight new initializers. Optional wrappers/shims are excluded from those counts. No initializer or wrapper exists merely because it appears in this plan.

## B. Final tree — PROVISIONAL, conditional on approval and release of holds

### B1. Architecture reconciliation

Preserve common/, corpus/, materials/, ml/ and existing corpus/discovery/, corpus/access/, corpus/acquisition/ boundaries and contracts. Add only the four source/test groups justified in Stage 2: documents, extraction, labels, electronic. Keep corpus/builders.py and corpus/storage.py flat; their cross-layer responsibilities do not justify splitting them.

Scripts are operational entrypoints, not a second library architecture. Stage 3's six groups are retained: discovery, access, labels, electronic, references, development. No scripts/acquisition/ is created: existing acquisition-named scripts prepare access decisions and request specifications; no production downloader script was found. No speculative MP/CMR/modeling or future-stage directory is introduced.

Keep scripts/check_setup.py, scripts/inspect_pilot_v0_2.py and scripts/migrate_pilot_v0_1_to_v0_2.py at root. Two historical scripts derive root from their own __file__ depth, and the migration deletes an old data file. Root retention is a proposed placement, never execution permission.

The following complete Python tree is derived directly from the saved exact maps, not a new directory inventory. It shows the eventual conditional destinations. **While ON HOLD, pair_label_review.py, its two tests and review_pilot_pair_mechanism_labels.py remain at their current paths in C.** Do not create duplicate implementations at both positions.

```text
scripts/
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
    check_setup.py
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
    inspect_pilot_v0_2.py
    labels/
        build_pair_mechanism_labels.py
        inspect_mechanism_extraction.py
        inspect_pilot_passages.py
        preview_mechanism_records.py
        preview_pair_candidates.py
        preview_pair_mechanism_aggregation.py
        review_pilot_pair_mechanism_labels.py
    migrate_pilot_v0_1_to_v0_2.py
    references/
        build_cardenas_electronegativity_reference.py
        compare_electronegativity_references.py
        fetch_pubchem_electronegativity_reference.py
src/
    psk_tmd/
        __init__.py
        common/
            __init__.py
            config.py
            constants.py
            exceptions.py
            identifiers.py
            logging_utils.py
            models.py
            text_utils.py
        corpus/
            __init__.py
            access/
                __init__.py
                acquisition_blockers.py
                acquisition_decision.py
                builders.py
                combined_policy.py
                credentials.py
                elsevier_api.py
                elsevier_api_client.py
                evidence.py
                license.py
                license_policy.py
                location.py
                models.py
                oa_eligibility.py
                openalex.py
                openalex_resolution.py
                openalex_runner.py
                policy.py
                policy_evidence.py
                provider.py
                resolution.py
                route_proposal.py
                route_refinement.py
                url_verification.py
                verified_resolution.py
            acquisition/
                __init__.py
            builders.py
            discovery/
                __init__.py
                association.py
                candidates.py
                crossref.py
                deduplication.py
                execution_plan.py
                material_signals.py
                models.py
                openalex.py
                query_strategy.py
                runner.py
                screening.py
                selection.py
            documents/
                __init__.py
                document.py
                pdf_text.py
                sections.py
                xml_text.py
            electronic/
                __init__.py
                band_calculation.py
                band_candidates.py
                band_claim_context.py
                band_claims.py
                band_material_assignment.py
                band_reference.py
                band_structured_extraction.py
                cardenas_reference.py
                compound_electronegativity.py
                electronegativity.py
                electronegativity_qc.py
                material_band_calculation.py
                material_band_record_builder.py
                pair_band_alignment.py
            extraction/
                __init__.py
                consistency.py
                context.py
                mechanism.py
                mechanism_postprocess.py
                pair_extraction.py
                passages.py
            labels/
                __init__.py
                mechanism_aggregation.py
                pair_label_review.py
            storage.py
        materials/
            __init__.py
        ml/
            __init__.py
tests/
    common/
        test_config.py
        test_constants.py
        test_exceptions.py
        test_identifiers.py
        test_logging_utils.py
        test_models.py
        test_project.py
        test_text_utils.py
    corpus/
        access/
            __init__.py
            test_acquisition_blockers.py
            test_acquisition_decision.py
            test_builders.py
            test_combined_policy.py
            test_credentials.py
            test_elsevier_api.py
            test_elsevier_api_client.py
            test_evidence.py
            test_license.py
            test_license_policy.py
            test_location.py
            test_models.py
            test_oa_eligibility.py
            test_openalex.py
            test_openalex_resolution.py
            test_openalex_runner.py
            test_policy.py
            test_policy_evidence.py
            test_provider.py
            test_resolution.py
            test_route_proposal.py
            test_route_refinement.py
            test_url_verification.py
            test_verified_resolution.py
        acquisition/
            __init__.py
        discovery/
            __init__.py
            test_association.py
            test_candidates.py
            test_crossref.py
            test_deduplication.py
            test_execution_plan.py
            test_material_signals.py
            test_models.py
            test_openalex.py
            test_query_strategy.py
            test_runner.py
            test_screening.py
            test_selection.py
        documents/
            __init__.py
            test_pdf_text.py
            test_sections.py
            test_xml_text.py
        electronic/
            __init__.py
            test_band_calculation.py
            test_band_candidates.py
            test_band_claim_context.py
            test_band_claims.py
            test_band_material_assignment.py
            test_band_reference.py
            test_band_structured_extraction.py
            test_cardenas_reference.py
            test_compound_electronegativity.py
            test_compound_electronegativity_real.py
            test_electronegativity.py
            test_electronegativity_qc.py
            test_material_band_calculation.py
            test_material_band_record_builder.py
            test_pair_band_alignment.py
            test_pubchem_reference_build.py
        extraction/
            __init__.py
            test_consistency.py
            test_context.py
            test_mechanism.py
            test_mechanism_postprocess.py
            test_pair_extraction.py
            test_passages.py
        labels/
            __init__.py
            test_mechanism_aggregation.py
            test_pair_label_review.py
            test_pilot_pair_label_review.py
        test_builders.py
        test_storage.py
```

This tree deliberately excludes optional compatibility modules and all non-Python/data/cache files; their absence from this presentation is not permission to move/delete them.

## C. Complete coordinated map

Every one of the 206 existing Python files is represented exactly once. Current/proposed paths are repository-relative and exact. No module is split. A retained path can still require an import-only update in D. Source/test symbol-level details stay in Stage 2; script behavior/I/O details stay in Stage 3.

“RETAIN” is a provisional keep-in-place disposition, not a move. Explicitly protected broad boundaries remain APPROVED constraints. The touch column identifies source units allowed to update existing import references only; D supplies exact consumers and modules. All other content is frozen for these structural units.

| ID | Current path | Conditional destination | Move unit / status | Import-only touch units |
|---|---|---|---|---|
| C001 | `src/psk_tmd/__init__.py` | `src/psk_tmd/__init__.py` | RETAIN / PROVISIONAL retention | None |
| C002 | `src/psk_tmd/common/__init__.py` | `src/psk_tmd/common/__init__.py` | RETAIN / PROVISIONAL retention | None |
| C003 | `src/psk_tmd/common/config.py` | `src/psk_tmd/common/config.py` | RETAIN / PROVISIONAL retention | None |
| C004 | `src/psk_tmd/common/constants.py` | `src/psk_tmd/common/constants.py` | RETAIN / PROVISIONAL retention | None |
| C005 | `src/psk_tmd/common/exceptions.py` | `src/psk_tmd/common/exceptions.py` | RETAIN / PROVISIONAL retention | None |
| C006 | `src/psk_tmd/common/identifiers.py` | `src/psk_tmd/common/identifiers.py` | RETAIN / PROVISIONAL retention | None |
| C007 | `src/psk_tmd/common/logging_utils.py` | `src/psk_tmd/common/logging_utils.py` | RETAIN / PROVISIONAL retention | None |
| C008 | `src/psk_tmd/common/models.py` | `src/psk_tmd/common/models.py` | RETAIN / PROVISIONAL retention | None |
| C009 | `src/psk_tmd/common/text_utils.py` | `src/psk_tmd/common/text_utils.py` | RETAIN / PROVISIONAL retention | None |
| C010 | `src/psk_tmd/corpus/__init__.py` | `src/psk_tmd/corpus/__init__.py` | RETAIN / PROVISIONAL retention | None |
| C011 | `src/psk_tmd/corpus/band_calculation.py` | `src/psk_tmd/corpus/electronic/band_calculation.py` | U5 / PROVISIONAL | None |
| C012 | `src/psk_tmd/corpus/band_candidates.py` | `src/psk_tmd/corpus/electronic/band_candidates.py` | U6 / PROVISIONAL | None |
| C013 | `src/psk_tmd/corpus/band_claim_context.py` | `src/psk_tmd/corpus/electronic/band_claim_context.py` | U6 / PROVISIONAL | None |
| C014 | `src/psk_tmd/corpus/band_claims.py` | `src/psk_tmd/corpus/electronic/band_claims.py` | U6 / PROVISIONAL | U6 |
| C015 | `src/psk_tmd/corpus/band_material_assignment.py` | `src/psk_tmd/corpus/electronic/band_material_assignment.py` | U6 / PROVISIONAL | U6 |
| C016 | `src/psk_tmd/corpus/band_reference.py` | `src/psk_tmd/corpus/electronic/band_reference.py` | U5 / PROVISIONAL | None |
| C017 | `src/psk_tmd/corpus/band_structured_extraction.py` | `src/psk_tmd/corpus/electronic/band_structured_extraction.py` | U6 / PROVISIONAL | U6 |
| C018 | `src/psk_tmd/corpus/builders.py` | `src/psk_tmd/corpus/builders.py` | RETAIN / PROVISIONAL retention | U2, U3 |
| C019 | `src/psk_tmd/corpus/cardenas_reference.py` | `src/psk_tmd/corpus/electronic/cardenas_reference.py` | U5 / PROVISIONAL | None |
| C020 | `src/psk_tmd/corpus/compound_electronegativity.py` | `src/psk_tmd/corpus/electronic/compound_electronegativity.py` | U5 / PROVISIONAL | None |
| C021 | `src/psk_tmd/corpus/consistency.py` | `src/psk_tmd/corpus/extraction/consistency.py` | U2 / PROVISIONAL | None |
| C022 | `src/psk_tmd/corpus/context.py` | `src/psk_tmd/corpus/extraction/context.py` | U2 / PROVISIONAL | U1 |
| C023 | `src/psk_tmd/corpus/document.py` | `src/psk_tmd/corpus/documents/document.py` | U1 / PROVISIONAL | None |
| C024 | `src/psk_tmd/corpus/electronegativity_qc.py` | `src/psk_tmd/corpus/electronic/electronegativity_qc.py` | U5 / PROVISIONAL | U5 |
| C025 | `src/psk_tmd/corpus/electronegativity.py` | `src/psk_tmd/corpus/electronic/electronegativity.py` | U5 / PROVISIONAL | None |
| C026 | `src/psk_tmd/corpus/extraction.py` | `src/psk_tmd/corpus/extraction/mechanism.py` | U2 / PROVISIONAL | U2 |
| C027 | `src/psk_tmd/corpus/material_band_calculation.py` | `src/psk_tmd/corpus/electronic/material_band_calculation.py` | U7 / PROVISIONAL | U5 |
| C028 | `src/psk_tmd/corpus/material_band_record_builder.py` | `src/psk_tmd/corpus/electronic/material_band_record_builder.py` | U6 / PROVISIONAL | U6 |
| C029 | `src/psk_tmd/corpus/mechanism_aggregation.py` | `src/psk_tmd/corpus/labels/mechanism_aggregation.py` | U3 / PROVISIONAL | None |
| C030 | `src/psk_tmd/corpus/mechanism_postprocess.py` | `src/psk_tmd/corpus/extraction/mechanism_postprocess.py` | U2 / PROVISIONAL | U2, U1 |
| C031 | `src/psk_tmd/corpus/pair_band_alignment.py` | `src/psk_tmd/corpus/electronic/pair_band_alignment.py` | U7 / PROVISIONAL | None |
| C032 | `src/psk_tmd/corpus/pair_extraction.py` | `src/psk_tmd/corpus/extraction/pair_extraction.py` | U2 / PROVISIONAL | U2 |
| C033 | `src/psk_tmd/corpus/pair_label_review.py` | `src/psk_tmd/corpus/labels/pair_label_review.py` | U4 / ON HOLD | None |
| C034 | `src/psk_tmd/corpus/passages.py` | `src/psk_tmd/corpus/extraction/passages.py` | U2 / PROVISIONAL | U1 |
| C035 | `src/psk_tmd/corpus/pdf_text.py` | `src/psk_tmd/corpus/documents/pdf_text.py` | U1 / PROVISIONAL | U1 |
| C036 | `src/psk_tmd/corpus/sections.py` | `src/psk_tmd/corpus/documents/sections.py` | U1 / PROVISIONAL | U1 |
| C037 | `src/psk_tmd/corpus/storage.py` | `src/psk_tmd/corpus/storage.py` | RETAIN / PROVISIONAL retention | None |
| C038 | `src/psk_tmd/corpus/xml_text.py` | `src/psk_tmd/corpus/documents/xml_text.py` | U1 / PROVISIONAL | U1 |
| C039 | `src/psk_tmd/corpus/access/__init__.py` | `src/psk_tmd/corpus/access/__init__.py` | RETAIN / PROVISIONAL retention | None |
| C040 | `src/psk_tmd/corpus/access/acquisition_blockers.py` | `src/psk_tmd/corpus/access/acquisition_blockers.py` | RETAIN / PROVISIONAL retention | None |
| C041 | `src/psk_tmd/corpus/access/acquisition_decision.py` | `src/psk_tmd/corpus/access/acquisition_decision.py` | RETAIN / PROVISIONAL retention | None |
| C042 | `src/psk_tmd/corpus/access/builders.py` | `src/psk_tmd/corpus/access/builders.py` | RETAIN / PROVISIONAL retention | None |
| C043 | `src/psk_tmd/corpus/access/combined_policy.py` | `src/psk_tmd/corpus/access/combined_policy.py` | RETAIN / PROVISIONAL retention | None |
| C044 | `src/psk_tmd/corpus/access/credentials.py` | `src/psk_tmd/corpus/access/credentials.py` | RETAIN / PROVISIONAL retention | None |
| C045 | `src/psk_tmd/corpus/access/elsevier_api_client.py` | `src/psk_tmd/corpus/access/elsevier_api_client.py` | RETAIN / PROVISIONAL retention | None |
| C046 | `src/psk_tmd/corpus/access/elsevier_api.py` | `src/psk_tmd/corpus/access/elsevier_api.py` | RETAIN / PROVISIONAL retention | None |
| C047 | `src/psk_tmd/corpus/access/evidence.py` | `src/psk_tmd/corpus/access/evidence.py` | RETAIN / PROVISIONAL retention | None |
| C048 | `src/psk_tmd/corpus/access/license_policy.py` | `src/psk_tmd/corpus/access/license_policy.py` | RETAIN / PROVISIONAL retention | None |
| C049 | `src/psk_tmd/corpus/access/license.py` | `src/psk_tmd/corpus/access/license.py` | RETAIN / PROVISIONAL retention | None |
| C050 | `src/psk_tmd/corpus/access/location.py` | `src/psk_tmd/corpus/access/location.py` | RETAIN / PROVISIONAL retention | None |
| C051 | `src/psk_tmd/corpus/access/models.py` | `src/psk_tmd/corpus/access/models.py` | RETAIN / PROVISIONAL retention | None |
| C052 | `src/psk_tmd/corpus/access/oa_eligibility.py` | `src/psk_tmd/corpus/access/oa_eligibility.py` | RETAIN / PROVISIONAL retention | None |
| C053 | `src/psk_tmd/corpus/access/openalex_resolution.py` | `src/psk_tmd/corpus/access/openalex_resolution.py` | RETAIN / PROVISIONAL retention | None |
| C054 | `src/psk_tmd/corpus/access/openalex_runner.py` | `src/psk_tmd/corpus/access/openalex_runner.py` | RETAIN / PROVISIONAL retention | None |
| C055 | `src/psk_tmd/corpus/access/openalex.py` | `src/psk_tmd/corpus/access/openalex.py` | RETAIN / PROVISIONAL retention | None |
| C056 | `src/psk_tmd/corpus/access/policy_evidence.py` | `src/psk_tmd/corpus/access/policy_evidence.py` | RETAIN / PROVISIONAL retention | None |
| C057 | `src/psk_tmd/corpus/access/policy.py` | `src/psk_tmd/corpus/access/policy.py` | RETAIN / PROVISIONAL retention | None |
| C058 | `src/psk_tmd/corpus/access/provider.py` | `src/psk_tmd/corpus/access/provider.py` | RETAIN / PROVISIONAL retention | None |
| C059 | `src/psk_tmd/corpus/access/resolution.py` | `src/psk_tmd/corpus/access/resolution.py` | RETAIN / PROVISIONAL retention | None |
| C060 | `src/psk_tmd/corpus/access/route_proposal.py` | `src/psk_tmd/corpus/access/route_proposal.py` | RETAIN / PROVISIONAL retention | None |
| C061 | `src/psk_tmd/corpus/access/route_refinement.py` | `src/psk_tmd/corpus/access/route_refinement.py` | RETAIN / PROVISIONAL retention | None |
| C062 | `src/psk_tmd/corpus/access/url_verification.py` | `src/psk_tmd/corpus/access/url_verification.py` | RETAIN / PROVISIONAL retention | None |
| C063 | `src/psk_tmd/corpus/access/verified_resolution.py` | `src/psk_tmd/corpus/access/verified_resolution.py` | RETAIN / PROVISIONAL retention | None |
| C064 | `src/psk_tmd/corpus/acquisition/__init__.py` | `src/psk_tmd/corpus/acquisition/__init__.py` | RETAIN / PROVISIONAL retention | None |
| C065 | `src/psk_tmd/corpus/discovery/__init__.py` | `src/psk_tmd/corpus/discovery/__init__.py` | RETAIN / PROVISIONAL retention | None |
| C066 | `src/psk_tmd/corpus/discovery/association.py` | `src/psk_tmd/corpus/discovery/association.py` | RETAIN / PROVISIONAL retention | None |
| C067 | `src/psk_tmd/corpus/discovery/candidates.py` | `src/psk_tmd/corpus/discovery/candidates.py` | RETAIN / PROVISIONAL retention | None |
| C068 | `src/psk_tmd/corpus/discovery/crossref.py` | `src/psk_tmd/corpus/discovery/crossref.py` | RETAIN / PROVISIONAL retention | None |
| C069 | `src/psk_tmd/corpus/discovery/deduplication.py` | `src/psk_tmd/corpus/discovery/deduplication.py` | RETAIN / PROVISIONAL retention | None |
| C070 | `src/psk_tmd/corpus/discovery/execution_plan.py` | `src/psk_tmd/corpus/discovery/execution_plan.py` | RETAIN / PROVISIONAL retention | None |
| C071 | `src/psk_tmd/corpus/discovery/material_signals.py` | `src/psk_tmd/corpus/discovery/material_signals.py` | RETAIN / PROVISIONAL retention | None |
| C072 | `src/psk_tmd/corpus/discovery/models.py` | `src/psk_tmd/corpus/discovery/models.py` | RETAIN / PROVISIONAL retention | None |
| C073 | `src/psk_tmd/corpus/discovery/openalex.py` | `src/psk_tmd/corpus/discovery/openalex.py` | RETAIN / PROVISIONAL retention | None |
| C074 | `src/psk_tmd/corpus/discovery/query_strategy.py` | `src/psk_tmd/corpus/discovery/query_strategy.py` | RETAIN / PROVISIONAL retention | None |
| C075 | `src/psk_tmd/corpus/discovery/runner.py` | `src/psk_tmd/corpus/discovery/runner.py` | RETAIN / PROVISIONAL retention | None |
| C076 | `src/psk_tmd/corpus/discovery/screening.py` | `src/psk_tmd/corpus/discovery/screening.py` | RETAIN / PROVISIONAL retention | None |
| C077 | `src/psk_tmd/corpus/discovery/selection.py` | `src/psk_tmd/corpus/discovery/selection.py` | RETAIN / PROVISIONAL retention | None |
| C078 | `src/psk_tmd/materials/__init__.py` | `src/psk_tmd/materials/__init__.py` | RETAIN / PROVISIONAL retention | None |
| C079 | `src/psk_tmd/ml/__init__.py` | `src/psk_tmd/ml/__init__.py` | RETAIN / PROVISIONAL retention | None |
| C080 | `tests/common/test_config.py` | `tests/common/test_config.py` | RETAIN / PROVISIONAL retention | None |
| C081 | `tests/common/test_constants.py` | `tests/common/test_constants.py` | RETAIN / PROVISIONAL retention | None |
| C082 | `tests/common/test_exceptions.py` | `tests/common/test_exceptions.py` | RETAIN / PROVISIONAL retention | None |
| C083 | `tests/common/test_identifiers.py` | `tests/common/test_identifiers.py` | RETAIN / PROVISIONAL retention | None |
| C084 | `tests/common/test_logging_utils.py` | `tests/common/test_logging_utils.py` | RETAIN / PROVISIONAL retention | None |
| C085 | `tests/common/test_models.py` | `tests/common/test_models.py` | RETAIN / PROVISIONAL retention | None |
| C086 | `tests/common/test_project.py` | `tests/common/test_project.py` | RETAIN / PROVISIONAL retention | None |
| C087 | `tests/common/test_text_utils.py` | `tests/common/test_text_utils.py` | RETAIN / PROVISIONAL retention | None |
| C088 | `tests/corpus/test_band_calculation.py` | `tests/corpus/electronic/test_band_calculation.py` | U5 / PROVISIONAL | U5 |
| C089 | `tests/corpus/test_band_candidates.py` | `tests/corpus/electronic/test_band_candidates.py` | U6 / PROVISIONAL | U6 |
| C090 | `tests/corpus/test_band_claim_context.py` | `tests/corpus/electronic/test_band_claim_context.py` | U6 / PROVISIONAL | U6 |
| C091 | `tests/corpus/test_band_claims.py` | `tests/corpus/electronic/test_band_claims.py` | U6 / PROVISIONAL | U6 |
| C092 | `tests/corpus/test_band_material_assignment.py` | `tests/corpus/electronic/test_band_material_assignment.py` | U6 / PROVISIONAL | U6 |
| C093 | `tests/corpus/test_band_reference.py` | `tests/corpus/electronic/test_band_reference.py` | U5 / PROVISIONAL | U5 |
| C094 | `tests/corpus/test_band_structured_extraction.py` | `tests/corpus/electronic/test_band_structured_extraction.py` | U6 / PROVISIONAL | U6 |
| C095 | `tests/corpus/test_builders.py` | `tests/corpus/test_builders.py` | RETAIN / PROVISIONAL retention | U2, U3 |
| C096 | `tests/corpus/test_cardenas_reference.py` | `tests/corpus/electronic/test_cardenas_reference.py` | U5 / PROVISIONAL | U5 |
| C097 | `tests/corpus/test_compound_electronegativity_real.py` | `tests/corpus/electronic/test_compound_electronegativity_real.py` | U5 / PROVISIONAL | U5 |
| C098 | `tests/corpus/test_compound_electronegativity.py` | `tests/corpus/electronic/test_compound_electronegativity.py` | U5 / PROVISIONAL | U5 |
| C099 | `tests/corpus/test_consistency.py` | `tests/corpus/extraction/test_consistency.py` | U2 / PROVISIONAL | U2 |
| C100 | `tests/corpus/test_context.py` | `tests/corpus/extraction/test_context.py` | U2 / PROVISIONAL | U2, U1 |
| C101 | `tests/corpus/test_electronegativity_qc.py` | `tests/corpus/electronic/test_electronegativity_qc.py` | U5 / PROVISIONAL | U5 |
| C102 | `tests/corpus/test_electronegativity.py` | `tests/corpus/electronic/test_electronegativity.py` | U5 / PROVISIONAL | U5 |
| C103 | `tests/corpus/test_extraction.py` | `tests/corpus/extraction/test_mechanism.py` | U2 / PROVISIONAL | U2 |
| C104 | `tests/corpus/test_material_band_calculation.py` | `tests/corpus/electronic/test_material_band_calculation.py` | U7 / PROVISIONAL | U7 |
| C105 | `tests/corpus/test_material_band_record_builder.py` | `tests/corpus/electronic/test_material_band_record_builder.py` | U6 / PROVISIONAL | U6 |
| C106 | `tests/corpus/test_mechanism_aggregation.py` | `tests/corpus/labels/test_mechanism_aggregation.py` | U3 / PROVISIONAL | U3 |
| C107 | `tests/corpus/test_mechanism_postprocess.py` | `tests/corpus/extraction/test_mechanism_postprocess.py` | U2 / PROVISIONAL | U2, U1 |
| C108 | `tests/corpus/test_pair_band_alignment.py` | `tests/corpus/electronic/test_pair_band_alignment.py` | U7 / PROVISIONAL | U7 |
| C109 | `tests/corpus/test_pair_extraction.py` | `tests/corpus/extraction/test_pair_extraction.py` | U2 / PROVISIONAL | U2 |
| C110 | `tests/corpus/test_pair_label_review.py` | `tests/corpus/labels/test_pair_label_review.py` | U4 / ON HOLD | U4 |
| C111 | `tests/corpus/test_passages.py` | `tests/corpus/extraction/test_passages.py` | U2 / PROVISIONAL | U1, U2 |
| C112 | `tests/corpus/test_pdf_text.py` | `tests/corpus/documents/test_pdf_text.py` | U1 / PROVISIONAL | U1 |
| C113 | `tests/corpus/test_pilot_pair_label_review.py` | `tests/corpus/labels/test_pilot_pair_label_review.py` | U4 / ON HOLD | U4 |
| C114 | `tests/corpus/test_pubchem_reference_build.py` | `tests/corpus/electronic/test_pubchem_reference_build.py` | U5 / PROVISIONAL | U5 |
| C115 | `tests/corpus/test_sections.py` | `tests/corpus/documents/test_sections.py` | U1 / PROVISIONAL | U1 |
| C116 | `tests/corpus/test_storage.py` | `tests/corpus/test_storage.py` | RETAIN / PROVISIONAL retention | None |
| C117 | `tests/corpus/test_xml_text.py` | `tests/corpus/documents/test_xml_text.py` | U1 / PROVISIONAL | U1 |
| C118 | `tests/corpus/access/__init__.py` | `tests/corpus/access/__init__.py` | RETAIN / PROVISIONAL retention | None |
| C119 | `tests/corpus/access/test_acquisition_blockers.py` | `tests/corpus/access/test_acquisition_blockers.py` | RETAIN / PROVISIONAL retention | None |
| C120 | `tests/corpus/access/test_acquisition_decision.py` | `tests/corpus/access/test_acquisition_decision.py` | RETAIN / PROVISIONAL retention | None |
| C121 | `tests/corpus/access/test_builders.py` | `tests/corpus/access/test_builders.py` | RETAIN / PROVISIONAL retention | None |
| C122 | `tests/corpus/access/test_combined_policy.py` | `tests/corpus/access/test_combined_policy.py` | RETAIN / PROVISIONAL retention | None |
| C123 | `tests/corpus/access/test_credentials.py` | `tests/corpus/access/test_credentials.py` | RETAIN / PROVISIONAL retention | None |
| C124 | `tests/corpus/access/test_elsevier_api_client.py` | `tests/corpus/access/test_elsevier_api_client.py` | RETAIN / PROVISIONAL retention | None |
| C125 | `tests/corpus/access/test_elsevier_api.py` | `tests/corpus/access/test_elsevier_api.py` | RETAIN / PROVISIONAL retention | None |
| C126 | `tests/corpus/access/test_evidence.py` | `tests/corpus/access/test_evidence.py` | RETAIN / PROVISIONAL retention | None |
| C127 | `tests/corpus/access/test_license_policy.py` | `tests/corpus/access/test_license_policy.py` | RETAIN / PROVISIONAL retention | None |
| C128 | `tests/corpus/access/test_license.py` | `tests/corpus/access/test_license.py` | RETAIN / PROVISIONAL retention | None |
| C129 | `tests/corpus/access/test_location.py` | `tests/corpus/access/test_location.py` | RETAIN / PROVISIONAL retention | None |
| C130 | `tests/corpus/access/test_models.py` | `tests/corpus/access/test_models.py` | RETAIN / PROVISIONAL retention | None |
| C131 | `tests/corpus/access/test_oa_eligibility.py` | `tests/corpus/access/test_oa_eligibility.py` | RETAIN / PROVISIONAL retention | None |
| C132 | `tests/corpus/access/test_openalex_resolution.py` | `tests/corpus/access/test_openalex_resolution.py` | RETAIN / PROVISIONAL retention | None |
| C133 | `tests/corpus/access/test_openalex_runner.py` | `tests/corpus/access/test_openalex_runner.py` | RETAIN / PROVISIONAL retention | None |
| C134 | `tests/corpus/access/test_openalex.py` | `tests/corpus/access/test_openalex.py` | RETAIN / PROVISIONAL retention | None |
| C135 | `tests/corpus/access/test_policy_evidence.py` | `tests/corpus/access/test_policy_evidence.py` | RETAIN / PROVISIONAL retention | None |
| C136 | `tests/corpus/access/test_policy.py` | `tests/corpus/access/test_policy.py` | RETAIN / PROVISIONAL retention | None |
| C137 | `tests/corpus/access/test_provider.py` | `tests/corpus/access/test_provider.py` | RETAIN / PROVISIONAL retention | None |
| C138 | `tests/corpus/access/test_resolution.py` | `tests/corpus/access/test_resolution.py` | RETAIN / PROVISIONAL retention | None |
| C139 | `tests/corpus/access/test_route_proposal.py` | `tests/corpus/access/test_route_proposal.py` | RETAIN / PROVISIONAL retention | None |
| C140 | `tests/corpus/access/test_route_refinement.py` | `tests/corpus/access/test_route_refinement.py` | RETAIN / PROVISIONAL retention | None |
| C141 | `tests/corpus/access/test_url_verification.py` | `tests/corpus/access/test_url_verification.py` | RETAIN / PROVISIONAL retention | None |
| C142 | `tests/corpus/access/test_verified_resolution.py` | `tests/corpus/access/test_verified_resolution.py` | RETAIN / PROVISIONAL retention | None |
| C143 | `tests/corpus/acquisition/__init__.py` | `tests/corpus/acquisition/__init__.py` | RETAIN / PROVISIONAL retention | None |
| C144 | `tests/corpus/discovery/__init__.py` | `tests/corpus/discovery/__init__.py` | RETAIN / PROVISIONAL retention | None |
| C145 | `tests/corpus/discovery/test_association.py` | `tests/corpus/discovery/test_association.py` | RETAIN / PROVISIONAL retention | None |
| C146 | `tests/corpus/discovery/test_candidates.py` | `tests/corpus/discovery/test_candidates.py` | RETAIN / PROVISIONAL retention | None |
| C147 | `tests/corpus/discovery/test_crossref.py` | `tests/corpus/discovery/test_crossref.py` | RETAIN / PROVISIONAL retention | None |
| C148 | `tests/corpus/discovery/test_deduplication.py` | `tests/corpus/discovery/test_deduplication.py` | RETAIN / PROVISIONAL retention | None |
| C149 | `tests/corpus/discovery/test_execution_plan.py` | `tests/corpus/discovery/test_execution_plan.py` | RETAIN / PROVISIONAL retention | None |
| C150 | `tests/corpus/discovery/test_material_signals.py` | `tests/corpus/discovery/test_material_signals.py` | RETAIN / PROVISIONAL retention | None |
| C151 | `tests/corpus/discovery/test_models.py` | `tests/corpus/discovery/test_models.py` | RETAIN / PROVISIONAL retention | None |
| C152 | `tests/corpus/discovery/test_openalex.py` | `tests/corpus/discovery/test_openalex.py` | RETAIN / PROVISIONAL retention | None |
| C153 | `tests/corpus/discovery/test_query_strategy.py` | `tests/corpus/discovery/test_query_strategy.py` | RETAIN / PROVISIONAL retention | None |
| C154 | `tests/corpus/discovery/test_runner.py` | `tests/corpus/discovery/test_runner.py` | RETAIN / PROVISIONAL retention | None |
| C155 | `tests/corpus/discovery/test_screening.py` | `tests/corpus/discovery/test_screening.py` | RETAIN / PROVISIONAL retention | None |
| C156 | `tests/corpus/discovery/test_selection.py` | `tests/corpus/discovery/test_selection.py` | RETAIN / PROVISIONAL retention | None |
| C157 | `scripts/add_pilot_arxiv_license_evidence.py` | `scripts/access/add_pilot_arxiv_license_evidence.py` | S9 / PROVISIONAL | None |
| C158 | `scripts/apply_pilot_acquisition_blockers.py` | `scripts/access/apply_pilot_acquisition_blockers.py` | S9 / PROVISIONAL | None |
| C159 | `scripts/apply_pilot_acquisition_decisions.py` | `scripts/access/apply_pilot_acquisition_decisions.py` | S9 / PROVISIONAL | None |
| C160 | `scripts/apply_pilot_acquisition_route_proposals.py` | `scripts/access/apply_pilot_acquisition_route_proposals.py` | S9 / PROVISIONAL | None |
| C161 | `scripts/apply_pilot_association_qc.py` | `scripts/discovery/apply_pilot_association_qc.py` | S7 / PROVISIONAL | None |
| C162 | `scripts/apply_pilot_combined_policy_resolution.py` | `scripts/access/apply_pilot_combined_policy_resolution.py` | S9 / PROVISIONAL | None |
| C163 | `scripts/apply_pilot_elsevier_api_requests.py` | `scripts/access/apply_pilot_elsevier_api_requests.py` | S9 / PROVISIONAL | None |
| C164 | `scripts/apply_pilot_license_policy.py` | `scripts/access/apply_pilot_license_policy.py` | S9 / PROVISIONAL | None |
| C165 | `scripts/apply_pilot_oa_acquisition_eligibility.py` | `scripts/access/apply_pilot_oa_acquisition_eligibility.py` | S9 / PROVISIONAL | None |
| C166 | `scripts/apply_pilot_openalex_location_classification.py` | `scripts/access/apply_pilot_openalex_location_classification.py` | S9 / PROVISIONAL | None |
| C167 | `scripts/apply_pilot_openalex_resolution.py` | `scripts/access/apply_pilot_openalex_resolution.py` | S9 / PROVISIONAL | None |
| C168 | `scripts/apply_pilot_provider_identification.py` | `scripts/access/apply_pilot_provider_identification.py` | S9 / PROVISIONAL | None |
| C169 | `scripts/apply_pilot_route_refinement.py` | `scripts/access/apply_pilot_route_refinement.py` | S9 / PROVISIONAL | None |
| C170 | `scripts/build_cardenas_electronegativity_reference.py` | `scripts/references/build_cardenas_electronegativity_reference.py` | S2 / PROVISIONAL | U5 |
| C171 | `scripts/build_pair_mechanism_labels.py` | `scripts/labels/build_pair_mechanism_labels.py` | S5 / PROVISIONAL | U3 |
| C172 | `scripts/build_pilot_initial_access_records.py` | `scripts/access/build_pilot_initial_access_records.py` | S9 / PROVISIONAL | None |
| C173 | `scripts/build_pilot_material_band_records.py` | `scripts/electronic/build_pilot_material_band_records.py` | S4 / PROVISIONAL | U6, U1 |
| C174 | `scripts/build_pilot_pair_band_alignments.py` | `scripts/electronic/build_pilot_pair_band_alignments.py` | S4 / PROVISIONAL | U7 |
| C175 | `scripts/build_pilot_provider_policy_evidence.py` | `scripts/access/build_pilot_provider_policy_evidence.py` | S9 / PROVISIONAL | None |
| C176 | `scripts/check_elsevier_api_readiness.py` | `scripts/access/check_elsevier_api_readiness.py` | S10 / PROVISIONAL | None |
| C177 | `scripts/check_setup.py` | `scripts/check_setup.py` | RETAIN / PROVISIONAL retention | None |
| C178 | `scripts/compare_electronegativity_references.py` | `scripts/references/compare_electronegativity_references.py` | S2 / PROVISIONAL | U5 |
| C179 | `scripts/demo_logging.py` | `scripts/development/demo_logging.py` | S1 / PROVISIONAL | None |
| C180 | `scripts/fetch_pubchem_electronegativity_reference.py` | `scripts/references/fetch_pubchem_electronegativity_reference.py` | S3 / PROVISIONAL | U5 |
| C181 | `scripts/inspect_mechanism_extraction.py` | `scripts/labels/inspect_mechanism_extraction.py` | S5 / PROVISIONAL | U2, U1 |
| C182 | `scripts/inspect_pilot_band_text.py` | `scripts/electronic/inspect_pilot_band_text.py` | S4 / PROVISIONAL | U1 |
| C183 | `scripts/inspect_pilot_passages.py` | `scripts/labels/inspect_pilot_passages.py` | S5 / PROVISIONAL | U2, U1 |
| C184 | `scripts/inspect_pilot_v0_2.py` | `scripts/inspect_pilot_v0_2.py` | RETAIN / PROVISIONAL retention | None |
| C185 | `scripts/migrate_pilot_v0_1_to_v0_2.py` | `scripts/migrate_pilot_v0_1_to_v0_2.py` | RETAIN / PROVISIONAL retention | None |
| C186 | `scripts/preview_combined_discovery.py` | `scripts/discovery/preview_combined_discovery.py` | S8 / PROVISIONAL | None |
| C187 | `scripts/preview_compound_electronegativity.py` | `scripts/electronic/preview_compound_electronegativity.py` | S4 / PROVISIONAL | U5 |
| C188 | `scripts/preview_crossref_discovery.py` | `scripts/discovery/preview_crossref_discovery.py` | S8 / PROVISIONAL | None |
| C189 | `scripts/preview_discovery_execution_plan.py` | `scripts/discovery/preview_discovery_execution_plan.py` | S7 / PROVISIONAL | None |
| C190 | `scripts/preview_discovery_queries.py` | `scripts/discovery/preview_discovery_queries.py` | S7 / PROVISIONAL | None |
| C191 | `scripts/preview_discovery_runner.py` | `scripts/discovery/preview_discovery_runner.py` | S8 / PROVISIONAL | None |
| C192 | `scripts/preview_elsevier_api_smoke_test.py` | `scripts/access/preview_elsevier_api_smoke_test.py` | S10 / PROVISIONAL | None |
| C193 | `scripts/preview_mechanism_records.py` | `scripts/labels/preview_mechanism_records.py` | S5 / PROVISIONAL | U2, U1 |
| C194 | `scripts/preview_openalex_access_evidence.py` | `scripts/access/preview_openalex_access_evidence.py` | S10 / PROVISIONAL | None |
| C195 | `scripts/preview_openalex_discovery.py` | `scripts/discovery/preview_openalex_discovery.py` | S8 / PROVISIONAL | None |
| C196 | `scripts/preview_pair_candidates.py` | `scripts/labels/preview_pair_candidates.py` | S5 / PROVISIONAL | U2, U1 |
| C197 | `scripts/preview_pair_mechanism_aggregation.py` | `scripts/labels/preview_pair_mechanism_aggregation.py` | S5 / PROVISIONAL | U3 |
| C198 | `scripts/preview_pilot_band_extraction.py` | `scripts/electronic/preview_pilot_band_extraction.py` | S4 / PROVISIONAL | U6, U1 |
| C199 | `scripts/preview_pilot_url_verification.py` | `scripts/access/preview_pilot_url_verification.py` | S10 / PROVISIONAL | None |
| C200 | `scripts/rescreen_pilot_discovery.py` | `scripts/discovery/rescreen_pilot_discovery.py` | S7 / PROVISIONAL | None |
| C201 | `scripts/review_pilot_discovery.py` | `scripts/discovery/review_pilot_discovery.py` | S7 / PROVISIONAL | None |
| C202 | `scripts/review_pilot_pair_mechanism_labels.py` | `scripts/labels/review_pilot_pair_mechanism_labels.py` | S6 / ON HOLD | U4 |
| C203 | `scripts/run_pilot_discovery.py` | `scripts/discovery/run_pilot_discovery.py` | S8 / PROVISIONAL | None |
| C204 | `scripts/run_pilot_openalex_access.py` | `scripts/access/run_pilot_openalex_access.py` | S10 / PROVISIONAL | None |
| C205 | `scripts/run_pilot_url_verification.py` | `scripts/access/run_pilot_url_verification.py` | S10 / PROVISIONAL | None |
| C206 | `scripts/standardize_pilot_material_band_records.py` | `scripts/electronic/standardize_pilot_material_band_records.py` | S4 / PROVISIONAL | U7 |

### C1. Proposed additions — none created or approved

| Exact additional path | Creating unit | Content constraint |
|---|---|---|
| `src/psk_tmd/corpus/documents/__init__.py` | U1 / PROVISIONAL | Empty initializer; no eager re-exports or side effects. |
| `tests/corpus/documents/__init__.py` | U1 / PROVISIONAL | Empty initializer; no eager re-exports or side effects. |
| `src/psk_tmd/corpus/extraction/__init__.py` | U2 / PROVISIONAL | Empty unless explicit, bounded compatibility exports are separately approved in E. |
| `tests/corpus/extraction/__init__.py` | U2 / PROVISIONAL | Empty initializer; no eager re-exports or side effects. |
| `src/psk_tmd/corpus/labels/__init__.py` | U3 / PROVISIONAL | Empty initializer; no eager re-exports or side effects. |
| `tests/corpus/labels/__init__.py` | U3 / PROVISIONAL | Empty initializer; no eager re-exports or side effects. |
| `src/psk_tmd/corpus/electronic/__init__.py` | U5 / PROVISIONAL | Empty initializer; no eager re-exports or side effects. |
| `tests/corpus/electronic/__init__.py` | U5 / PROVISIONAL | Empty initializer; no eager re-exports or side effects. |

No tests/__init__.py or tests/corpus/__init__.py is added. Existing package initializers remain unchanged. No script package initializer is proposed. Case-insensitive destination uniqueness must be checked on Windows; the mapped destinations and eight additions have no current planned collision.

### C2. Retained non-code/configuration scope

All data, README, dependency manifests, pyproject, .gitignore, .gitattributes, guidance and historical reports stay unchanged in this migration plan. No operational old script-path reference was found by Stage 3 beyond historical audit reports. If checkpoint review finds an actual current README/config/IDE/script caller, list its exact file/reference and obtain a revised bounded allowance before changing it. Do not treat “update references” as blanket edit authority.

## D. Migration order — PROVISIONAL, except explicit ON HOLD gates

### D1. Coordinated sequence

Separate prerequisite: **V0 PRE-REFACTOR VALIDATION CHECKPOINT**, section F. It is not executed and not a move unit.

Recommended sequence after an accepted V0 and human-managed Git checkpoint:

```text
U1 → U2 → U3 → U5 → U6 → U7
→ S1 → S2 → S3 → S4 → S5 → S7 → S8 → S9 → S10
→ STOP for series review

ON HOLD: U4 → S6 (only after a separate human release and current baseline check)
```

There are **17 coordinated move units: 15 non-held proposals and 2 ON HOLD**. Unit IDs deliberately retain Stage 2/3 identities. Stage 2 U4 and Stage 3 S6 are held together; moving U4 to the end avoids making unrelated work depend on its scientific decision. Source/test moves and their required script import updates happen before dependent script relocations. Thus later script moves can be byte-preserving against their immediately preceding accepted source-updated baseline.

This is an order, not approval to run all units as one job. One approved unit at a time, targeted validation and one full offline suite at its acceptance boundary, then human review/checkpoint. No next-unit work while acceptance is unresolved. Independent discovery/access units could be reordered only after human approval and an updated path-at-unit ledger.

### D2. Common allowed scope and acceptance

For each unit the only candidate edits are:
1. Exact map rows assigned to that unit (moves, not algorithm changes).
2. Its listed initializer additions.
3. Exact incoming import references listed below, changing only module paths and retaining imported names/aliases; outbound references to earlier moved modules were already updated in those earlier units.
4. Separately approved explicit compatibility surfaces from E; none assumed.
5. Separately enumerated operational entrypoint references if found at V0; no blanket documentation edit.

All line numbers below refer to the original saved Stage 2 ledger. Earlier import edits may shift lines: match statement/target, not an unverified line offset. “Consumer during unit” follows the coordinated order, including files moved in the same unit. Existing same-name patch targets in access modules remain unchanged.

Acceptance for every unit: allowed-file diff only; syntax passes; canonical imports resolve within this checkout; source symbol/object/serialization contracts preserved; test collection changes match only the test map; targeted tests and full guarded offline suite pass against accepted baseline; script entrypoints retain arguments/CWD and approved compatibility; protected data/report hashes and file-set manifests match; zero forbidden operation attempts. Stop for any unexplained mismatch, unexpected file, lost/duplicated test, attempted network/secret/data action, import ambiguity or scientific uncertainty. Do not repair fixtures/science to force a pass.

Targeted selections below are **NOT RUN**. Execute them only through the approved V0 runner in F, never as unguarded pytest collection. The Stage 2 selections describe the exact tree at that unit; source order U1,U2,U3,U5,U6,U7 preserves those assumptions. Additional CWD/entrypoint/data checks are mandatory even when a unit has no import edits.

### D3. U1: Documents — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. Create documents source/test initializers; update all direct consumers even where the consumer itself is not yet moved. PDF tests create a synthetic local PDF in tmp_path; no raw article acquisition.

**Exact candidate moves (7):**

- C023: `src/psk_tmd/corpus/document.py` → `src/psk_tmd/corpus/documents/document.py`.
- C035: `src/psk_tmd/corpus/pdf_text.py` → `src/psk_tmd/corpus/documents/pdf_text.py`.
- C036: `src/psk_tmd/corpus/sections.py` → `src/psk_tmd/corpus/documents/sections.py`.
- C038: `src/psk_tmd/corpus/xml_text.py` → `src/psk_tmd/corpus/documents/xml_text.py`.
- C112: `tests/corpus/test_pdf_text.py` → `tests/corpus/documents/test_pdf_text.py`.
- C115: `tests/corpus/test_sections.py` → `tests/corpus/documents/test_sections.py`.
- C117: `tests/corpus/test_xml_text.py` → `tests/corpus/documents/test_xml_text.py`.

**Additions:** `src/psk_tmd/corpus/documents/__init__.py`; `tests/corpus/documents/__init__.py`. These require approval; content constrained by C1/E.

**Directly affected imports:** only the following module-path substitutions, keeping all imported symbols/aliases from the Stage 2 ledger.

| Original consumer / line | Consumer during unit | Old module → canonical module |
|---|---|---|
| `src/psk_tmd/corpus/context.py:9` | `src/psk_tmd/corpus/context.py` | `psk_tmd.corpus.document` → `psk_tmd.corpus.documents.document` |
| `src/psk_tmd/corpus/context.py:12` | `src/psk_tmd/corpus/context.py` | `psk_tmd.corpus.sections` → `psk_tmd.corpus.documents.sections` |
| `src/psk_tmd/corpus/mechanism_postprocess.py:18` | `src/psk_tmd/corpus/mechanism_postprocess.py` | `psk_tmd.corpus.document` → `psk_tmd.corpus.documents.document` |
| `src/psk_tmd/corpus/mechanism_postprocess.py:25` | `src/psk_tmd/corpus/mechanism_postprocess.py` | `psk_tmd.corpus.sections` → `psk_tmd.corpus.documents.sections` |
| `src/psk_tmd/corpus/passages.py:13` | `src/psk_tmd/corpus/passages.py` | `psk_tmd.corpus.document` → `psk_tmd.corpus.documents.document` |
| `src/psk_tmd/corpus/passages.py:16` | `src/psk_tmd/corpus/passages.py` | `psk_tmd.corpus.sections` → `psk_tmd.corpus.documents.sections` |
| `src/psk_tmd/corpus/pdf_text.py:6` | `src/psk_tmd/corpus/documents/pdf_text.py` | `psk_tmd.corpus.document` → `psk_tmd.corpus.documents.document` |
| `src/psk_tmd/corpus/sections.py:11` | `src/psk_tmd/corpus/documents/sections.py` | `psk_tmd.corpus.document` → `psk_tmd.corpus.documents.document` |
| `src/psk_tmd/corpus/xml_text.py:5` | `src/psk_tmd/corpus/documents/xml_text.py` | `psk_tmd.corpus.document` → `psk_tmd.corpus.documents.document` |
| `tests/corpus/test_context.py:9` | `tests/corpus/test_context.py` | `psk_tmd.corpus.document` → `psk_tmd.corpus.documents.document` |
| `tests/corpus/test_mechanism_postprocess.py:11` | `tests/corpus/test_mechanism_postprocess.py` | `psk_tmd.corpus.document` → `psk_tmd.corpus.documents.document` |
| `tests/corpus/test_passages.py:1` | `tests/corpus/test_passages.py` | `psk_tmd.corpus.document` → `psk_tmd.corpus.documents.document` |
| `tests/corpus/test_pdf_text.py:5` | `tests/corpus/documents/test_pdf_text.py` | `psk_tmd.corpus.document` → `psk_tmd.corpus.documents.document` |
| `tests/corpus/test_pdf_text.py:10` | `tests/corpus/documents/test_pdf_text.py` | `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` |
| `tests/corpus/test_sections.py:4` | `tests/corpus/documents/test_sections.py` | `psk_tmd.corpus.document` → `psk_tmd.corpus.documents.document` |
| `tests/corpus/test_sections.py:9` | `tests/corpus/documents/test_sections.py` | `psk_tmd.corpus.sections` → `psk_tmd.corpus.documents.sections` |
| `tests/corpus/test_xml_text.py:3` | `tests/corpus/documents/test_xml_text.py` | `psk_tmd.corpus.xml_text` → `psk_tmd.corpus.documents.xml_text` |
| `scripts/build_pilot_material_band_records.py:19` | `scripts/build_pilot_material_band_records.py` | `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` |
| `scripts/inspect_mechanism_extraction.py:11` | `scripts/inspect_mechanism_extraction.py` | `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` |
| `scripts/inspect_pilot_band_text.py:9` | `scripts/inspect_pilot_band_text.py` | `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` |
| `scripts/inspect_pilot_passages.py:13` | `scripts/inspect_pilot_passages.py` | `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` |
| `scripts/preview_mechanism_records.py:15` | `scripts/preview_mechanism_records.py` | `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` |
| `scripts/preview_pair_candidates.py:9` | `scripts/preview_pair_candidates.py` | `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` |
| `scripts/preview_pilot_band_extraction.py:14` | `scripts/preview_pilot_band_extraction.py` | `psk_tmd.corpus.pdf_text` → `psk_tmd.corpus.documents.pdf_text` |

**Entrypoints / references:** Script consumers listed above retain their current file entrypoints in this source unit. This is an import update, not permission to relocate or execute them. Shared models/config/data references stay unchanged.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/documents', 'tests/corpus/test_context.py', 'tests/corpus/test_passages.py', 'tests/corpus/test_mechanism_postprocess.py')
```


**Validation / stop:** apply D2 and G. Validate moved modules plus listed consumer files, exact canonical resolution, test collection and relevant scientific invariants. No broad exports, fixture rewrite, formula or schema adjustment.

### D4. U2: Extraction package conversion — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. Approve the extraction.py -> extraction/mechanism.py conversion and compatibility-export policy first. Move all six modules as one connected unit; update builders and script consumers atomically. Rename test_extraction to test_mechanism; do not split implementations.

**Exact candidate moves (12):**

- C021: `src/psk_tmd/corpus/consistency.py` → `src/psk_tmd/corpus/extraction/consistency.py`.
- C022: `src/psk_tmd/corpus/context.py` → `src/psk_tmd/corpus/extraction/context.py`.
- C026: `src/psk_tmd/corpus/extraction.py` → `src/psk_tmd/corpus/extraction/mechanism.py`.
- C030: `src/psk_tmd/corpus/mechanism_postprocess.py` → `src/psk_tmd/corpus/extraction/mechanism_postprocess.py`.
- C032: `src/psk_tmd/corpus/pair_extraction.py` → `src/psk_tmd/corpus/extraction/pair_extraction.py`.
- C034: `src/psk_tmd/corpus/passages.py` → `src/psk_tmd/corpus/extraction/passages.py`.
- C099: `tests/corpus/test_consistency.py` → `tests/corpus/extraction/test_consistency.py`.
- C100: `tests/corpus/test_context.py` → `tests/corpus/extraction/test_context.py`.
- C103: `tests/corpus/test_extraction.py` → `tests/corpus/extraction/test_mechanism.py`.
- C107: `tests/corpus/test_mechanism_postprocess.py` → `tests/corpus/extraction/test_mechanism_postprocess.py`.
- C109: `tests/corpus/test_pair_extraction.py` → `tests/corpus/extraction/test_pair_extraction.py`.
- C111: `tests/corpus/test_passages.py` → `tests/corpus/extraction/test_passages.py`.

**Additions:** `src/psk_tmd/corpus/extraction/__init__.py`; `tests/corpus/extraction/__init__.py`. These require approval; content constrained by C1/E.

**Directly affected imports:** only the following module-path substitutions, keeping all imported symbols/aliases from the Stage 2 ledger.

| Original consumer / line | Consumer during unit | Old module → canonical module |
|---|---|---|
| `src/psk_tmd/corpus/builders.py:11` | `src/psk_tmd/corpus/builders.py` | `psk_tmd.corpus.extraction` → `psk_tmd.corpus.extraction.mechanism` |
| `src/psk_tmd/corpus/builders.py:21` | `src/psk_tmd/corpus/builders.py` | `psk_tmd.corpus.pair_extraction` → `psk_tmd.corpus.extraction.pair_extraction` |
| `src/psk_tmd/corpus/extraction.py:15` | `src/psk_tmd/corpus/extraction/mechanism.py` | `psk_tmd.corpus.passages` → `psk_tmd.corpus.extraction.passages` |
| `src/psk_tmd/corpus/mechanism_postprocess.py:11` | `src/psk_tmd/corpus/extraction/mechanism_postprocess.py` | `psk_tmd.corpus.consistency` → `psk_tmd.corpus.extraction.consistency` |
| `src/psk_tmd/corpus/mechanism_postprocess.py:15` | `src/psk_tmd/corpus/extraction/mechanism_postprocess.py` | `psk_tmd.corpus.context` → `psk_tmd.corpus.extraction.context` |
| `src/psk_tmd/corpus/mechanism_postprocess.py:21` | `src/psk_tmd/corpus/extraction/mechanism_postprocess.py` | `psk_tmd.corpus.extraction` → `psk_tmd.corpus.extraction.mechanism` |
| `src/psk_tmd/corpus/pair_extraction.py:11` | `src/psk_tmd/corpus/extraction/pair_extraction.py` | `psk_tmd.corpus.passages` → `psk_tmd.corpus.extraction.passages` |
| `tests/corpus/test_builders.py:23` | `tests/corpus/test_builders.py` | `psk_tmd.corpus.extraction` → `psk_tmd.corpus.extraction.mechanism` |
| `tests/corpus/test_builders.py:28` | `tests/corpus/test_builders.py` | `psk_tmd.corpus.pair_extraction` → `psk_tmd.corpus.extraction.pair_extraction` |
| `tests/corpus/test_consistency.py:4` | `tests/corpus/extraction/test_consistency.py` | `psk_tmd.corpus.consistency` → `psk_tmd.corpus.extraction.consistency` |
| `tests/corpus/test_context.py:6` | `tests/corpus/extraction/test_context.py` | `psk_tmd.corpus.context` → `psk_tmd.corpus.extraction.context` |
| `tests/corpus/test_extraction.py:7` | `tests/corpus/extraction/test_mechanism.py` | `psk_tmd.corpus.extraction` → `psk_tmd.corpus.extraction.mechanism` |
| `tests/corpus/test_extraction.py:17` | `tests/corpus/extraction/test_mechanism.py` | `psk_tmd.corpus.passages` → `psk_tmd.corpus.extraction.passages` |
| `tests/corpus/test_mechanism_postprocess.py:7` | `tests/corpus/extraction/test_mechanism_postprocess.py` | `psk_tmd.corpus.consistency` → `psk_tmd.corpus.extraction.consistency` |
| `tests/corpus/test_mechanism_postprocess.py:16` | `tests/corpus/extraction/test_mechanism_postprocess.py` | `psk_tmd.corpus.extraction` → `psk_tmd.corpus.extraction.mechanism` |
| `tests/corpus/test_mechanism_postprocess.py:21` | `tests/corpus/extraction/test_mechanism_postprocess.py` | `psk_tmd.corpus.mechanism_postprocess` → `psk_tmd.corpus.extraction.mechanism_postprocess` |
| `tests/corpus/test_pair_extraction.py:4` | `tests/corpus/extraction/test_pair_extraction.py` | `psk_tmd.corpus.pair_extraction` → `psk_tmd.corpus.extraction.pair_extraction` |
| `tests/corpus/test_pair_extraction.py:10` | `tests/corpus/extraction/test_pair_extraction.py` | `psk_tmd.corpus.passages` → `psk_tmd.corpus.extraction.passages` |
| `tests/corpus/test_passages.py:7` | `tests/corpus/extraction/test_passages.py` | `psk_tmd.corpus.passages` → `psk_tmd.corpus.extraction.passages` |
| `scripts/inspect_mechanism_extraction.py:5` | `scripts/inspect_mechanism_extraction.py` | `psk_tmd.corpus.extraction` → `psk_tmd.corpus.extraction.mechanism` |
| `scripts/inspect_mechanism_extraction.py:8` | `scripts/inspect_mechanism_extraction.py` | `psk_tmd.corpus.passages` → `psk_tmd.corpus.extraction.passages` |
| `scripts/inspect_pilot_passages.py:8` | `scripts/inspect_pilot_passages.py` | `psk_tmd.corpus.passages` → `psk_tmd.corpus.extraction.passages` |
| `scripts/preview_mechanism_records.py:9` | `scripts/preview_mechanism_records.py` | `psk_tmd.corpus.extraction` → `psk_tmd.corpus.extraction.mechanism` |
| `scripts/preview_mechanism_records.py:12` | `scripts/preview_mechanism_records.py` | `psk_tmd.corpus.passages` → `psk_tmd.corpus.extraction.passages` |
| `scripts/preview_mechanism_records.py:18` | `scripts/preview_mechanism_records.py` | `psk_tmd.corpus.mechanism_postprocess` → `psk_tmd.corpus.extraction.mechanism_postprocess` |
| `scripts/preview_pair_candidates.py:7` | `scripts/preview_pair_candidates.py` | `psk_tmd.corpus.pair_extraction` → `psk_tmd.corpus.extraction.pair_extraction` |
| `scripts/preview_pair_candidates.py:8` | `scripts/preview_pair_candidates.py` | `psk_tmd.corpus.passages` → `psk_tmd.corpus.extraction.passages` |

**Entrypoints / references:** Script consumers listed above retain their current file entrypoints in this source unit. This is an import update, not permission to relocate or execute them. Shared models/config/data references stay unchanged.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/extraction', 'tests/corpus/test_builders.py')
```

**Special stop:** reject coexistence of old extraction.py and the new extraction/ package; decide the explicit export policy before starting. Keep the complete mechanism implementation intact and rename test_extraction.py to test_mechanism.py only as mapped.

**Validation / stop:** apply D2 and G. Validate moved modules plus listed consumer files, exact canonical resolution, test collection and relevant scientific invariants. No broad exports, fixture rewrite, formula or schema adjustment.

### D5. U3: Pair aggregation — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. Create labels source/test initializers; preserve assessment provenance/UNKNOWN/None/disagreement behavior. Update builders and the two aggregation script consumers.

**Exact candidate moves (2):**

- C029: `src/psk_tmd/corpus/mechanism_aggregation.py` → `src/psk_tmd/corpus/labels/mechanism_aggregation.py`.
- C106: `tests/corpus/test_mechanism_aggregation.py` → `tests/corpus/labels/test_mechanism_aggregation.py`.

**Additions:** `src/psk_tmd/corpus/labels/__init__.py`; `tests/corpus/labels/__init__.py`. These require approval; content constrained by C1/E.

**Directly affected imports:** only the following module-path substitutions, keeping all imported symbols/aliases from the Stage 2 ledger.

| Original consumer / line | Consumer during unit | Old module → canonical module |
|---|---|---|
| `src/psk_tmd/corpus/builders.py:22` | `src/psk_tmd/corpus/builders.py` | `psk_tmd.corpus.mechanism_aggregation` → `psk_tmd.corpus.labels.mechanism_aggregation` |
| `tests/corpus/test_builders.py:32` | `tests/corpus/test_builders.py` | `psk_tmd.corpus.mechanism_aggregation` → `psk_tmd.corpus.labels.mechanism_aggregation` |
| `tests/corpus/test_mechanism_aggregation.py:9` | `tests/corpus/labels/test_mechanism_aggregation.py` | `psk_tmd.corpus.mechanism_aggregation` → `psk_tmd.corpus.labels.mechanism_aggregation` |
| `scripts/build_pair_mechanism_labels.py:13` | `scripts/build_pair_mechanism_labels.py` | `psk_tmd.corpus.mechanism_aggregation` → `psk_tmd.corpus.labels.mechanism_aggregation` |
| `scripts/preview_pair_mechanism_aggregation.py:9` | `scripts/preview_pair_mechanism_aggregation.py` | `psk_tmd.corpus.mechanism_aggregation` → `psk_tmd.corpus.labels.mechanism_aggregation` |

**Entrypoints / references:** Script consumers listed above retain their current file entrypoints in this source unit. This is an import update, not permission to relocate or execute them. Shared models/config/data references stay unchanged.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/labels/test_mechanism_aggregation.py', 'tests/corpus/test_builders.py')
```


**Validation / stop:** apply D2 and G. Validate moved modules plus listed consumer files, exact canonical resolution, test collection and relevant scientific invariants. No broad exports, fixture rewrite, formula or schema adjustment.

### D6. U5: Electronic calculation/reference primitives — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. Create electronic source/test initializers. Keep embedded reference data, numerical constants and explicit primary/fallback behavior unchanged; update material_band_calculation imports while its file is still flat.

**Exact candidate moves (14):**

- C011: `src/psk_tmd/corpus/band_calculation.py` → `src/psk_tmd/corpus/electronic/band_calculation.py`.
- C016: `src/psk_tmd/corpus/band_reference.py` → `src/psk_tmd/corpus/electronic/band_reference.py`.
- C019: `src/psk_tmd/corpus/cardenas_reference.py` → `src/psk_tmd/corpus/electronic/cardenas_reference.py`.
- C020: `src/psk_tmd/corpus/compound_electronegativity.py` → `src/psk_tmd/corpus/electronic/compound_electronegativity.py`.
- C024: `src/psk_tmd/corpus/electronegativity_qc.py` → `src/psk_tmd/corpus/electronic/electronegativity_qc.py`.
- C025: `src/psk_tmd/corpus/electronegativity.py` → `src/psk_tmd/corpus/electronic/electronegativity.py`.
- C088: `tests/corpus/test_band_calculation.py` → `tests/corpus/electronic/test_band_calculation.py`.
- C093: `tests/corpus/test_band_reference.py` → `tests/corpus/electronic/test_band_reference.py`.
- C096: `tests/corpus/test_cardenas_reference.py` → `tests/corpus/electronic/test_cardenas_reference.py`.
- C097: `tests/corpus/test_compound_electronegativity_real.py` → `tests/corpus/electronic/test_compound_electronegativity_real.py`.
- C098: `tests/corpus/test_compound_electronegativity.py` → `tests/corpus/electronic/test_compound_electronegativity.py`.
- C101: `tests/corpus/test_electronegativity_qc.py` → `tests/corpus/electronic/test_electronegativity_qc.py`.
- C102: `tests/corpus/test_electronegativity.py` → `tests/corpus/electronic/test_electronegativity.py`.
- C114: `tests/corpus/test_pubchem_reference_build.py` → `tests/corpus/electronic/test_pubchem_reference_build.py`.

**Additions:** `src/psk_tmd/corpus/electronic/__init__.py`; `tests/corpus/electronic/__init__.py`. These require approval; content constrained by C1/E.

**Directly affected imports:** only the following module-path substitutions, keeping all imported symbols/aliases from the Stage 2 ledger.

| Original consumer / line | Consumer during unit | Old module → canonical module |
|---|---|---|
| `src/psk_tmd/corpus/electronegativity_qc.py:9` | `src/psk_tmd/corpus/electronic/electronegativity_qc.py` | `psk_tmd.corpus.electronegativity` → `psk_tmd.corpus.electronic.electronegativity` |
| `src/psk_tmd/corpus/material_band_calculation.py:8` | `src/psk_tmd/corpus/material_band_calculation.py` | `psk_tmd.corpus.band_calculation` → `psk_tmd.corpus.electronic.band_calculation` |
| `src/psk_tmd/corpus/material_band_calculation.py:11` | `src/psk_tmd/corpus/material_band_calculation.py` | `psk_tmd.corpus.compound_electronegativity` → `psk_tmd.corpus.electronic.compound_electronegativity` |
| `tests/corpus/test_band_calculation.py:3` | `tests/corpus/electronic/test_band_calculation.py` | `psk_tmd.corpus.band_calculation` → `psk_tmd.corpus.electronic.band_calculation` |
| `tests/corpus/test_band_reference.py:6` | `tests/corpus/electronic/test_band_reference.py` | `psk_tmd.corpus.band_reference` → `psk_tmd.corpus.electronic.band_reference` |
| `tests/corpus/test_cardenas_reference.py:6` | `tests/corpus/electronic/test_cardenas_reference.py` | `psk_tmd.corpus.cardenas_reference` → `psk_tmd.corpus.electronic.cardenas_reference` |
| `tests/corpus/test_compound_electronegativity_real.py:3` | `tests/corpus/electronic/test_compound_electronegativity_real.py` | `psk_tmd.corpus.cardenas_reference` → `psk_tmd.corpus.electronic.cardenas_reference` |
| `tests/corpus/test_compound_electronegativity_real.py:6` | `tests/corpus/electronic/test_compound_electronegativity_real.py` | `psk_tmd.corpus.compound_electronegativity` → `psk_tmd.corpus.electronic.compound_electronegativity` |
| `tests/corpus/test_compound_electronegativity.py:9` | `tests/corpus/electronic/test_compound_electronegativity.py` | `psk_tmd.corpus.compound_electronegativity` → `psk_tmd.corpus.electronic.compound_electronegativity` |
| `tests/corpus/test_electronegativity_qc.py:12` | `tests/corpus/electronic/test_electronegativity_qc.py` | `psk_tmd.corpus.electronegativity_qc` → `psk_tmd.corpus.electronic.electronegativity_qc` |
| `tests/corpus/test_electronegativity.py:9` | `tests/corpus/electronic/test_electronegativity.py` | `psk_tmd.corpus.electronegativity` → `psk_tmd.corpus.electronic.electronegativity` |
| `tests/corpus/test_pubchem_reference_build.py:4` | `tests/corpus/electronic/test_pubchem_reference_build.py` | `psk_tmd.corpus.electronegativity` → `psk_tmd.corpus.electronic.electronegativity` |
| `scripts/build_cardenas_electronegativity_reference.py:5` | `scripts/build_cardenas_electronegativity_reference.py` | `psk_tmd.corpus.cardenas_reference` → `psk_tmd.corpus.electronic.cardenas_reference` |
| `scripts/compare_electronegativity_references.py:3` | `scripts/compare_electronegativity_references.py` | `psk_tmd.corpus.electronegativity_qc` → `psk_tmd.corpus.electronic.electronegativity_qc` |
| `scripts/fetch_pubchem_electronegativity_reference.py:7` | `scripts/fetch_pubchem_electronegativity_reference.py` | `psk_tmd.corpus.electronegativity` → `psk_tmd.corpus.electronic.electronegativity` |
| `scripts/preview_compound_electronegativity.py:1` | `scripts/preview_compound_electronegativity.py` | `psk_tmd.corpus.cardenas_reference` → `psk_tmd.corpus.electronic.cardenas_reference` |
| `scripts/preview_compound_electronegativity.py:4` | `scripts/preview_compound_electronegativity.py` | `psk_tmd.corpus.compound_electronegativity` → `psk_tmd.corpus.electronic.compound_electronegativity` |

**Entrypoints / references:** Script consumers listed above retain their current file entrypoints in this source unit. This is an import update, not permission to relocate or execute them. Shared models/config/data references stay unchanged.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/electronic/test_band_calculation.py', 'tests/corpus/electronic/test_band_reference.py', 'tests/corpus/electronic/test_cardenas_reference.py', 'tests/corpus/electronic/test_electronegativity.py', 'tests/corpus/electronic/test_compound_electronegativity.py', 'tests/corpus/electronic/test_compound_electronegativity_real.py', 'tests/corpus/electronic/test_electronegativity_qc.py', 'tests/corpus/electronic/test_pubchem_reference_build.py', 'tests/corpus/test_material_band_calculation.py')
```


**Validation / stop:** apply D2 and G. Validate moved modules plus listed consumer files, exact canonical resolution, test collection and relevant scientific invariants. No broad exports, fixture rewrite, formula or schema adjustment.

### D7. U6: Electronic evidence extraction and record construction — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. Preserve complete formula identities, source offsets/text, ambiguity handling, pattern order and error behavior. Update affected band-builder/preview script imports without executing them.

**Exact candidate moves (12):**

- C012: `src/psk_tmd/corpus/band_candidates.py` → `src/psk_tmd/corpus/electronic/band_candidates.py`.
- C013: `src/psk_tmd/corpus/band_claim_context.py` → `src/psk_tmd/corpus/electronic/band_claim_context.py`.
- C014: `src/psk_tmd/corpus/band_claims.py` → `src/psk_tmd/corpus/electronic/band_claims.py`.
- C015: `src/psk_tmd/corpus/band_material_assignment.py` → `src/psk_tmd/corpus/electronic/band_material_assignment.py`.
- C017: `src/psk_tmd/corpus/band_structured_extraction.py` → `src/psk_tmd/corpus/electronic/band_structured_extraction.py`.
- C028: `src/psk_tmd/corpus/material_band_record_builder.py` → `src/psk_tmd/corpus/electronic/material_band_record_builder.py`.
- C089: `tests/corpus/test_band_candidates.py` → `tests/corpus/electronic/test_band_candidates.py`.
- C090: `tests/corpus/test_band_claim_context.py` → `tests/corpus/electronic/test_band_claim_context.py`.
- C091: `tests/corpus/test_band_claims.py` → `tests/corpus/electronic/test_band_claims.py`.
- C092: `tests/corpus/test_band_material_assignment.py` → `tests/corpus/electronic/test_band_material_assignment.py`.
- C094: `tests/corpus/test_band_structured_extraction.py` → `tests/corpus/electronic/test_band_structured_extraction.py`.
- C105: `tests/corpus/test_material_band_record_builder.py` → `tests/corpus/electronic/test_material_band_record_builder.py`.

**Additions:** None.

**Directly affected imports:** only the following module-path substitutions, keeping all imported symbols/aliases from the Stage 2 ledger.

| Original consumer / line | Consumer during unit | Old module → canonical module |
|---|---|---|
| `src/psk_tmd/corpus/band_claims.py:10` | `src/psk_tmd/corpus/electronic/band_claims.py` | `psk_tmd.corpus.band_candidates` → `psk_tmd.corpus.electronic.band_candidates` |
| `src/psk_tmd/corpus/band_claims.py:17` | `src/psk_tmd/corpus/electronic/band_claims.py` | `psk_tmd.corpus.band_claim_context` → `psk_tmd.corpus.electronic.band_claim_context` |
| `src/psk_tmd/corpus/band_material_assignment.py:11` | `src/psk_tmd/corpus/electronic/band_material_assignment.py` | `psk_tmd.corpus.band_claims` → `psk_tmd.corpus.electronic.band_claims` |
| `src/psk_tmd/corpus/band_structured_extraction.py:14` | `src/psk_tmd/corpus/electronic/band_structured_extraction.py` | `psk_tmd.corpus.band_candidates` → `psk_tmd.corpus.electronic.band_candidates` |
| `src/psk_tmd/corpus/band_structured_extraction.py:17` | `src/psk_tmd/corpus/electronic/band_structured_extraction.py` | `psk_tmd.corpus.band_claim_context` → `psk_tmd.corpus.electronic.band_claim_context` |
| `src/psk_tmd/corpus/band_structured_extraction.py:20` | `src/psk_tmd/corpus/electronic/band_structured_extraction.py` | `psk_tmd.corpus.band_material_assignment` → `psk_tmd.corpus.electronic.band_material_assignment` |
| `src/psk_tmd/corpus/material_band_record_builder.py:14` | `src/psk_tmd/corpus/electronic/material_band_record_builder.py` | `psk_tmd.corpus.band_candidates` → `psk_tmd.corpus.electronic.band_candidates` |
| `src/psk_tmd/corpus/material_band_record_builder.py:17` | `src/psk_tmd/corpus/electronic/material_band_record_builder.py` | `psk_tmd.corpus.band_structured_extraction` → `psk_tmd.corpus.electronic.band_structured_extraction` |
| `tests/corpus/test_band_candidates.py:3` | `tests/corpus/electronic/test_band_candidates.py` | `psk_tmd.corpus.band_candidates` → `psk_tmd.corpus.electronic.band_candidates` |
| `tests/corpus/test_band_claim_context.py:6` | `tests/corpus/electronic/test_band_claim_context.py` | `psk_tmd.corpus.band_claim_context` → `psk_tmd.corpus.electronic.band_claim_context` |
| `tests/corpus/test_band_claims.py:8` | `tests/corpus/electronic/test_band_claims.py` | `psk_tmd.corpus.band_candidates` → `psk_tmd.corpus.electronic.band_candidates` |
| `tests/corpus/test_band_claims.py:11` | `tests/corpus/electronic/test_band_claims.py` | `psk_tmd.corpus.band_claims` → `psk_tmd.corpus.electronic.band_claims` |
| `tests/corpus/test_band_material_assignment.py:8` | `tests/corpus/electronic/test_band_material_assignment.py` | `psk_tmd.corpus.band_candidates` → `psk_tmd.corpus.electronic.band_candidates` |
| `tests/corpus/test_band_material_assignment.py:11` | `tests/corpus/electronic/test_band_material_assignment.py` | `psk_tmd.corpus.band_claims` → `psk_tmd.corpus.electronic.band_claims` |
| `tests/corpus/test_band_material_assignment.py:14` | `tests/corpus/electronic/test_band_material_assignment.py` | `psk_tmd.corpus.band_material_assignment` → `psk_tmd.corpus.electronic.band_material_assignment` |
| `tests/corpus/test_band_structured_extraction.py:12` | `tests/corpus/electronic/test_band_structured_extraction.py` | `psk_tmd.corpus.band_candidates` → `psk_tmd.corpus.electronic.band_candidates` |
| `tests/corpus/test_band_structured_extraction.py:15` | `tests/corpus/electronic/test_band_structured_extraction.py` | `psk_tmd.corpus.band_structured_extraction` → `psk_tmd.corpus.electronic.band_structured_extraction` |
| `tests/corpus/test_material_band_record_builder.py:12` | `tests/corpus/electronic/test_material_band_record_builder.py` | `psk_tmd.corpus.band_candidates` → `psk_tmd.corpus.electronic.band_candidates` |
| `tests/corpus/test_material_band_record_builder.py:15` | `tests/corpus/electronic/test_material_band_record_builder.py` | `psk_tmd.corpus.band_structured_extraction` → `psk_tmd.corpus.electronic.band_structured_extraction` |
| `tests/corpus/test_material_band_record_builder.py:18` | `tests/corpus/electronic/test_material_band_record_builder.py` | `psk_tmd.corpus.material_band_record_builder` → `psk_tmd.corpus.electronic.material_band_record_builder` |
| `scripts/build_pilot_material_band_records.py:13` | `scripts/build_pilot_material_band_records.py` | `psk_tmd.corpus.band_structured_extraction` → `psk_tmd.corpus.electronic.band_structured_extraction` |
| `scripts/build_pilot_material_band_records.py:16` | `scripts/build_pilot_material_band_records.py` | `psk_tmd.corpus.material_band_record_builder` → `psk_tmd.corpus.electronic.material_band_record_builder` |
| `scripts/preview_pilot_band_extraction.py:10` | `scripts/preview_pilot_band_extraction.py` | `psk_tmd.corpus.band_structured_extraction` → `psk_tmd.corpus.electronic.band_structured_extraction` |

**Entrypoints / references:** Script consumers listed above retain their current file entrypoints in this source unit. This is an import update, not permission to relocate or execute them. Shared models/config/data references stay unchanged.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/electronic/test_band_candidates.py', 'tests/corpus/electronic/test_band_claim_context.py', 'tests/corpus/electronic/test_band_claims.py', 'tests/corpus/electronic/test_band_material_assignment.py', 'tests/corpus/electronic/test_band_structured_extraction.py', 'tests/corpus/electronic/test_material_band_record_builder.py')
```


**Validation / stop:** apply D2 and G. Validate moved modules plus listed consumer files, exact canonical resolution, test collection and relevant scientific invariants. No broad exports, fixture rewrite, formula or schema adjustment.

### D8. U7: Electronic material/pair calculation orchestration — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. Preserve current-work gating, non-mutating model_copy behavior, sign/role eligibility and record links. Update standardization/alignment scripts only at import sites; no output regeneration.

**Exact candidate moves (4):**

- C027: `src/psk_tmd/corpus/material_band_calculation.py` → `src/psk_tmd/corpus/electronic/material_band_calculation.py`.
- C031: `src/psk_tmd/corpus/pair_band_alignment.py` → `src/psk_tmd/corpus/electronic/pair_band_alignment.py`.
- C104: `tests/corpus/test_material_band_calculation.py` → `tests/corpus/electronic/test_material_band_calculation.py`.
- C108: `tests/corpus/test_pair_band_alignment.py` → `tests/corpus/electronic/test_pair_band_alignment.py`.

**Additions:** None.

**Directly affected imports:** only the following module-path substitutions, keeping all imported symbols/aliases from the Stage 2 ledger.

| Original consumer / line | Consumer during unit | Old module → canonical module |
|---|---|---|
| `tests/corpus/test_material_band_calculation.py:12` | `tests/corpus/electronic/test_material_band_calculation.py` | `psk_tmd.corpus.material_band_calculation` → `psk_tmd.corpus.electronic.material_band_calculation` |
| `tests/corpus/test_pair_band_alignment.py:11` | `tests/corpus/electronic/test_pair_band_alignment.py` | `psk_tmd.corpus.pair_band_alignment` → `psk_tmd.corpus.electronic.pair_band_alignment` |
| `scripts/build_pilot_pair_band_alignments.py:17` | `scripts/build_pilot_pair_band_alignments.py` | `psk_tmd.corpus.pair_band_alignment` → `psk_tmd.corpus.electronic.pair_band_alignment` |
| `scripts/standardize_pilot_material_band_records.py:13` | `scripts/standardize_pilot_material_band_records.py` | `psk_tmd.corpus.material_band_calculation` → `psk_tmd.corpus.electronic.material_band_calculation` |

**Entrypoints / references:** Script consumers listed above retain their current file entrypoints in this source unit. This is an import update, not permission to relocate or execute them. Shared models/config/data references stay unchanged.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/electronic/test_material_band_calculation.py', 'tests/corpus/electronic/test_pair_band_alignment.py')
```


**Validation / stop:** apply D2 and G. Validate moved modules plus listed consumer files, exact canonical resolution, test collection and relevant scientific invariants. No broad exports, fixture rewrite, formula or schema adjustment.

### D9. S1: Development logging demonstration — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. After common logging baseline review; preserve import-time behavior, never import as smoke test.

**Exact candidate moves (1):**

- C179: `scripts/demo_logging.py` → `scripts/development/demo_logging.py`.

**Additions:** None.

**Directly affected imports:** No new source-import substitution in this script-only unit. Relevant imports must already have been updated by the preceding source units; compare against that accepted pre-move hash.


**Entrypoints / references:** Each listed scripts/old_name.py becomes the exact new scripts/group/old_name.py file invocation. Arguments and repository-root CWD stay unchanged. Stage 3 found no in-repository operational caller; preserve historical audit references. Unknown external callers must be resolved at V0. No shim is included.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/common/test_logging_utils.py')
```


**Validation / stop:** apply D2 and G. AST parse these moved files without importing them; verify byte hashes against the immediate pre-move baseline and static entrypoint defaults/path roots. Library tests are supporting checks, not proof of script I/O equivalence. Never run live previews or data writers.

### D10. S2: Local reference utilities — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. After Stage 2 U5 import updates; preserve CWD-relative reference paths.

**Exact candidate moves (2):**

- C170: `scripts/build_cardenas_electronegativity_reference.py` → `scripts/references/build_cardenas_electronegativity_reference.py`.
- C178: `scripts/compare_electronegativity_references.py` → `scripts/references/compare_electronegativity_references.py`.

**Additions:** None.

**Directly affected imports:** No new source-import substitution in this script-only unit. Relevant imports must already have been updated by the preceding source units; compare against that accepted pre-move hash.


**Entrypoints / references:** Each listed scripts/old_name.py becomes the exact new scripts/group/old_name.py file invocation. Arguments and repository-root CWD stay unchanged. Stage 3 found no in-repository operational caller; preserve historical audit references. Unknown external callers must be resolved at V0. No shim is included.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/electronic/test_cardenas_reference.py', 'tests/corpus/electronic/test_electronegativity_qc.py')
```


**Validation / stop:** apply D2 and G. AST parse these moved files without importing them; verify byte hashes against the immediate pre-move baseline and static entrypoint defaults/path roots. Library tests are supporting checks, not proof of script I/O equivalence. Never run live previews or data writers.

### D11. S3: Live reference fetch entrypoint — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. After U5; static-only validation, no PubChem fetch.

**Exact candidate moves (1):**

- C180: `scripts/fetch_pubchem_electronegativity_reference.py` → `scripts/references/fetch_pubchem_electronegativity_reference.py`.

**Additions:** None.

**Directly affected imports:** No new source-import substitution in this script-only unit. Relevant imports must already have been updated by the preceding source units; compare against that accepted pre-move hash.


**Entrypoints / references:** Each listed scripts/old_name.py becomes the exact new scripts/group/old_name.py file invocation. Arguments and repository-root CWD stay unchanged. Stage 3 found no in-repository operational caller; preserve historical audit references. Unknown external callers must be resolved at V0. No shim is included.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/electronic/test_electronegativity.py', 'tests/corpus/electronic/test_pubchem_reference_build.py')
```


**Validation / stop:** apply D2 and G. AST parse these moved files without importing them; verify byte hashes against the immediate pre-move baseline and static entrypoint defaults/path roots. Library tests are supporting checks, not proof of script I/O equivalence. Never run live previews or data writers.

### D12. S4: Electronic pilot utilities — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. After U1/U5/U6/U7; preserve embedded pairs/formulas and all pilot I/O.

**Exact candidate moves (6):**

- C173: `scripts/build_pilot_material_band_records.py` → `scripts/electronic/build_pilot_material_band_records.py`.
- C174: `scripts/build_pilot_pair_band_alignments.py` → `scripts/electronic/build_pilot_pair_band_alignments.py`.
- C182: `scripts/inspect_pilot_band_text.py` → `scripts/electronic/inspect_pilot_band_text.py`.
- C187: `scripts/preview_compound_electronegativity.py` → `scripts/electronic/preview_compound_electronegativity.py`.
- C198: `scripts/preview_pilot_band_extraction.py` → `scripts/electronic/preview_pilot_band_extraction.py`.
- C206: `scripts/standardize_pilot_material_band_records.py` → `scripts/electronic/standardize_pilot_material_band_records.py`.

**Additions:** None.

**Directly affected imports:** No new source-import substitution in this script-only unit. Relevant imports must already have been updated by the preceding source units; compare against that accepted pre-move hash.


**Entrypoints / references:** Each listed scripts/old_name.py becomes the exact new scripts/group/old_name.py file invocation. Arguments and repository-root CWD stay unchanged. Stage 3 found no in-repository operational caller; preserve historical audit references. Unknown external callers must be resolved at V0. No shim is included.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/electronic', 'tests/corpus/documents/test_pdf_text.py')
```


**Validation / stop:** apply D2 and G. AST parse these moved files without importing them; verify byte hashes against the immediate pre-move baseline and static entrypoint defaults/path roots. Library tests are supporting checks, not proof of script I/O equivalence. Never run live previews or data writers.

### D13. S5: Extraction and aggregation label utilities — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. After U1/U2/U3; preserve CLI defaults, extraction exports and evidence identity.

**Exact candidate moves (6):**

- C171: `scripts/build_pair_mechanism_labels.py` → `scripts/labels/build_pair_mechanism_labels.py`.
- C181: `scripts/inspect_mechanism_extraction.py` → `scripts/labels/inspect_mechanism_extraction.py`.
- C183: `scripts/inspect_pilot_passages.py` → `scripts/labels/inspect_pilot_passages.py`.
- C193: `scripts/preview_mechanism_records.py` → `scripts/labels/preview_mechanism_records.py`.
- C196: `scripts/preview_pair_candidates.py` → `scripts/labels/preview_pair_candidates.py`.
- C197: `scripts/preview_pair_mechanism_aggregation.py` → `scripts/labels/preview_pair_mechanism_aggregation.py`.

**Additions:** None.

**Directly affected imports:** No new source-import substitution in this script-only unit. Relevant imports must already have been updated by the preceding source units; compare against that accepted pre-move hash.


**Entrypoints / references:** Each listed scripts/old_name.py becomes the exact new scripts/group/old_name.py file invocation. Arguments and repository-root CWD stay unchanged. Stage 3 found no in-repository operational caller; preserve historical audit references. Unknown external callers must be resolved at V0. No shim is included.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/extraction', 'tests/corpus/labels/test_mechanism_aggregation.py', 'tests/corpus/test_builders.py', 'tests/corpus/documents/test_pdf_text.py')
```


**Validation / stop:** apply D2 and G. AST parse these moved files without importing them; verify byte hashes against the immediate pre-move baseline and static entrypoint defaults/path roots. Library tests are supporting checks, not proof of script I/O equivalence. Never run live previews or data writers.

### D14. S7: Offline discovery utilities — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. Independent of source moves; frozen artifacts are inputs/outputs, not validation fixtures to regenerate.

**Exact candidate moves (5):**

- C161: `scripts/apply_pilot_association_qc.py` → `scripts/discovery/apply_pilot_association_qc.py`.
- C189: `scripts/preview_discovery_execution_plan.py` → `scripts/discovery/preview_discovery_execution_plan.py`.
- C190: `scripts/preview_discovery_queries.py` → `scripts/discovery/preview_discovery_queries.py`.
- C200: `scripts/rescreen_pilot_discovery.py` → `scripts/discovery/rescreen_pilot_discovery.py`.
- C201: `scripts/review_pilot_discovery.py` → `scripts/discovery/review_pilot_discovery.py`.

**Additions:** None.

**Directly affected imports:** No new source-import substitution in this script-only unit. Relevant imports must already have been updated by the preceding source units; compare against that accepted pre-move hash.


**Entrypoints / references:** Each listed scripts/old_name.py becomes the exact new scripts/group/old_name.py file invocation. Arguments and repository-root CWD stay unchanged. Stage 3 found no in-repository operational caller; preserve historical audit references. Unknown external callers must be resolved at V0. No shim is included.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/discovery/test_query_strategy.py', 'tests/corpus/discovery/test_execution_plan.py', 'tests/corpus/discovery/test_screening.py', 'tests/corpus/discovery/test_association.py', 'tests/corpus/discovery/test_selection.py')
```


**Validation / stop:** apply D2 and G. AST parse these moved files without importing them; verify byte hashes against the immediate pre-move baseline and static entrypoint defaults/path roots. Library tests are supporting checks, not proof of script I/O equivalence. Never run live previews or data writers.

### D15. S8: Live discovery entrypoints — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. Independent of source moves; no provider execution, including previews.

**Exact candidate moves (5):**

- C186: `scripts/preview_combined_discovery.py` → `scripts/discovery/preview_combined_discovery.py`.
- C188: `scripts/preview_crossref_discovery.py` → `scripts/discovery/preview_crossref_discovery.py`.
- C191: `scripts/preview_discovery_runner.py` → `scripts/discovery/preview_discovery_runner.py`.
- C195: `scripts/preview_openalex_discovery.py` → `scripts/discovery/preview_openalex_discovery.py`.
- C203: `scripts/run_pilot_discovery.py` → `scripts/discovery/run_pilot_discovery.py`.

**Additions:** None.

**Directly affected imports:** No new source-import substitution in this script-only unit. Relevant imports must already have been updated by the preceding source units; compare against that accepted pre-move hash.


**Entrypoints / references:** Each listed scripts/old_name.py becomes the exact new scripts/group/old_name.py file invocation. Arguments and repository-root CWD stay unchanged. Stage 3 found no in-repository operational caller; preserve historical audit references. Unknown external callers must be resolved at V0. No shim is included.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/discovery')
```


**Validation / stop:** apply D2 and G. AST parse these moved files without importing them; verify byte hashes against the immediate pre-move baseline and static entrypoint defaults/path roots. Library tests are supporting checks, not proof of script I/O equivalence. Never run live previews or data writers.

### D16. S9: Offline access preparation — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. Keep discovery/access/acquisition source boundaries. Preserve policy sequence and recorded licenses.

**Exact candidate moves (14):**

- C157: `scripts/add_pilot_arxiv_license_evidence.py` → `scripts/access/add_pilot_arxiv_license_evidence.py`.
- C158: `scripts/apply_pilot_acquisition_blockers.py` → `scripts/access/apply_pilot_acquisition_blockers.py`.
- C159: `scripts/apply_pilot_acquisition_decisions.py` → `scripts/access/apply_pilot_acquisition_decisions.py`.
- C160: `scripts/apply_pilot_acquisition_route_proposals.py` → `scripts/access/apply_pilot_acquisition_route_proposals.py`.
- C162: `scripts/apply_pilot_combined_policy_resolution.py` → `scripts/access/apply_pilot_combined_policy_resolution.py`.
- C163: `scripts/apply_pilot_elsevier_api_requests.py` → `scripts/access/apply_pilot_elsevier_api_requests.py`.
- C164: `scripts/apply_pilot_license_policy.py` → `scripts/access/apply_pilot_license_policy.py`.
- C165: `scripts/apply_pilot_oa_acquisition_eligibility.py` → `scripts/access/apply_pilot_oa_acquisition_eligibility.py`.
- C166: `scripts/apply_pilot_openalex_location_classification.py` → `scripts/access/apply_pilot_openalex_location_classification.py`.
- C167: `scripts/apply_pilot_openalex_resolution.py` → `scripts/access/apply_pilot_openalex_resolution.py`.
- C168: `scripts/apply_pilot_provider_identification.py` → `scripts/access/apply_pilot_provider_identification.py`.
- C169: `scripts/apply_pilot_route_refinement.py` → `scripts/access/apply_pilot_route_refinement.py`.
- C172: `scripts/build_pilot_initial_access_records.py` → `scripts/access/build_pilot_initial_access_records.py`.
- C175: `scripts/build_pilot_provider_policy_evidence.py` → `scripts/access/build_pilot_provider_policy_evidence.py`.

**Additions:** None.

**Directly affected imports:** No new source-import substitution in this script-only unit. Relevant imports must already have been updated by the preceding source units; compare against that accepted pre-move hash.


**Entrypoints / references:** Each listed scripts/old_name.py becomes the exact new scripts/group/old_name.py file invocation. Arguments and repository-root CWD stay unchanged. Stage 3 found no in-repository operational caller; preserve historical audit references. Unknown external callers must be resolved at V0. No shim is included.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/access')
```


**Validation / stop:** apply D2 and G. AST parse these moved files without importing them; verify byte hashes against the immediate pre-move baseline and static entrypoint defaults/path roots. Library tests are supporting checks, not proof of script I/O equivalence. Never run live previews or data writers.

### D17. S10: Credential and live access entrypoints — PROVISIONAL

**Prerequisites:** accepted V0 and all preceding non-held units in D1; unit-specific approval. Static-only checks; no key-read, URL verification, OpenAlex or Elsevier execution.

**Exact candidate moves (6):**

- C176: `scripts/check_elsevier_api_readiness.py` → `scripts/access/check_elsevier_api_readiness.py`.
- C192: `scripts/preview_elsevier_api_smoke_test.py` → `scripts/access/preview_elsevier_api_smoke_test.py`.
- C194: `scripts/preview_openalex_access_evidence.py` → `scripts/access/preview_openalex_access_evidence.py`.
- C199: `scripts/preview_pilot_url_verification.py` → `scripts/access/preview_pilot_url_verification.py`.
- C204: `scripts/run_pilot_openalex_access.py` → `scripts/access/run_pilot_openalex_access.py`.
- C205: `scripts/run_pilot_url_verification.py` → `scripts/access/run_pilot_url_verification.py`.

**Additions:** None.

**Directly affected imports:** No new source-import substitution in this script-only unit. Relevant imports must already have been updated by the preceding source units; compare against that accepted pre-move hash.


**Entrypoints / references:** Each listed scripts/old_name.py becomes the exact new scripts/group/old_name.py file invocation. Arguments and repository-root CWD stay unchanged. Stage 3 found no in-repository operational caller; preserve historical audit references. Unknown external callers must be resolved at V0. No shim is included.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/access')
```


**Validation / stop:** apply D2 and G. AST parse these moved files without importing them; verify byte hashes against the immediate pre-move baseline and static entrypoint defaults/path roots. Library tests are supporting checks, not proof of script I/O equivalence. Never run live previews or data writers.

### D18. U4: Pair review module — ON HOLD

**Prerequisites:** accepted V0 and all preceding non-held units in D1; explicit human release of source/test label-review hold. HOLD until disagreement/pilot authority questions are reviewed. Structural relocation only, preserving all four pilot IDs and current outcomes; any behavioral repair is a separate task.

**Exact candidate moves (3):**

- C033: `src/psk_tmd/corpus/pair_label_review.py` → `src/psk_tmd/corpus/labels/pair_label_review.py`.
- C110: `tests/corpus/test_pair_label_review.py` → `tests/corpus/labels/test_pair_label_review.py`.
- C113: `tests/corpus/test_pilot_pair_label_review.py` → `tests/corpus/labels/test_pilot_pair_label_review.py`.

**Additions:** None.

**Directly affected imports:** only the following module-path substitutions, keeping all imported symbols/aliases from the Stage 2 ledger.

| Original consumer / line | Consumer during unit | Old module → canonical module |
|---|---|---|
| `tests/corpus/test_pair_label_review.py:12` | `tests/corpus/labels/test_pair_label_review.py` | `psk_tmd.corpus.pair_label_review` → `psk_tmd.corpus.labels.pair_label_review` |
| `tests/corpus/test_pilot_pair_label_review.py:13` | `tests/corpus/labels/test_pilot_pair_label_review.py` | `psk_tmd.corpus.pair_label_review` → `psk_tmd.corpus.labels.pair_label_review` |
| `scripts/review_pilot_pair_mechanism_labels.py:6` | `scripts/review_pilot_pair_mechanism_labels.py` | `psk_tmd.corpus.pair_label_review` → `psk_tmd.corpus.labels.pair_label_review` |
| `scripts/review_pilot_pair_mechanism_labels.py:7` | `scripts/review_pilot_pair_mechanism_labels.py` | `psk_tmd.corpus.pair_label_review` → `psk_tmd.corpus.labels.pair_label_review` |

**Entrypoints / references:** Script consumers listed above retain their current file entrypoints in this source unit. This is an import update, not permission to relocate or execute them. Shared models/config/data references stay unchanged.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/labels/test_pair_label_review.py', 'tests/corpus/labels/test_pilot_pair_label_review.py')
```

**Hold acceptance:** independent scientific review must explicitly approve preserving existing behavior for a structural move or request a separate behavior task first. Do not clear/restore disagreement flags, remove the shadowed helper, reconcile review notes, or change ML labels in this unit.

**Validation / stop:** apply D2 and G. Validate moved modules plus listed consumer files, exact canonical resolution, test collection and relevant scientific invariants. No broad exports, fixture rewrite, formula or schema adjustment.

### D19. S6: Pilot label-review entrypoint — ON HOLD

**Prerequisites:** accepted V0 and all preceding non-held units in D1; explicit human release of script label-review hold and accepted U4. HOLD with Stage 2 U4 pending explicit scientific review; preserve local helper and current behavior in a structural move.

**Exact candidate moves (1):**

- C202: `scripts/review_pilot_pair_mechanism_labels.py` → `scripts/labels/review_pilot_pair_mechanism_labels.py`.

**Additions:** None.

**Directly affected imports:** No new source-import substitution in this script-only unit. Relevant imports must already have been updated by the preceding source units; compare against that accepted pre-move hash.


**Entrypoints / references:** Each listed scripts/old_name.py becomes the exact new scripts/group/old_name.py file invocation. Arguments and repository-root CWD stay unchanged. Stage 3 found no in-repository operational caller; preserve historical audit references. Unknown external callers must be resolved at V0. No shim is included.

**Targeted pytest arguments to approved runner (not executed):**

```powershell
$refactorTestArgs = @('-q', 'tests/corpus/labels/test_pair_label_review.py', 'tests/corpus/labels/test_pilot_pair_label_review.py')
```

**Hold acceptance:** independent scientific review must explicitly approve preserving existing behavior for a structural move or request a separate behavior task first. Do not clear/restore disagreement flags, remove the shadowed helper, reconcile review notes, or change ML labels in this unit.

**Validation / stop:** apply D2 and G. AST parse these moved files without importing them; verify byte hashes against the immediate pre-move baseline and static entrypoint defaults/path roots. Library tests are supporting checks, not proof of script I/O equivalence. Never run live previews or data writers.

## E. Compatibility — PROVISIONAL options, no wrappers approved

### E1. Source imports

Option A: approve a deliberate public import-path break, update every known internal caller to canonical paths and document exact external impact. Unknown notebooks/serialized Python artifacts must be addressed before approval.

Option B: approve bounded explicit forwarding modules for the other 25 moved source modules at their old paths, plus separately approved extraction package exports. Import the original canonical objects; do not copy definitions, use wildcard exports or eagerly import entire groups. Approve exact symbol lists from Stage 2's definition/import ledger, including currently used constants. Counts/tree in B/C exclude these optional additions.

Forwarding preserves object identity when correctly implemented but does not preserve defining __module__, assignment to old module globals, monkeypatch propagation, introspection, all pickle/joblib expectations or absence of import cycles. No observed pickle/joblib use is not proof of no external serialized consumers. Compatibility tests must reflect actual approved callers.

### E2. extraction.py → extraction/ special package boundary

U2 is one atomic connected 6-source/6-test migration. Move the full implementation to extraction/mechanism.py, introduce the two explicit initializers and update all D-listed callers. Never retain extraction.py beside extraction/ and rely on import precedence.

Source extraction/__init__.py may be empty under Option A, or explicitly re-export approved mechanism classes/functions/constants under Option B. Do not import builders, labels or postprocessing there. Test collection uses the new tests/corpus/extraction package and test_mechanism filename; do not add ancestor test initializers or change pytest import mode to hide collisions. The module becomes a package even when old from-imports are supported; that is a real compatibility decision.

### E3. Script-file entrypoints

A source wrapper does not preserve `python scripts/name.py`. Script compatibility is an independent choice:
- Option 1: accept the path change and update identified shell/IDE/scheduler commands to the exact C destination, preserving CWD and CLI arguments.
- Option 2: separately approve narrow old-path entrypoint shims after identifying actual callers. Specify invocation semantics, exit codes, __name__, __file__, logging identity, sys.path, argument forwarding and exceptions; no wrapper implementation is selected here.

Do not automatically adopt runpy/import wrappers or a new python -m convention. demo_logging executes at import and changes logging; the historical root-depth scripts stay put. Generic shims can change behavior and are not a zero-risk fallback. Any shims increase file counts and must be added to a revised exact allowance before the unit.

### E4. Held review surfaces

Both source import and script entrypoint choices for pair_label_review stay ON HOLD. Source tests exercise the source helper; the script's local review_pilot_labels shadows the import. A forwarding module cannot reconcile those semantics. Retain all four current files untouched until explicit release. No "unused import" cleanup is permitted as a workaround.

## F. Separate future PRE-REFACTOR VALIDATION CHECKPOINT (V0) — PROVISIONAL / NOT EXECUTED

V0 is a new, explicitly approved task before any move. Audit hash verification in A is not this checkpoint. No interpreter, import, pytest collection, test, project script, credential loader or pilot hashing operation described here was executed during Stage 4.

### F1. Required checkpoint outputs and approval gate

The researcher must approve the interpreter, isolated process/environment, offline controls, temp/log locations, protected-data manifest scope and test commands first. V0 should produce a durable baseline containing:

| Check | Required evidence | Acceptance / stop |
|---|---|---|
| Repository identity | cwd, branch, HEAD, full status, allowed pre-existing files | Matches approved checkpoint; unexpected modification stops. |
| Interpreter/dependencies | actual executable/version; versions of declared distributions and pytest | Distinguish installed versions from requirements and >=3.10 vs guidance 3.10.11; no automatic install or upgrade. |
| Package resolution | psk_tmd spec origin before import; canonical source/config paths afterward | Must resolve to this checkout, not another clone/site-package. Stop before inspecting/importing a foreign project. |
| Test collection | complete node IDs/count, skips, warnings/errors under agreed guard | Establish real count; 77 files is not a case count. No lost/duplicate tests or hidden collection side effects. |
| Full offline pytest | exact command, exit code, summary and decision-relevant failures | Accepted passing baseline or explicitly resolved pre-existing issue; no move while baseline is uncertain. |
| Scientific contracts | selected invariant tests and schema/identifier/reference expectations | Preserve existing behavior without scientifically endorsing unresolved issues. |
| Protected artifacts | relative path, byte length, SHA-256, file-set membership; expected missing paths recorded | Durable before-state for all protected pilot/reference/article files; no contents logged. |
| Entrypoint assumptions | cwd, package origin, CLI options/defaults, root calculations and known operational callers | Explicit decision on old-path compatibility and static/runtime validation gap. |
| Environment/guard audit | disabled credential loading, clean inherited environment, restricted network, allowed writes, zero forbidden operation attempts | Guard is not a complete sandbox; do not claim isolation without evidence. |

V0 artifacts must be separately authorized in an ignored, non-secret location such as a new unique run directory under tmp/refactor_validation/. This is a **proposed location**, not a file/directory created or authorized now. Retain a human-accessible durable manifest/checkpoint; ignored files alone are not durable backup or Git recovery.

### F2. Interpreter and package checks — proposed commands only

Run only in the researcher-approved clean environment, from the verified repository. Do not print environment variables, pip configuration, direct_url metadata, request headers or credentials. Avoid pip freeze as a substitute for safe version metadata; the editable VCS line in requirements is already a separate discrepancy.

```powershell
Set-Location -LiteralPath 'D:\PhD\Implement\psk-tmd-ml'
python --version
python -B -c "import sys; print('executable=' + sys.executable); print('version=' + sys.version)"
python -B -c "from importlib.metadata import version; names = ['psk-tmd-ml','pydantic','pydantic_core','pymupdf','pytest','python-dotenv','certifi']; [print(n + '==' + version(n)) for n in names]"
```

These are selected package-version checks, not a complete dependency solver. Compare all requirements declarations against installed distribution-name/version metadata in V0 without displaying potentially credential-bearing package source URLs. Missing distributions or mismatches require a human environment decision, not pip install or a network request. Inspect the chosen interpreter's startup configuration before relying on an in-process guard: .pth/sitecustomize/usercustomize code can run before these snippets.

Package resolution check (imports only empty psk_tmd and common.config after verifying the top-level origin; no script or access-credential import):

```powershell
$refactorResolutionCheck = @'
from pathlib import Path
import importlib.util
import sys

root = Path.cwd().resolve()
assert root == Path(r"D:\PhD\Implement\psk-tmd-ml").resolve()
expected = root / "src" / "psk_tmd" / "__init__.py"
spec = importlib.util.find_spec("psk_tmd")
assert spec is not None and spec.origin is not None
assert Path(spec.origin).resolve() == expected.resolve(), "Wrong psk_tmd checkout"
import psk_tmd
from psk_tmd.common import config
assert Path(config.__file__).resolve() == (root / "src/psk_tmd/common/config.py").resolve()
assert config.PROJECT_ROOT.resolve() == root
print("package_origin=" + str(Path(psk_tmd.__file__).resolve()))
print("project_root=" + str(config.PROJECT_ROOT.resolve()))
print("executable=" + sys.executable)
'@
$refactorResolutionCheck | python -B -
$refactorResolutionExit = $LASTEXITCODE
Write-Output "resolution_exit=$refactorResolutionExit"
```

Do not silently inject src into sys.path to make a failing direct-script environment appear correct. Pytest's configured pythonpath=src is a distinct resolution path. Both pytest and direct file-entrypoint assumptions need baseline evidence with the same selected interpreter.

### F3. Evaluation of the Stage 3 guard

Stage 3's proposed harness patches dotenv.load_dotenv to return False and urllib.request.urlopen to raise, before importing pytest; it disables third-party pytest-plugin autoload and restores that parent-process setting. That is useful mitigation for the **observed** collection path through access/credentials and current urllib clients. It is **not a complete sandbox**, and it was not executed or certified by any audit.

Limitations to resolve/accept explicitly:
1. Python startup, .pth files, sitecustomize/usercustomize and any earlier imports execute before the harness. A guard cannot retroactively protect them.
2. Patching dotenv.load_dotenv does not clear inherited secrets, prevent os.getenv/environment reads, patch every dotenv.main reference or prevent direct file opens/reloads. Credential tests use monkeypatch.setenv/delenv; these helpers can capture/restore an inherited original value. Use an approved clean child environment with no real provider credentials, no uncontrolled PYTHONPATH/PYTEST_ADDOPTS/PYTEST_PLUGINS and no secret-bearing configuration. Do not inspect or log existing secret values to construct it.
3. urllib.request.urlopen is one entrypoint. Saved aliases imported before patching, custom openers, direct http.client/socket/DNS, other HTTP libraries, subprocesses or native extensions can bypass it. Disabling plugin autoload does not disable all pytest built-ins, explicit plugins, startup hooks or future conftest code.
4. A mock can replace the guarded name. Current fixtures intentionally replace source-level functions with local fakes; each replacement must be known and local. A global monkeypatch is not operating-system network denial.
5. Client/test code may catch RuntimeError or broad exceptions. A forbidden request could become an ordinary failed-call record or satisfy an expected-exception test while the suite exits successfully. Maintain an independent forbidden-attempt counter and fail the validation process if any guard is reached, even when pytest passes.
6. The guard does not restrict filesystem writes, removals, temporary-directory cleanup, stdout/article content or logging. pytest/cache/bytecode/temp outputs require their own allowed paths. Hashes detect subsequent change; they do not prevent a destructive write.
7. Credentials module import is guarded; actual credential functions still run in tests with dummy fixtures. This must be a credential-free child environment, not a promise that no environment access occurs.
8. There is no proof that every installed dependency or future test is safe. Any changed fixture/import path requires a new scoped review before reusing the accepted guard.

**Recommendation (PROVISIONAL):** execute V0 in a human-approved, network-denied environment with a clean credential-free child process and filesystem protection for research data/reports, permitting only explicitly approved test/temp outputs. Independently establish those protections; this plan neither configures the host nor claims they exist. If the available environment cannot satisfy the agreed protections, stop V0 for a narrower approved plan instead of running the full suite optimistically.

### F4. Potentially unsafe or environment-sensitive fixtures

These are precise reasons for guard review, not findings that current tests perform live downloads:

| Existing file / evidence | Observed behavior and risk | Required V0 handling |
|---|---|---|
| tests/corpus/access/test_credentials.py:3, 17, 36, 55, 74, 100, 121, 138 | Imports credentials at collection; uses setenv/delenv and synthetic key values. Fixtures cannot prevent the earlier module-level dotenv load. Existing real values may be captured/restored by monkeypatch. | Suppress dotenv before import and provide a clean child environment; print no values. |
| tests/corpus/access/test_elsevier_api_client.py:1 | Imports client, transitively credentials. Current tests exercise response classification helpers, not a full live retrieval test. | Guard collection; do not infer live-client coverage from helper tests. |
| tests/corpus/access/test_url_verification.py:222, 297, 355, 398 | Replaces source urlopen with local fake responses/errors. Missing or misdirected patches could reach the client; error capture can mask guard exceptions. | Verify patch strings remain psk_tmd.corpus.access.url_verification.urlopen; count forbidden attempts independently. |
| tests/corpus/access/test_url_verification.py:478 | Builds an actual SSL context; may read local system/CA files via certifi/ssl. | Permit only the approved environment's CA resources; not a network test, and no credential permission inferred. |
| tests/corpus/access/test_openalex_runner.py:110, 217 | Patches resolve_openalex_evidence; failure-path tests intentionally catch failures. | Keep unchanged target path; no live fallback, independent attempt counter. |
| tests/corpus/discovery/test_runner.py:127–177, 210–240 | Injects local fake source_fetchers, including failure cases. Crossref/OpenAlex module tests use synthetic records/URL builders. | Preserve injection; no real default provider execution during smoke checks. |
| tests/corpus/test_pdf_text.py:65 onward; tests/corpus/test_xml_text.py:26, 103, 164, 186 | Creates synthetic local PDF/XML/text fixtures under tmp_path; native PyMuPDF code runs. | Allow dedicated temporary writes only; never substitute raw pilot articles as fixtures. |
| tests/corpus/test_storage.py:test_save_model_list and synthetic table/relationship fixtures | Creates/reads JSON under tmp_path, including nine-table synthetic pilot layouts and expected invalid records. | Do not replace tmp_path with the real pilot directory or invoke historical migration. Broad expected exceptions are not proof of safe execution. |
| tests/corpus/test_electronegativity_qc.py:253–271 | Writes synthetic reference JSON under tmp_path. | Keep reference fixtures isolated; do not overwrite data/external. |
| tests/common/test_logging_utils.py:6 | setup_logging(DEBUG) resets process root handlers; no log_file argument. | Fresh disposable test process; do not import demo_logging or attach a real persistent research log. |
| tests/common/test_config.py:8 onward | Asserts project/data/results directories exist. | These existence checks do not prove the exact checkout; F2's explicit root equality is required. |

Stage 2's “real”, “pilot” and “PubChem” named tests use embedded/synthetic data in the inspected cases. Names alone establish neither safety nor live behavior. No script is collected as a test by the current dependency ledger; that does not make blanket script-import validation safe.

Do not choose --basetemp pointing at an existing repository/data directory: pytest may clear it. An approved temporary root must be unique, checked within the intended scratch area and disposable. Do not automatically delete caches or stale fixtures after a failure.

### F5. Proposed collection / full-suite runner

The following is a **reviewable candidate**, not an approved complete security boundary. It extends the observed Stage 3 guard with dotenv.main coverage and a forbidden-attempt counter. It still needs the clean environment, startup review, network denial and filesystem protection above. No helper file is created by this report.

Use the same accepted runner for V0, targeted per-unit selections in D and post-move full checks. -B suppresses Python bytecode and disabling cacheprovider avoids repository pytest cache writes; tmp_path writes still occur. The approved process must not inherit additional pytest arguments/plugins that defeat this selection.

```powershell
$refactorTestArgs = @('--collect-only', '-q', '-p', 'no:cacheprovider')
$refactorPriorPluginSetting = $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD
try {
    $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD = '1'
    $refactorOfflineCheck = @'
import sys
import dotenv
import dotenv.main
import urllib.request

forbidden_attempts = []
suppressed_dotenv_calls = []

def suppress_dotenv(*args, **kwargs):
    suppressed_dotenv_calls.append("dotenv_load_suppressed")
    return False

def prohibit_network(*args, **kwargs):
    forbidden_attempts.append("urllib_urlopen_blocked")
    raise RuntimeError("Live network disabled for refactor validation")

dotenv.load_dotenv = suppress_dotenv
dotenv.main.load_dotenv = suppress_dotenv
urllib.request.urlopen = prohibit_network

import pytest
code = int(pytest.main(sys.argv[1:]))
print("pytest_exit=" + str(code))
print("suppressed_dotenv_calls=" + str(len(suppressed_dotenv_calls)))
print("forbidden_attempts=" + str(len(forbidden_attempts)))
raise SystemExit(97 if forbidden_attempts else code)
'@
    $refactorOfflineCheck | python -B - @refactorTestArgs
    $refactorProcessExit = $LASTEXITCODE
    Write-Output "validation_process_exit=$refactorProcessExit"
} finally {
    $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD = $refactorPriorPluginSetting
}
```

This counter covers only its hooked path; zero is **not** proof no other network route was used. External network-denial evidence and reviewed fixtures remain required. Suppressed dotenv calls are counted without paths/values; that counter is expected to reflect blocked import-time loading, not a live secret read.

Exact full-suite selection in the same runner, after approved successful collection:

```powershell
$refactorTestArgs = @('-q', '-p', 'no:cacheprovider')
```

For a D-unit targeted selection, append `'-p', 'no:cacheprovider'` to its displayed argument array and use the same runner body. Do not paste a bare python -m pytest command from an earlier audit without its guard. Run full suite once at each agreed unit acceptance boundary after targeted checks, not repeatedly without new changes/failures.

V0 must record actual case count, node IDs, warnings, skips/xfails, exceptions, stdout/stderr and both pytest/process exit codes. A missing dependency, wrong checkout, swallowed guard attempt or unexplained baseline failure stops acceptance. No scientific fixture edits, downloads or dependency changes to “make baseline green.”

### F6. Selected scientific baseline checks

Use existing tests in V0 at their **current** paths before any moves:

```powershell
$refactorTestArgs = @(
    '-q', '-p', 'no:cacheprovider',
    'tests/common/test_constants.py',
    'tests/common/test_models.py',
    'tests/common/test_identifiers.py',
    'tests/corpus/test_builders.py',
    'tests/corpus/test_storage.py',
    'tests/corpus/test_pair_extraction.py',
    'tests/corpus/test_mechanism_aggregation.py',
    'tests/corpus/test_band_material_assignment.py',
    'tests/corpus/test_band_calculation.py',
    'tests/corpus/test_band_reference.py',
    'tests/corpus/test_compound_electronegativity.py',
    'tests/corpus/test_material_band_record_builder.py',
    'tests/corpus/test_material_band_calculation.py',
    'tests/corpus/test_pair_band_alignment.py',
    'tests/corpus/access/test_oa_eligibility.py',
    'tests/corpus/access/test_combined_policy.py'
)
```

This supplements, not replaces, the full suite. After each move, translate only the test paths already moved according to C/D; remaining paths stay unchanged. Label-review tests remain in the full baseline at old paths while held; executing synthetic source tests under an approved checkpoint is not permission to move/repair/approve the review logic.

### F7. Protected pilot hashes and file-set baseline

At V0, approve filename/path/length/SHA-256 manifests for **all existing files** under:
- data/interim/corpus/discovery/pilot_v0_1/
- data/interim/corpus/access/pilot_v0_1/
- data/interim/corpus/pilot_v0_3/
- data/processed/corpus/pilot/
- data/interim/corpus/pilot_v0_1_backup/ if present
- data/external/electronegativity/
- data/raw/literature/ (including the four PDFs named in Stage 3; no contents displayed)

These are protected existing artifacts, not outputs to regenerate. Record missing roots/files explicitly; do not create them to satisfy checks. Include any additional input/output path identified in Stage 3's exact I/O ledger if its existing artifact falls outside these roots. Include the three historical reports and a durable 206-file code baseline separately. Config/guidance Git status and hashes should also be captured at the approved checkpoint.

Hashing raw PDFs reads bytes for a checksum but does not extract/display article text. This is **future permission to request**, not a checksum operation performed by this audit. Never include .env or secret files; if a secret-like file or reparse point is encountered, stop and revise the manifest scope without opening it. Resolve each target within this repository; do not traverse links into another project. Store relative paths, lengths and checksums, not article or credential contents.

Compare before/after file sets as well as byte hashes: unchanged hashes for surviving files do not detect missing or newly generated artifacts. Ignore timestamps as content proof. Protected directories should be read-only or otherwise protected during validation where feasible and approved; a checksum mismatch discovered after a write is an incident to stop on, not an automatic restore instruction.

## G. Post-move checks — PROVISIONAL, per approved unit

### G1. Static scope, syntax and import references

1. Record cwd/branch/HEAD and both staged/unstaged diffs. Human-approved git mv may stage renames in a future REFACTOR task; that is not authorized now.
2. Compare exact moved files, initializer additions and import-only consumers to C/D. No code cleanup, unrelated formatter changes, test logic edits, config edits or data writes.
3. Parse source text with ast.parse in memory for each moved and import-edited file; no import, compileall, py_compile or script execution for syntax checks.
4. For script-only units compare immediate pre/post content hashes, not original pre-Stage-2 hashes. For source units, inspect the diff and optionally compare ASTs after normalizing **only approved import module-path changes**. Never strip literals, functions, validators or embedded scientific data to obtain a false equivalence.
5. Reuse Stage 2's complete old-module search and Stage 3's old script-path search. Resolve matches individually: canonical internal caller, separately approved compatibility surface or immutable historical report. Check concatenated strings and patch targets; don't blanket-exclude docs/tests/scripts.
6. No filename collision, duplicate implementation or unintended ancestor package initializer. On Windows, compare destinations case-insensitively.
7. Existing access urlopen and OpenAlex resolver monkeypatch targets stay unchanged. Do not switch pytest import mode to mask import mismatch.

Proposed read-only Git checks after a future move:

```powershell
git diff --check
git diff --cached --check
git diff --stat
git diff --cached --stat
git diff --name-status --find-renames
git diff --cached --name-status --find-renames
git status --untracked-files=all
```

A syntax command may be generated from that unit's exact C/D allowed Python paths after approval, using pathlib.read_text(encoding='utf-8-sig') and ast.parse, as in Stage 3. Do not glob and execute arbitrary files. Every selected syntax path must exist at its expected path-at-unit. Source syntax is not runtime equivalence.

### G2. Guarded imports and test collection

After V0 controls are established, import only the approved canonical **source modules**, in a fresh guarded process, and verify:
- import origin and defining module files match the expected C/D paths within this checkout;
- unchanged common/config root equals the repository exactly;
- known public functions/classes/signatures/constants and imported aliases remain available;
- wrapper objects, if approved, are the same canonical objects; separately test agreed behavior for __module__/monkeypatch/serialization limitations;
- no eager initialization cycle, extra credential/file/network side effect or old canonical module loaded inadvertently;
- scripts are never bulk-imported.

Use the same V0 guarded collection and compare all node IDs/counts to the previous accepted checkpoint. Source/test moves may change module/node paths exactly as C maps them; script-only moves must not alter collection. Detect new duplicate-basename errors, missing parametrizations, changed skips/xfails or accidental test discovery in wrappers. Library tests alone do not prove arbitrary external import compatibility.

Run D's targeted tests and the agreed one full offline suite for the unit. Shared common/builders/storage contracts remain covered. Record real failures; do not relabel a pre-existing unknown failure as harmless. At most two autonomous fix cycles only within a subsequently approved implementation scope; scientific/architectural questions stop for human decision.

### G3. Entrypoint checks without live smoke tests

For each moved script:
- Verify exact new file path, unchanged basename, body hash (after accepted source-import updates), main guard/top-level behavior, argparse options/defaults, expected input/output strings and relative-path semantics against Stage 3.
- Verify the agreed direct-file invocation uses the same interpreter and repository-root CWD, with psk_tmd resolving to this checkout. Moving deeper changes sys.path[0]; a pytest pass is insufficient evidence of direct-file import resolution.
- Verify imported PROJECT_ROOT still comes from common/config at the same depth; keep the two root-derived historical scripts unmoved.
- Identify and update only specifically approved operational calls; retain historical report references. If old entrypoints need shims, validate the approved shim semantics separately using synthetic, blocked/isolated execution—not live data.
- Do not run --help indiscriminately: most scripts do not parse it and would execute ordinary work; even parsing can import credential loaders.
- Never import demo_logging, invoke the historical migration, run network previews, run reference fetchers or regenerate frozen JSON as a smoke check.

There is no established end-to-end script fixture harness in the audit evidence. Static comparison plus package-resolution checks provide limited entrypoint assurance, not proof of all script behavior. Human choice: accept this bound for byte-preserving relocations, or commission a separate narrowly scoped synthetic CLI-validation task with explicit files/fixtures/allowed writes before the affected move. No such new test files are included in this plan.

### G4. Data and report integrity

Compare the V0 protected manifest and file sets after syntax/import/test/entrypoint checks. Verify historical Stage 1–3 hashes exactly. Compare all unmoved and non-import-edited code files against the previous accepted manifest. Current unit's changed code must match only its allowance.

Any protected-file content/addition/deletion difference stops the unit, even if pytest passes. Do not regenerate outputs, rerun migrations or automatically copy a backup over the evidence. Preserve actual status/diffs and seek review. Distinguish approved test temp artifacts from research-data changes; never use “Git clean” alone because raw/interim paths are ignored.

### G5. Acceptance record

For each unit retain its approved allowance, pre/post HEAD/branch/status, exact moves and import edits, command/exit/output evidence, test-node comparison, hashes, compatibility decision, temporary artifacts and unresolved issues. Human and independent review accept the result before a human-managed commit or next unit. No automatic commit, push, reset or cleanup.

## H. Scientific and data safeguards — APPROVED constraints

- Preserve actual doped/substituted/defective PSK/TMD composition, material/pair identities, sample/series conditions and provenance. Parent-formula metadata never replaces actual material identity; no representative-sample shortcut.
- Detailed MechanismLabel and ML ChargeTransferClass remain distinct. ML classes remain exactly mediated_recombination, type_i, type_ii, type_iii, pn, schottky; unresolved stays None. No automatic detailed-label/ML mapping or inferred mechanism from formula.
- Preserve contradictory claims, assessment/evidence links, IDs/prefixes/width, JSON fields/enums/nulls/defaults/order where meaningful and schema validation. A structural move does not resolve the existing builders mechanism_claims[0] provenance concern.
- Keep pair_label_review source, its generic/pilot tests and the script ON HOLD. Do not repair its has_disagreement=False acceptance behavior, remove the local shadowed helper, reconcile fixed notes, or infer historical scientific approval. If behavior must change, approve a separate task and rebaseline before moving.
- Preserve CBM/VBM formula constants and role/sign/reference assumptions, including separate existing 4.5 and 4.44 conventions; do not “harmonize” them. Preserve compound electronegativity stoichiometric calculation, missing-element failures, claim-context gating, pattern order, numeric cleanup and rounding.
- Preserve paper/pair/sample/material-band links and explicit role_assignment_basis. Shared storage's nine historical tables do not validate every newer pair/band schema; do not expand that registry during this refactor.
- MP and CMR remain separate and attributable; literature electronic processing is not authorization to start/merge material mapping. Keep common, discovery, access, acquisition, materials and ml boundaries.
- Freeze discovery/access/pilot outputs and article/reference inputs. No rerunning the frozen discovery pipeline or label/band builders for convenience.
- OA-first acquisition stays permission-aware. CURRENT_STATE's ACC-000021 arXiv and ACC-000024 Springer Nature automated candidates are historical decisions, not current download approval. Elsevier ACC-000003 remains restricted after recorded 403s. No HTTP bypass, new live calls or refreshed license conclusions.
- Existing .gitignore covers raw/interim data, .env patterns, environments, caches and *.log; data/processed and data/external are not blanket-ignored. Ignored does not mean disposable or safe to modify.
- Human researcher owns science, policy, execution approvals and commits. Independent scientific review sets/reviews acceptance criteria. Codex cannot approve its own scientific conclusions.

## I. Interruption recovery and human-managed Git checkpoints

### I1. Proposed checkpoint/branch — PROVISIONAL, not created

After accepting V0 and this plan, the researcher should create a durable clean Git checkpoint recording the reviewed baseline and historical reports, then a dedicated refactor branch (suggested name: `codex/refactor-organization`, subject to human choice). No staging, commit, branch change or push is performed by this audit. Confirm the current one-ahead commit and untracked reports intentionally; do not assume they can be discarded.

Do not use a Git commit as the only backup for ignored pilot/raw artifacts. Preserve the approved manifests and any human-managed backup separately. Do not silently install from requirements' different editable commit to establish the branch.

Prefer one accepted logical unit per human-managed checkpoint/commit. Later unit authorization must identify the then-current branch/HEAD; this report's main/HEAD is the original audit anchor, not a mandate to reset future work to it.

### I2. Per-unit interruption protocol

Before an approved unit starts, save in the separately authorized validation journal:
- unit ID and approval reference; accepted baseline HEAD/branch and protected/report hashes;
- exact C/D file allowance, current paths, compatibility choice and initializer content decision;
- list of intended commands and progress states (not started / running / completed / failed), actual exit codes and artifact paths.

On a usage limit/interruption:
1. Stop launching new commands/units. If a process is still running, record its identity and state; do not assume it finished, rerun it or terminate destructively without reviewing its scope.
2. Preserve partial edits, staged state, stdout/stderr, forbidden-attempt records and hashes. No automatic rollback, git reset, clean, stash, commit, deletion or branch change.
3. Mark the unit INCOMPLETE, naming exactly which moves/import updates/additions finished, which commands ran and which checks remain. Record the last observed full Git status; never substitute planned commands for executed outputs.
4. Do not begin the next unit or release U4/S6 implicitly.

Resume only after re-verifying cwd/branch/HEAD/full status against that journal, comparing partial files to the exact allowance and checking protected artifacts. An already moved file is not permission to execute the move again; inspect both old/new paths and staged/unstaged diffs. If both implementations exist or neither exists, stop to understand the state before changing it. Re-run only failed/incomplete/invalidated checks after determining the previous process has ended; do not blindly restart the full pipeline or rerun data writers.

If the saved checkpoint/approval/hashes are unavailable or unexpected modifications occurred, stop for review rather than infer a clean baseline. Human-managed rollback/revert is a separate explicit action, never a default automated recovery.

For this planning task, only this designated report can hold an INCOMPLETE handoff. No new journal or validation files are authorized now.

## J. Decisions requiring human approval

### J1. Current decision register

| Choice | Status | Decision needed |
|---|---|---|
| Stage 4 consolidation report only | APPROVED | This report may be created; no other edit. |
| Preserve boundaries, scientific/data contracts and historical reports | APPROVED constraints | Remain binding through all units. |
| Any file move, test execution, initializer, wrapper/shim or branch/commit action | NOT APPROVED | New specific task/approval required. |
| Four source/test groups and six script groups; exact C map | PROVISIONAL | Approve/revise architecture and 101 conditional moves, eight initializers and 105 retained paths. |
| D coordinated order | PROVISIONAL | Approve one unit at a time after accepted V0; no bulk execution. |
| Source compatibility, including extraction exports | PROVISIONAL | Choose deliberate break vs explicitly bounded forwarding, symbol sets and tests. |
| Script old-path compatibility | PROVISIONAL | Identify real external callers; choose path update vs separately approved shims. |
| U4 source/tests and S6 script label review | ON HOLD | Independent review of current authority/disagreement/shadowing; no behavioral repair during move. |
| V0 interpreter, guard, clean process/network/file protection and artifact locations | PROVISIONAL | Approve an executable offline checkpoint before starting any move. |
| Script-level test coverage gap | PROVISIONAL | Accept static/byte-equivalence assurance or approve a separate synthetic CLI-validation task. |
| Human-managed checkpoint/refactor branch | PROVISIONAL | Choose branch/checkpoint and preserve ignored-data manifests; no automatic Git action. |
| README/dependency corrections | Separate future decision | Do not bundle with moves or edit now. |

### J2. Documentation/dependency discrepancies kept separate

README still says Phase 0 and Gold Dataset terminology, whereas guidance describes a later corpus/access pilot. This is a documentation maintenance issue, not a reason to change scientific phase in a refactor.

Guidance names Python 3.10.11; pyproject declares >=3.10 and pytest pythonpath=src. requirements.txt pins dependencies including dotenv/certifi but uses an editable VCS commit different from current HEAD. Different does not establish ancestry or prove the installed package is wrong. The installed environment and direct script resolution remain V0 facts to measure. Dependency/packaging updates require a separate reviewed unit and fresh baseline, not an incidental fix during relocation.

Stage 1's tree-rendering issue is already explained by Stage 2; exact saved paths govern. Preserve the historical report instead of rewriting it. Stage 3's generic urllib guard and library-test coverage limits are tightened here as proposed validation acceptance requirements, not retroactive claims that tests already passed.

### J3. Highest-risk approvals

Before U2, approve module-to-package compatibility, explicit initializer policy and test collection expectations. Before U4/S6, resolve the hold explicitly. Before any script relocation, settle old-file entrypoints and root/CWD assumptions. Before any runtime validation, accept the guard's limitations and required environment protections. Before any data-affecting/live operation, obtain a separate task-specific permission; none is part of this migration plan.

### J4. Completion and actual task result

All sections A–J are complete. Coverage: 206/206 existing Python files mapped, 101 conditional moves, 105 retained paths, eight provisional initializer additions. Seventeen coordinated units: fifteen non-held proposals (97 moves) and two ON HOLD (four moves). No inventories/dependency audits were regenerated as replacement reports. No moves approved or performed; no validation baseline executed.

Only `docs/codex/refactor_audit/04_migration_plan.md` is created by this task. Stages 1–3 are historical and protected. No source/test/script/config/data/credential edit, project-script/test execution, network/download/API action, branch change, staging, commit, push, reset or deletion was performed. Stop for human review.

Final static verification after report creation:

```text
source_files_verified=79
test_files_verified=77
script_files_verified=50
source_test_script_sha256_mismatches=0
prior_report_sha256_mismatches=0
unexpected_inventory_paths=0
coordinated_map_rows=206
unique_current_paths=206
unique_case_insensitive_destinations_including_initializers=214
```

Final branch is `main`; HEAD remains `9f2544bdeea65eb1907b227adf7eca12e53fe5f9`. Both tracked/staged name-status diffs returned no output (exit 0). Exact final `git status --untracked-files=all` (exit 0):

```text
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	docs/codex/refactor_audit/01_repository_baseline.md
	docs/codex/refactor_audit/02_source_test_dependencies.md
	docs/codex/refactor_audit/03_script_dependencies.md
	docs/codex/refactor_audit/04_migration_plan.md

nothing added to commit but untracked files present (use "git add" to track)
```



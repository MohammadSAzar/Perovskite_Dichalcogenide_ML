# Source and test dependency audit — Stage 2 of 4

Date: 2026-09-24. Repository: D:/PhD/Implement/psk-tmd-ml.

## Status, authorization and scope

Planning only. The sole authorized new file is this report. No refactoring, test execution, project-script execution, Python interpreter invocation, installation, network access, download, staging or commit occurred. Shell commands performed static reads, filename/import searches, metadata extraction and source/test hashing. No .env contents, credential values, article bodies, data files or unrelated repositories were inspected. Script inspection was restricted to import references and path assumptions relevant to source moves; script organization remains Stage 3.

Guidance read: AGENTS.md; docs/codex/PROJECT_CONTEXT.md; SCIENTIFIC_RULES.md; CURRENT_STATE.md; WORKFLOW_PROTOCOL.md; REFACTORING_RULES.md; and docs/codex/refactor_audit/01_repository_baseline.md. Relevant configuration: pyproject.toml, requirements.txt, .gitignore, .gitattributes; README reference search and the Stage 1 README finding. The explicit report-write permission overrides only the general AUDIT no-write rule. The separate approval requirement for actual moves remains.

Verified working directory: D:/PhD/Implement/psk-tmd-ml.
Branch: main. HEAD: 9f2544bdeea65eb1907b227adf7eca12e53fe5f9.

Initial exact `git status --short --branch --untracked-files=all` (exit 0):

```text
## main...origin/main [ahead 1]
?? docs/codex/refactor_audit/01_repository_baseline.md
```

No fetch: ahead status refers to the local origin/main reference.

## Inventory and method

Current source/test inventories match Stage 1 exactly: 79 source Python files and 77 test Python files; zero added, missing or renamed paths. Counts include eight source initializers and three test initializers. The 74 other test files are not a count of collected tests. All 156 files were scanned for imports, top-level declarations, path/serialization/network/patch indicators; critical bodies were inspected for responsibility and scientific/side-effect risks. This is a static dependency audit, not line-by-line scientific verification or proof that tests pass.

All 50 scripts were searched for import references to determine affected callers. Sixteen directly import proposed-to-move modules; their exact statements appear in the ledger. No script moves are proposed. Imports in unaffected scripts were used only to resolve reference scope.

Searches included absolute/from imports (including multiline lists and aliases), relative/wildcard imports, importlib/__import__/runpy, exec/eval, sys.path/sys.modules, monkeypatch/mock strings, __all__, __file__, Path/CWD, I/O and serialization. The import ledger records source location and normalized whitespace, not executed imports. A first combined metadata response exceeded the output limit and could not be parsed; it was discarded and re-read in separate complete source/test batches. No output from that failed parsing attempt is treated as evidence.

The resolved static project-import graph contains no detected cycle or missing target among inspected source modules. This does not rule out external callers or runtime behavior. There are no matching relative imports, wildcard imports, importlib/__import__ calls, runpy, exec/eval loading, or sys.path/sys.modules mutation in the searched Python files. Tests contain no direct imports of tests or scripts. All existing __init__.py files are empty: there are currently no package-level exports to preserve beyond importability.

## Recommended placement and counts

Conditional proposal: move 26 existing source modules and 28 existing test files; retain 53 source and 49 test paths. No module is split. Four new source package initializers and four new test package initializers would be necessary for the proposed explicit packages. Those eight files do not exist now and are not counted as moves. Optional legacy compatibility modules are a separate decision below.

- corpus/documents/: document text representations, local PDF/XML readers and section assignment. Four modules; three existing test files, because document-model checks currently live in test_pdf_text.py.
- corpus/extraction/: passage selection, context, mechanism/pair extraction and mechanism postprocessing/consistency diagnostics. Six modules and six tests. Existing extraction.py becomes extraction/mechanism.py.
- corpus/labels/: sample-to-pair aggregation and reviewed pair-label operations. Two modules and three tests. Moving pair_label_review.py is gated on review of its scientific-policy concerns; its generic/pilot mixture remains intact.
- corpus/electronic/: literature-derived band evidence and electronic-property calculations/references. Fourteen modules and sixteen tests. This is not MP/CMR mapping or authorization to advance the project phase.
- Keep corpus/builders.py: it bridges pair extraction, mechanism extraction and aggregation into shared records. Forcing it into labels would hide its pair/evidence construction responsibilities.
- Keep corpus/storage.py: generic JSON storage and the historical pilot table registry form a shared corpus service. Moving it into documents would confuse article text with structured experimental tables.
- Keep common/, materials/, ml/, discovery/, access/, acquisition/ and all their current files. No schema split, API-policy rewrite or package-boundary change.

All groupings are proposals, requiring explicit approval. Scientific behavior, scores, regexes, formulas, validators, data paths, IDs, review decisions and saved pilot files must remain unchanged during a structural unit.

## Ambiguous responsibilities: retain whole modules

1. builders.py builds PairRecord, MechanismAssessment/Evidence and PairMechanismLabel. It stays flat, with import updates only when dependencies move.
2. storage.py combines general model-list I/O with nine historical pilot table names and foreign-key checks. Keep it whole and flat; do not expand the schema as part of reorganization.
3. extraction.py includes candidate schemas, mechanism recognition, characterization-role classification, scoring and evidence promotion. Move the complete module to extraction/mechanism.py only after the package-name collision is approved; do not split algorithms.
4. mechanism_postprocess.py bridges document context and consistency diagnostics. Put it with extraction, not curated labels: it returns extraction/consistency results and does not relabel claims.
5. consistency.py reasons about carrier-pathway language, but is a diagnostic dependency of extraction postprocessing. Place it with extraction to avoid creating a misleading dependency on curated label decisions.
6. pair_label_review.py combines generic review functions with four hard-coded pilot IDs/notes. Move whole only if approved. Do not generalize or re-approve the pilot decisions.
7. band_structured_extraction.py combines number cleanup, subject/formula assignment, context/reference inference, ordered pattern families and deduplication. Keep it intact under electronic; changing the order changes output selection.
8. material_band_record_builder.py combines scientific conflict resolution and record/provenance construction; place with electronic, preserving rules and schemas.
9. electronegativity.py combines payload parsing, derived values and explicit primary/fallback reference selection. Keep whole; its fallback is elemental-reference behavior, not permission to merge MP/CMR data.

## Dependency architecture and ordering constraints

Observed principal source relationships (A -> B means A imports B):

- PDF/XML readers and sections -> document containers -> Pydantic.
- context -> document + sections; passages -> document + sections.
- mechanism extraction and pair extraction -> passages.
- mechanism_postprocess -> extraction + context + document + sections + consistency.
- builders -> extraction + pair_extraction + mechanism_aggregation + common models/constants.
- band_claims -> band_candidates + band_claim_context.
- band_material_assignment -> band_claims + common PairRecord.
- band_structured_extraction -> band_candidates + band_claim_context + band_material_assignment.
- material_band_record_builder -> band_candidates + band_structured_extraction + common models.
- material_band_calculation -> band_calculation + compound_electronegativity.
- electronegativity_qc -> electronegativity; electronic records ultimately use common.
- access/builders -> discovery selection/candidate contracts; retain this established boundary.
- common does not import corpus; models/constants/IDs remain shared.

No source imports a test or a script. Existing discovery/access/acquisition do not require relocation to create these four groups. Empty package initializers should remain free of broad eager imports. The extraction compatibility initializer is the one intentional exception; it must only forward the old extraction module's approved interface, never import builders, labels or postprocessing.

## Public imports and compatibility decisions

Every moved source module changes a directly usable import path, even if no formal public API is declared. The source map and import ledger enumerate consumers and exact imported symbols; constants used by tests/scripts are part of that compatibility surface too.

The name extraction is already a module. Do not leave extraction.py beside extraction/__init__.py and rely on import resolution. In one atomic approved unit, relocate the implementation to extraction/mechanism.py, create the package, and update every internal caller to the new canonical module path. If backward compatibility is required, extraction/__init__.py can explicitly re-export the old classes, functions and used constants from mechanism.py. This preserves common old from-imports but changes the module's package identity and __file__.

For the other 25 moved modules, possible legacy wrappers remain at each old path and explicitly import the original objects from the new canonical module. Do not copy class definitions or use wildcard exports. The map's old path plus new path gives the exact wrapper location/target. These 25 wrappers are OPTIONAL proposed additions after relocation, not files approved by this audit and not part of the minimal proposed tree.

Limitations requiring review:

- Re-exported classes retain object identity if imported from one canonical definition, but their __module__ usually changes. Pickle/joblib usage was not found in the scoped code; unknown external artifacts/notebooks may still depend on it.
- A wrapper does not forward assignment or monkeypatching of its module globals into the defining module's globals. None of the currently observed patch targets belongs to a proposed move, but external users are unknown.
- There is no existing __all__; decide whether accidental imported names must be preserved. At minimum preserve all observed imported names plus locally defined public classes/functions/constants. Do not silently claim the import ledger proves all external use.
- Eager re-exports can introduce cycles and heavier imports. Do not re-export the entire corpus from corpus/__init__.py or electronic/documents/labels/__init__.py.
- Recommendation: retain bounded explicit compatibility for known interfaces unless the researcher approves a deliberate import break. Wrapper scope, lifecycle and any additional compatibility tests must be approved before a move. No wrapper deletion deadline is assumed.

## Patching, dynamic lookup and pytest collection

Two distinct dotted monkeypatch targets exist:

- tests/corpus/access/test_url_verification.py:222, 297, 355, 398 concatenate literals to target psk_tmd.corpus.access.url_verification.urlopen.
- tests/corpus/access/test_openalex_runner.py:110, 217 concatenate literals to target psk_tmd.corpus.access.openalex_runner.resolve_openalex_evidence.

Both defining modules stay in place; both targets must stay unchanged. Searching only complete dotted strings would miss these concatenated literals. test_credentials uses environment setenv/delenv, not a relocated module patch. No unittest.mock patch/decorator strings were found. getattr in storage.py reads model ID fields; getattr in URL verification reads response status; affected-script getattr uses record/enum values, not dynamic module loading.

Pytest declares testpaths=["tests"], pythonpath=["src"], and no import-mode override. No conftest.py, pytest_plugins registration or local pytest configuration was found in source/tests. Existing access/discovery/acquisition test initializers make those directories packages; tests/ and tests/corpus/ have no initializer. Duplicate basenames already exist (including test_models.py, test_builders.py and test_openalex.py) across current packages.

Proposed tests/documents, extraction, labels and electronic are actually tests/corpus/<group>/ and should each receive an empty __init__.py. Do not add tests/__init__.py or tests/corpus/__init__.py incidentally; that would change names for unmoved tests. Do not switch to --import-mode=importlib as cleanup. Collect before/after with the same interpreter, config and guard, comparing expected node-ID changes from the mapping, parametrized cases and total counts. There is no executed collection baseline yet. Parameterized tests mean counting def test_ names is not a collected-case count.

The extraction test is renamed from test_extraction.py to extraction/test_mechanism.py alongside the implementation name. No test logic is proposed to change. test_pdf_text.py keeps document-container checks; test_compound_electronegativity_real.py uses in-code Cardenas values; test_pilot_pair_label_review.py constructs labels in memory; test_pubchem_reference_build.py builds synthetic payloads. Their names do not imply a live request or frozen-data read.

## Paths, side effects and execution assumptions

common/config.py:4 sets PROJECT_ROOT = Path(__file__).resolve().parents[3]. Keep common/config.py at exactly its current depth. Moving only corpus modules leaves that calculation unchanged. It assumes the current source checkout layout; installation in an unrelated wheel/site-packages location is not proved equivalent. test_config checks that root/data/results exist; it does not assert an exact root identity or protect the depth calculation on its own.

PDF/XML readers, storage, electronegativity_qc and optional logging paths are caller-supplied; relative arguments resolve against the process CWD. Do not change them to package-relative paths as part of a move. Storage creates parent directories and writes JSON only when called; local extraction reads user-supplied paths. No package-resource loading or other source __file__/parents calculation was found.

Critical collection side effect: access/credentials.py:31 calls load_dotenv(PROJECT_ROOT / ".env", override=False) at import. test_credentials imports it directly; test_elsevier_api_client imports the client, which imports credentials. Running ordinary pytest collection would therefore read .env even without calling credential functions. No such import was executed during this audit. Future full-suite commands below explicitly neutralize dotenv loading and urllib network access before pytest imports project modules.

Relevant affected-script path categories:

- PROJECT_ROOT anchored: build_pilot_material_band_records, build_pilot_pair_band_alignments, inspect_pilot_band_text, preview_pilot_band_extraction, standardize_pilot_material_band_records. The band-building scripts use existing raw article/pilot paths and pilot_v0_3 outputs; preserve their literals and launch behavior.
- CWD-relative external reference paths: build_cardenas_electronegativity_reference.py:75, compare_electronegativity_references.py:13/20, fetch_pubchem_electronegativity_reference.py:119 use data/external/electronegativity reference JSON names.
- CWD-relative pilot paths: preview_pair_mechanism_aggregation.py:193 and inspect_pilot_passages.py:481 use data/processed/corpus/pilot; review_pilot_pair_mechanism_labels.py:181/187 uses data/interim/corpus/pilot_v0_3 input/reviewed output.
- argparse/Path-based caller inputs in build_pair_mechanism_labels, inspect_mechanism_extraction, inspect_pilot_passages, preview_mechanism_records and preview_pair_candidates must retain exact arguments/defaults. Source movement alone does not require changing those paths.
- fetch_pubchem_electronegativity_reference is a live retrieval entrypoint despite its ordinary import changes. Updating an import does not authorize running it. Similarly, do not regenerate pilot labels/bands as a smoke test.

No source filesystem-location literals pointing at a moved .py file were found in the scoped searches; imports are the observed location coupling. Script paths themselves stay fixed. The ignore rules continue to cover data/raw/, data/interim/, environments, caches, egg-info, .env patterns and logs; data/external/ and data/processed/ are not blanket-ignored by the root rules. No generated outputs are authorized here.

## Scientific and serialization invariants

- Preserve complete reported/doped/substituted/defective compositions. PSKDescription/TMDDescription contain reported/normalized/parent formula, site/dopant/defect fields; parent_formula is metadata, not a replacement identity. PairRecord carries reported/normalized formulas. Pair extraction and band assignment tests explicitly retain doped/mixed compositions. A ranked primary PAIR candidate is not a representative SAMPLE; do not reinterpret it as one.
- MechanismLabel and ChargeTransferClass remain distinct enums in common/constants.py. ML unresolved is None; no ML unknown. extraction.py:1057 and builders.py:156/176 explicitly leave ML class None. Consistency diagnostics are not a label translator.
- mechanism_aggregation keeps assessment IDs, unresolved sample/pair linkage and distinct disagreement flags. Preserve sort/order, ignoring UNKNOWN/None behavior and grouping by sample.pair_id; do not silently filter or reinterpret review states.
- Pair/band provenance: preserve paper_id, pair_id, sample/series linkage, band/evidence/assessment IDs, source texts/locations, manual-review status and role_assignment_basis. Pair band alignment validates equal pair IDs and distinct band-record IDs and requires an explicit role basis; it does not infer roles or mechanism from formula.
- Band formula: CBM = chi - 4.5 - Eg/2, VBM = chi - 4.5 + Eg/2. band_reference separately uses vacuum level 4.44, Ag/AgCl offsets, SCE 0.244 and RHE slope 0.0591 with pH required. These are distinct existing conventions, not constants to harmonize during refactoring.
- Compound electronegativity uses exp(sum(stoichiometry * log(chi))/sum(stoichiometry)); retain fractional coefficients, positive-value checks and missing-element failures. Material standardization only populates current-work claims; prior/ambiguous claims are cleared as implemented.
- Structured-band extraction retains pattern order, numeric cleaning, context inference, source text and extraction_basis. Deduplication keys/rounding (six decimals there; eight decimals in unique-property resolution) must not change. Conflicting numeric claims raise; context/reference uncertainty stays explicit.
- Shared common models, enum values/defaults/validators, JSON keys, filenames, ID prefixes/width and schema meaning do not move or change. storage uses model_dump(mode="json") and model_validate; there is no observed pickle/joblib serialization in this scope. Moving candidate/document class modules can still affect Python introspection/external serialization.
- PILOT_TABLE_MODELS lists nine older experimental tables. Preserve this frozen contract rather than adding pair/band tables merely because newer models exist.
- DataSource keeps MP and CMR distinct; their acquisition/mapping pipeline is not implemented in the empty materials/ml initializers. Electronic literature processing is not evidence that MP/CMR mapping is ready. No loading-fraction features or representative-sample shortcut is introduced.
- Frozen pilot compatibility requires preservation of outputs, conditions, provenance, contradictions and access-policy decisions. Passing tests cannot substitute for human approval of scientific changes.

## Code/guidance discrepancies and unresolved scientific questions

1. **Disagreement visibility:** pair_label_review.py:60 sets has_disagreement=False whenever a label is accepted. Source assessment IDs are retained, but the accepted label no longer signals prior disagreement, and reviewer_notes is optional. This is a concrete tension with guidance to preserve contradictory evidence visibly. Do not fix it within a structural move; ask how acceptance vs historical disagreement should be represented.
2. **Selection vs preservation:** builders.build_mechanism_assessment selects mechanism_claims[0]. Extraction returns multiple distinct labels, but this builder creates one assessment and does not itself serialize every conflicting claim. Whether other callers persist the full candidate set is not established by this audit. Hold this as a provenance question, not proof that all current data lost contradictions.
3. **Pilot review authority:** review_pilot_labels keys fixed notes by PAIR-0001 through PAIR-0004, accepts existing non-null labels and verifies ID coverage. It does not verify input mechanism/ML class against the text of those notes. Tests expect values preserved, not a new automatic mapping. Historical human approval is not established by code; retain decisions and request independent review before generalization.
4. **Coverage of relationship validation:** storage's nine-table registry has no pairs, pair-mechanism-label or material-band tables, and it does not validate the newer pair/band relationships. This is a limitation of that named pilot validator, not permission to broaden it during refactoring.
5. **Environment side effect:** import-time dotenv loading conflicts with treating unguarded pytest collection as a secret-free read-only operation. The audit did not execute it. Full validation must use an agreed guard.
6. **Documentation/environment:** Stage 1 README Phase 0/Gold terminology differs from current guidance. Guidance names Python 3.10.11; pyproject allows >=3.10. requirements pins certifi/python-dotenv and an editable VCS commit different from HEAD. Installed versions and ancestry of that commit were not checked; Stage 1's word "older" was not an ancestry proof.
7. **Stage 1 tree rendering:** its src tree sorted full paths such that psk_tmd_ml.egg-info appeared before descendants of psk_tmd, visually attaching those descendants to the wrong sibling. Its exact path inventory is correct. The trees here are built by recursive parent-child hierarchy and correct that presentation without editing Stage 1.
8. Generic formula matching supports tested compositions but is not proof of exhaustive scientific inclusion coverage. Do not broaden regexes or silently collapse identities to ideal parents in this structural task.

No scientific/policy discrepancy is resolved by this report. The relevant move unit must wait for review if preserving current behavior versus the desired invariant is not agreed.

## Current source/test trees

Every current Python file is shown. Existing cache directories are shown by name only; their generated non-Python contents are outside the code map. Empty tests/materials and tests/ml are retained.

```text
src/psk_tmd/
├── __init__.py
├── __pycache__/
├── common/
│   ├── __init__.py
│   ├── __pycache__/
│   ├── config.py
│   ├── constants.py
│   ├── exceptions.py
│   ├── identifiers.py
│   ├── logging_utils.py
│   ├── models.py
│   └── text_utils.py
├── corpus/
│   ├── __init__.py
│   ├── __pycache__/
│   ├── access/
│   │   ├── __init__.py
│   │   ├── __pycache__/
│   │   ├── acquisition_blockers.py
│   │   ├── acquisition_decision.py
│   │   ├── builders.py
│   │   ├── combined_policy.py
│   │   ├── credentials.py
│   │   ├── elsevier_api_client.py
│   │   ├── elsevier_api.py
│   │   ├── evidence.py
│   │   ├── license_policy.py
│   │   ├── license.py
│   │   ├── location.py
│   │   ├── models.py
│   │   ├── oa_eligibility.py
│   │   ├── openalex_resolution.py
│   │   ├── openalex_runner.py
│   │   ├── openalex.py
│   │   ├── policy_evidence.py
│   │   ├── policy.py
│   │   ├── provider.py
│   │   ├── resolution.py
│   │   ├── route_proposal.py
│   │   ├── route_refinement.py
│   │   ├── url_verification.py
│   │   └── verified_resolution.py
│   ├── acquisition/
│   │   └── __init__.py
│   ├── band_calculation.py
│   ├── band_candidates.py
│   ├── band_claim_context.py
│   ├── band_claims.py
│   ├── band_material_assignment.py
│   ├── band_reference.py
│   ├── band_structured_extraction.py
│   ├── builders.py
│   ├── cardenas_reference.py
│   ├── compound_electronegativity.py
│   ├── consistency.py
│   ├── context.py
│   ├── discovery/
│   │   ├── __init__.py
│   │   ├── __pycache__/
│   │   ├── association.py
│   │   ├── candidates.py
│   │   ├── crossref.py
│   │   ├── deduplication.py
│   │   ├── execution_plan.py
│   │   ├── material_signals.py
│   │   ├── models.py
│   │   ├── openalex.py
│   │   ├── query_strategy.py
│   │   ├── runner.py
│   │   ├── screening.py
│   │   └── selection.py
│   ├── document.py
│   ├── electronegativity_qc.py
│   ├── electronegativity.py
│   ├── extraction.py
│   ├── material_band_calculation.py
│   ├── material_band_record_builder.py
│   ├── mechanism_aggregation.py
│   ├── mechanism_postprocess.py
│   ├── pair_band_alignment.py
│   ├── pair_extraction.py
│   ├── pair_label_review.py
│   ├── passages.py
│   ├── pdf_text.py
│   ├── sections.py
│   ├── storage.py
│   └── xml_text.py
├── materials/
│   └── __init__.py
└── ml/
    └── __init__.py
```

```text
tests/
├── common/
│   ├── __pycache__/
│   ├── test_config.py
│   ├── test_constants.py
│   ├── test_exceptions.py
│   ├── test_identifiers.py
│   ├── test_logging_utils.py
│   ├── test_models.py
│   ├── test_project.py
│   └── test_text_utils.py
├── corpus/
│   ├── __pycache__/
│   ├── access/
│   │   ├── __init__.py
│   │   ├── __pycache__/
│   │   ├── test_acquisition_blockers.py
│   │   ├── test_acquisition_decision.py
│   │   ├── test_builders.py
│   │   ├── test_combined_policy.py
│   │   ├── test_credentials.py
│   │   ├── test_elsevier_api_client.py
│   │   ├── test_elsevier_api.py
│   │   ├── test_evidence.py
│   │   ├── test_license_policy.py
│   │   ├── test_license.py
│   │   ├── test_location.py
│   │   ├── test_models.py
│   │   ├── test_oa_eligibility.py
│   │   ├── test_openalex_resolution.py
│   │   ├── test_openalex_runner.py
│   │   ├── test_openalex.py
│   │   ├── test_policy_evidence.py
│   │   ├── test_policy.py
│   │   ├── test_provider.py
│   │   ├── test_resolution.py
│   │   ├── test_route_proposal.py
│   │   ├── test_route_refinement.py
│   │   ├── test_url_verification.py
│   │   └── test_verified_resolution.py
│   ├── acquisition/
│   │   └── __init__.py
│   ├── discovery/
│   │   ├── __init__.py
│   │   ├── __pycache__/
│   │   ├── test_association.py
│   │   ├── test_candidates.py
│   │   ├── test_crossref.py
│   │   ├── test_deduplication.py
│   │   ├── test_execution_plan.py
│   │   ├── test_material_signals.py
│   │   ├── test_models.py
│   │   ├── test_openalex.py
│   │   ├── test_query_strategy.py
│   │   ├── test_runner.py
│   │   ├── test_screening.py
│   │   └── test_selection.py
│   ├── test_band_calculation.py
│   ├── test_band_candidates.py
│   ├── test_band_claim_context.py
│   ├── test_band_claims.py
│   ├── test_band_material_assignment.py
│   ├── test_band_reference.py
│   ├── test_band_structured_extraction.py
│   ├── test_builders.py
│   ├── test_cardenas_reference.py
│   ├── test_compound_electronegativity_real.py
│   ├── test_compound_electronegativity.py
│   ├── test_consistency.py
│   ├── test_context.py
│   ├── test_electronegativity_qc.py
│   ├── test_electronegativity.py
│   ├── test_extraction.py
│   ├── test_material_band_calculation.py
│   ├── test_material_band_record_builder.py
│   ├── test_mechanism_aggregation.py
│   ├── test_mechanism_postprocess.py
│   ├── test_pair_band_alignment.py
│   ├── test_pair_extraction.py
│   ├── test_pair_label_review.py
│   ├── test_passages.py
│   ├── test_pdf_text.py
│   ├── test_pilot_pair_label_review.py
│   ├── test_pubchem_reference_build.py
│   ├── test_sections.py
│   ├── test_storage.py
│   └── test_xml_text.py
├── materials/
└── ml/
```

## Proposed canonical source/test trees

These trees show the minimal canonical layout after all approved units: 83 source files (79 existing + 4 initializers) and 81 test files (77 existing + 4 initializers). Generated cache directories are not proposed destinations. Optional compatibility wrappers are listed separately; old extraction.py is never retained beside the new package. No directories/files shown here have been created.

```text
src/psk_tmd/
├── __init__.py
├── common/
│   ├── __init__.py
│   ├── config.py
│   ├── constants.py
│   ├── exceptions.py
│   ├── identifiers.py
│   ├── logging_utils.py
│   ├── models.py
│   └── text_utils.py
├── corpus/
│   ├── __init__.py
│   ├── access/
│   │   ├── __init__.py
│   │   ├── acquisition_blockers.py
│   │   ├── acquisition_decision.py
│   │   ├── builders.py
│   │   ├── combined_policy.py
│   │   ├── credentials.py
│   │   ├── elsevier_api_client.py
│   │   ├── elsevier_api.py
│   │   ├── evidence.py
│   │   ├── license_policy.py
│   │   ├── license.py
│   │   ├── location.py
│   │   ├── models.py
│   │   ├── oa_eligibility.py
│   │   ├── openalex_resolution.py
│   │   ├── openalex_runner.py
│   │   ├── openalex.py
│   │   ├── policy_evidence.py
│   │   ├── policy.py
│   │   ├── provider.py
│   │   ├── resolution.py
│   │   ├── route_proposal.py
│   │   ├── route_refinement.py
│   │   ├── url_verification.py
│   │   └── verified_resolution.py
│   ├── acquisition/
│   │   └── __init__.py
│   ├── builders.py
│   ├── discovery/
│   │   ├── __init__.py
│   │   ├── association.py
│   │   ├── candidates.py
│   │   ├── crossref.py
│   │   ├── deduplication.py
│   │   ├── execution_plan.py
│   │   ├── material_signals.py
│   │   ├── models.py
│   │   ├── openalex.py
│   │   ├── query_strategy.py
│   │   ├── runner.py
│   │   ├── screening.py
│   │   └── selection.py
│   ├── documents/
│   │   ├── __init__.py
│   │   ├── document.py
│   │   ├── pdf_text.py
│   │   ├── sections.py
│   │   └── xml_text.py
│   ├── electronic/
│   │   ├── __init__.py
│   │   ├── band_calculation.py
│   │   ├── band_candidates.py
│   │   ├── band_claim_context.py
│   │   ├── band_claims.py
│   │   ├── band_material_assignment.py
│   │   ├── band_reference.py
│   │   ├── band_structured_extraction.py
│   │   ├── cardenas_reference.py
│   │   ├── compound_electronegativity.py
│   │   ├── electronegativity_qc.py
│   │   ├── electronegativity.py
│   │   ├── material_band_calculation.py
│   │   ├── material_band_record_builder.py
│   │   └── pair_band_alignment.py
│   ├── extraction/
│   │   ├── __init__.py
│   │   ├── consistency.py
│   │   ├── context.py
│   │   ├── mechanism_postprocess.py
│   │   ├── mechanism.py
│   │   ├── pair_extraction.py
│   │   └── passages.py
│   ├── labels/
│   │   ├── __init__.py
│   │   ├── mechanism_aggregation.py
│   │   └── pair_label_review.py
│   └── storage.py
├── materials/
│   └── __init__.py
└── ml/
    └── __init__.py
```

```text
tests/
├── common/
│   ├── test_config.py
│   ├── test_constants.py
│   ├── test_exceptions.py
│   ├── test_identifiers.py
│   ├── test_logging_utils.py
│   ├── test_models.py
│   ├── test_project.py
│   └── test_text_utils.py
├── corpus/
│   ├── access/
│   │   ├── __init__.py
│   │   ├── test_acquisition_blockers.py
│   │   ├── test_acquisition_decision.py
│   │   ├── test_builders.py
│   │   ├── test_combined_policy.py
│   │   ├── test_credentials.py
│   │   ├── test_elsevier_api_client.py
│   │   ├── test_elsevier_api.py
│   │   ├── test_evidence.py
│   │   ├── test_license_policy.py
│   │   ├── test_license.py
│   │   ├── test_location.py
│   │   ├── test_models.py
│   │   ├── test_oa_eligibility.py
│   │   ├── test_openalex_resolution.py
│   │   ├── test_openalex_runner.py
│   │   ├── test_openalex.py
│   │   ├── test_policy_evidence.py
│   │   ├── test_policy.py
│   │   ├── test_provider.py
│   │   ├── test_resolution.py
│   │   ├── test_route_proposal.py
│   │   ├── test_route_refinement.py
│   │   ├── test_url_verification.py
│   │   └── test_verified_resolution.py
│   ├── acquisition/
│   │   └── __init__.py
│   ├── discovery/
│   │   ├── __init__.py
│   │   ├── test_association.py
│   │   ├── test_candidates.py
│   │   ├── test_crossref.py
│   │   ├── test_deduplication.py
│   │   ├── test_execution_plan.py
│   │   ├── test_material_signals.py
│   │   ├── test_models.py
│   │   ├── test_openalex.py
│   │   ├── test_query_strategy.py
│   │   ├── test_runner.py
│   │   ├── test_screening.py
│   │   └── test_selection.py
│   ├── documents/
│   │   ├── __init__.py
│   │   ├── test_pdf_text.py
│   │   ├── test_sections.py
│   │   └── test_xml_text.py
│   ├── electronic/
│   │   ├── __init__.py
│   │   ├── test_band_calculation.py
│   │   ├── test_band_candidates.py
│   │   ├── test_band_claim_context.py
│   │   ├── test_band_claims.py
│   │   ├── test_band_material_assignment.py
│   │   ├── test_band_reference.py
│   │   ├── test_band_structured_extraction.py
│   │   ├── test_cardenas_reference.py
│   │   ├── test_compound_electronegativity_real.py
│   │   ├── test_compound_electronegativity.py
│   │   ├── test_electronegativity_qc.py
│   │   ├── test_electronegativity.py
│   │   ├── test_material_band_calculation.py
│   │   ├── test_material_band_record_builder.py
│   │   ├── test_pair_band_alignment.py
│   │   └── test_pubchem_reference_build.py
│   ├── extraction/
│   │   ├── __init__.py
│   │   ├── test_consistency.py
│   │   ├── test_context.py
│   │   ├── test_mechanism_postprocess.py
│   │   ├── test_mechanism.py
│   │   ├── test_pair_extraction.py
│   │   └── test_passages.py
│   ├── labels/
│   │   ├── __init__.py
│   │   ├── test_mechanism_aggregation.py
│   │   ├── test_pair_label_review.py
│   │   └── test_pilot_pair_label_review.py
│   ├── test_builders.py
│   └── test_storage.py
├── materials/
└── ml/
```

## Exhaustive source map — 79 current files

M = module-path migration; E = module-to-package migration; K = keep path. Every incoming reference is shown as current consumer path:line. Appendix import statements provide imported symbols and aliases; each moved target must be replaced according to the old/new path mapping. No observed consumer does not prove a module is unused.

| Old path | Proposed path | Responsibility | Reason | Affected incoming imports | Compatibility requirement | Risk |
|---|---|---|---|---|---|---|
| `src/psk_tmd/__init__.py` | `src/psk_tmd/__init__.py` | Empty package initializer; no exports or executable statements. | Keep existing package boundary and empty initializer. | `tests/common/test_project.py:1`<br>`scripts/check_setup.py:3` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/common/__init__.py` | `src/psk_tmd/common/__init__.py` | Empty package initializer; no exports or executable statements. | Shared contracts/infrastructure; preserve package/depth. | None observed | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/common/config.py` | `src/psk_tmd/common/config.py` | Central repository-relative data/results/notebook/docs paths; keep __file__.parents[3] depth stable. | Shared contracts/infrastructure; preserve package/depth. | `src/psk_tmd/corpus/access/credentials.py:10`<br>`tests/common/test_config.py:1`<br>`scripts/add_pilot_arxiv_license_evidence.py:10`<br>`scripts/apply_pilot_acquisition_blockers.py:7`<br>`scripts/apply_pilot_acquisition_decisions.py:7`<br>`scripts/apply_pilot_acquisition_route_proposals.py:7`<br>`scripts/apply_pilot_association_qc.py:7`<br>`scripts/apply_pilot_combined_policy_resolution.py:7`<br>`scripts/apply_pilot_elsevier_api_requests.py:7`<br>`scripts/apply_pilot_license_policy.py:7`<br>`scripts/apply_pilot_oa_acquisition_eligibility.py:7`<br>`scripts/apply_pilot_openalex_location_classification.py:7`<br>`scripts/apply_pilot_openalex_resolution.py:7`<br>`scripts/apply_pilot_provider_identification.py:7`<br>`scripts/apply_pilot_route_refinement.py:7`<br>`scripts/build_pilot_initial_access_records.py:7`<br>`scripts/build_pilot_material_band_records.py:6`<br>`scripts/build_pilot_pair_band_alignments.py:6`<br>`scripts/build_pilot_provider_policy_evidence.py:10`<br>`scripts/inspect_pilot_band_text.py:6`<br>`scripts/preview_elsevier_api_smoke_test.py:7`<br>`scripts/preview_openalex_access_evidence.py:10`<br>`scripts/preview_pilot_band_extraction.py:4`<br>`scripts/preview_pilot_url_verification.py:7`<br>`scripts/rescreen_pilot_discovery.py:7`<br>`scripts/review_pilot_discovery.py:7`<br>`scripts/run_pilot_discovery.py:11`<br>`scripts/run_pilot_openalex_access.py:10`<br>`scripts/run_pilot_url_verification.py:7`<br>`scripts/standardize_pilot_material_band_records.py:6` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | HIGH root-depth coupling; keep exactly in place. |
| `src/psk_tmd/common/constants.py` | `src/psk_tmd/common/constants.py` | Scientific/access/material enums and serialized values; shared vocabulary stays fixed. | Shared contracts/infrastructure; preserve package/depth. | `src/psk_tmd/common/models.py:9`<br>`src/psk_tmd/corpus/band_claim_context.py:3`<br>`src/psk_tmd/corpus/band_claims.py:5`<br>`src/psk_tmd/corpus/band_material_assignment.py:5`<br>`src/psk_tmd/corpus/band_reference.py:1`<br>`src/psk_tmd/corpus/band_structured_extraction.py:5`<br>`src/psk_tmd/corpus/builders.py:3`<br>`src/psk_tmd/corpus/cardenas_reference.py:1`<br>`src/psk_tmd/corpus/consistency.py:6`<br>`src/psk_tmd/corpus/context.py:3`<br>`src/psk_tmd/corpus/electronegativity.py:3`<br>`src/psk_tmd/corpus/extraction.py:5`<br>`src/psk_tmd/corpus/material_band_calculation.py:1`<br>`src/psk_tmd/corpus/material_band_record_builder.py:3`<br>`src/psk_tmd/corpus/mechanism_aggregation.py:3`<br>`src/psk_tmd/corpus/mechanism_postprocess.py:5`<br>`src/psk_tmd/corpus/pair_band_alignment.py:1`<br>`src/psk_tmd/corpus/pair_extraction.py:5`<br>`src/psk_tmd/corpus/pair_label_review.py:1`<br>`src/psk_tmd/corpus/passages.py:7`<br>`src/psk_tmd/corpus/sections.py:5`<br>`tests/common/test_constants.py:1`<br>`tests/common/test_models.py:5`<br>`tests/corpus/test_band_claim_context.py:3`<br>`tests/corpus/test_band_claims.py:3`<br>`tests/corpus/test_band_material_assignment.py:1`<br>`tests/corpus/test_band_reference.py:3`<br>`tests/corpus/test_band_structured_extraction.py:3`<br>`tests/corpus/test_builders.py:3`<br>`tests/corpus/test_cardenas_reference.py:3`<br>`tests/corpus/test_compound_electronegativity.py:3`<br>`tests/corpus/test_consistency.py:1`<br>`tests/corpus/test_context.py:3`<br>`tests/corpus/test_electronegativity_qc.py:6`<br>`tests/corpus/test_electronegativity.py:3`<br>`tests/corpus/test_extraction.py:1`<br>`tests/corpus/test_material_band_calculation.py:3`<br>`tests/corpus/test_material_band_record_builder.py:3`<br>`tests/corpus/test_mechanism_aggregation.py:1`<br>`tests/corpus/test_mechanism_postprocess.py:1`<br>`tests/corpus/test_pair_band_alignment.py:3`<br>`tests/corpus/test_pair_extraction.py:1`<br>`tests/corpus/test_pair_label_review.py:3`<br>`tests/corpus/test_passages.py:16`<br>`tests/corpus/test_pilot_pair_label_review.py:3`<br>`tests/corpus/test_pubchem_reference_build.py:1`<br>`tests/corpus/test_sections.py:1`<br>`scripts/build_pilot_pair_band_alignments.py:9` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | HIGH scientific/schema significance; no edits proposed. |
| `src/psk_tmd/common/exceptions.py` | `src/psk_tmd/common/exceptions.py` | Project exception hierarchy for corpus, materials, mapping and modeling. | Shared contracts/infrastructure; preserve package/depth. | `tests/common/test_exceptions.py:1` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/common/identifiers.py` | `src/psk_tmd/common/identifiers.py` | Entity-prefix enum and zero-padded sequential IDs; preserve default width and validation. | Shared contracts/infrastructure; preserve package/depth. | `tests/common/test_identifiers.py:3` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/common/logging_utils.py` | `src/psk_tmd/common/logging_utils.py` | Root logging configuration and optional file-handler directory creation. | Shared contracts/infrastructure; preserve package/depth. | `tests/common/test_logging_utils.py:3`<br>`scripts/demo_logging.py:3` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/common/models.py` | `src/psk_tmd/common/models.py` | Shared Pydantic records, material identity, sample/condition evidence, labels, bands, provenance and validators. | Shared contracts/infrastructure; preserve package/depth. | `src/psk_tmd/corpus/band_material_assignment.py:8`<br>`src/psk_tmd/corpus/band_structured_extraction.py:11`<br>`src/psk_tmd/corpus/builders.py:15`<br>`src/psk_tmd/corpus/cardenas_reference.py:4`<br>`src/psk_tmd/corpus/compound_electronegativity.py:3`<br>`src/psk_tmd/corpus/electronegativity_qc.py:6`<br>`src/psk_tmd/corpus/electronegativity.py:6`<br>`src/psk_tmd/corpus/material_band_calculation.py:4`<br>`src/psk_tmd/corpus/material_band_record_builder.py:10`<br>`src/psk_tmd/corpus/mechanism_aggregation.py:7`<br>`src/psk_tmd/corpus/pair_band_alignment.py:4`<br>`src/psk_tmd/corpus/pair_label_review.py:7`<br>`src/psk_tmd/corpus/storage.py:8`<br>`tests/common/test_models.py:29`<br>`tests/corpus/test_band_material_assignment.py:5`<br>`tests/corpus/test_band_structured_extraction.py:9`<br>`tests/corpus/test_compound_electronegativity.py:6`<br>`tests/corpus/test_electronegativity_qc.py:9`<br>`tests/corpus/test_electronegativity.py:6`<br>`tests/corpus/test_material_band_calculation.py:8`<br>`tests/corpus/test_material_band_record_builder.py:9`<br>`tests/corpus/test_mechanism_aggregation.py:5`<br>`tests/corpus/test_pair_band_alignment.py:8`<br>`tests/corpus/test_pair_label_review.py:9`<br>`tests/corpus/test_pilot_pair_label_review.py:9`<br>`tests/corpus/test_storage.py:5`<br>`scripts/build_pair_mechanism_labels.py:6`<br>`scripts/build_pilot_material_band_records.py:9`<br>`scripts/build_pilot_pair_band_alignments.py:13`<br>`scripts/migrate_pilot_v0_1_to_v0_2.py:6`<br>`scripts/preview_pair_mechanism_aggregation.py:5`<br>`scripts/preview_pilot_band_extraction.py:7`<br>`scripts/review_pilot_pair_mechanism_labels.py:5`<br>`scripts/standardize_pilot_material_band_records.py:9` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | HIGH scientific/schema significance; no edits proposed. |
| `src/psk_tmd/common/text_utils.py` | `src/psk_tmd/common/text_utils.py` | Whitespace normalization used throughout the package. | Shared contracts/infrastructure; preserve package/depth. | `src/psk_tmd/corpus/consistency.py:9`<br>`src/psk_tmd/corpus/context.py:6`<br>`src/psk_tmd/corpus/extraction.py:12`<br>`src/psk_tmd/corpus/mechanism_postprocess.py:8`<br>`src/psk_tmd/corpus/pair_extraction.py:8`<br>`src/psk_tmd/corpus/passages.py:10`<br>`src/psk_tmd/corpus/pdf_text.py:5`<br>`src/psk_tmd/corpus/sections.py:8`<br>`src/psk_tmd/corpus/xml_text.py:4`<br>`src/psk_tmd/corpus/access/acquisition_blockers.py:10`<br>`src/psk_tmd/corpus/access/acquisition_decision.py:10`<br>`src/psk_tmd/corpus/access/combined_policy.py:10`<br>`src/psk_tmd/corpus/access/elsevier_api_client.py:17`<br>`src/psk_tmd/corpus/access/elsevier_api.py:11`<br>`src/psk_tmd/corpus/access/evidence.py:13`<br>`src/psk_tmd/corpus/access/license.py:10`<br>`src/psk_tmd/corpus/access/location.py:13`<br>`src/psk_tmd/corpus/access/models.py:14`<br>`src/psk_tmd/corpus/access/policy_evidence.py:13`<br>`src/psk_tmd/corpus/access/policy.py:10`<br>`src/psk_tmd/corpus/access/provider.py:13`<br>`src/psk_tmd/corpus/access/resolution.py:6`<br>`src/psk_tmd/corpus/access/route_proposal.py:6`<br>`src/psk_tmd/corpus/access/route_refinement.py:10`<br>`src/psk_tmd/corpus/access/url_verification.py:12`<br>`src/psk_tmd/corpus/access/verified_resolution.py:6`<br>`src/psk_tmd/corpus/discovery/models.py:7`<br>`tests/common/test_text_utils.py:1` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/__init__.py` | `src/psk_tmd/corpus/__init__.py` | Empty package initializer; no exports or executable statements. | Keep existing package boundary and empty initializer. | None observed | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/band_calculation.py` | `src/psk_tmd/corpus/electronic/band_calculation.py` | Electronegativity-based CBM/VBM formula and gap consistency checks. | Keep electronic-property evidence and calculations together. | `src/psk_tmd/corpus/material_band_calculation.py:8`<br>`tests/corpus/test_band_calculation.py:3` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH numerical/provenance sensitivity; mechanical move only. |
| `src/psk_tmd/corpus/band_candidates.py` | `src/psk_tmd/corpus/electronic/band_candidates.py` | Band numeric/type/reference-scale regex candidates and source offsets. | Keep electronic-property evidence and calculations together. | `src/psk_tmd/corpus/band_claims.py:10`<br>`src/psk_tmd/corpus/band_structured_extraction.py:14`<br>`src/psk_tmd/corpus/material_band_record_builder.py:14`<br>`tests/corpus/test_band_candidates.py:3`<br>`tests/corpus/test_band_claims.py:8`<br>`tests/corpus/test_band_material_assignment.py:8`<br>`tests/corpus/test_band_structured_extraction.py:12`<br>`tests/corpus/test_material_band_record_builder.py:12` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH numerical/provenance sensitivity; mechanical move only. |
| `src/psk_tmd/corpus/band_claim_context.py` | `src/psk_tmd/corpus/electronic/band_claim_context.py` | Current-work/prior-literature/ambiguous claim-context heuristics. | Keep electronic-property evidence and calculations together. | `src/psk_tmd/corpus/band_claims.py:17`<br>`src/psk_tmd/corpus/band_structured_extraction.py:17`<br>`tests/corpus/test_band_claim_context.py:6` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH numerical/provenance sensitivity; mechanical move only. |
| `src/psk_tmd/corpus/band_claims.py` | `src/psk_tmd/corpus/electronic/band_claims.py` | Sentence-scoped numeric band claims with gap type, reference scale and context. | Keep electronic-property evidence and calculations together. | `src/psk_tmd/corpus/band_material_assignment.py:11`<br>`tests/corpus/test_band_claims.py:11`<br>`tests/corpus/test_band_material_assignment.py:11` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH numerical/provenance sensitivity; mechanical move only. |
| `src/psk_tmd/corpus/band_material_assignment.py` | `src/psk_tmd/corpus/electronic/band_material_assignment.py` | Formula-variant matching and assignment of claims to PSK/TMD; ambiguous assignments retained. | Keep electronic-property evidence and calculations together. | `src/psk_tmd/corpus/band_structured_extraction.py:20`<br>`tests/corpus/test_band_material_assignment.py:14` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH numerical/provenance sensitivity; mechanical move only. |
| `src/psk_tmd/corpus/band_reference.py` | `src/psk_tmd/corpus/electronic/band_reference.py` | Electrode/vacuum reference conversions, offsets and pH requirements. | Keep electronic-property evidence and calculations together. | `tests/corpus/test_band_reference.py:6` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH numerical/provenance sensitivity; mechanical move only. |
| `src/psk_tmd/corpus/band_structured_extraction.py` | `src/psk_tmd/corpus/electronic/band_structured_extraction.py` | Material-specific ordered/list/parenthetical band extraction, PDF-number cleanup and deduplication. | Keep electronic-property evidence and calculations together. | `src/psk_tmd/corpus/material_band_record_builder.py:17`<br>`tests/corpus/test_band_structured_extraction.py:15`<br>`tests/corpus/test_material_band_record_builder.py:15`<br>`scripts/build_pilot_material_band_records.py:13`<br>`scripts/preview_pilot_band_extraction.py:10` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH numerical/provenance sensitivity; mechanical move only. |
| `src/psk_tmd/corpus/builders.py` | `src/psk_tmd/corpus/builders.py` | Cross-layer construction of pair, sample mechanism assessment/evidence and pair-label records; keep this bridge flat. | Cross-layer record bridge; imports updated in dependency units. | `tests/corpus/test_builders.py:14`<br>`scripts/build_pair_mechanism_labels.py:10`<br>`scripts/preview_mechanism_records.py:6`<br>`scripts/preview_pair_candidates.py:6` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | HIGH scientific bridge; path stays but extraction/aggregation imports change. |
| `src/psk_tmd/corpus/cardenas_reference.py` | `src/psk_tmd/corpus/electronic/cardenas_reference.py` | Embedded Cardenas chemical-potential table, source metadata and elemental reference builders. | Keep electronic-property evidence and calculations together. | `tests/corpus/test_cardenas_reference.py:6`<br>`tests/corpus/test_compound_electronegativity_real.py:3`<br>`scripts/build_cardenas_electronegativity_reference.py:5`<br>`scripts/preview_compound_electronegativity.py:1` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH numerical/provenance sensitivity; mechanical move only. |
| `src/psk_tmd/corpus/compound_electronegativity.py` | `src/psk_tmd/corpus/electronic/compound_electronegativity.py` | Stoichiometry validation, anion substitution helpers and weighted geometric-mean electronegativity. | Keep electronic-property evidence and calculations together. | `src/psk_tmd/corpus/material_band_calculation.py:11`<br>`tests/corpus/test_compound_electronegativity_real.py:6`<br>`tests/corpus/test_compound_electronegativity.py:9`<br>`scripts/preview_compound_electronegativity.py:4` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH numerical/provenance sensitivity; mechanical move only. |
| `src/psk_tmd/corpus/consistency.py` | `src/psk_tmd/corpus/extraction/consistency.py` | Carrier-pathway heuristics and reported-mechanism consistency diagnostics; not a curated ML-label setter. | Scientific candidate/context processing, before curated labels. | `src/psk_tmd/corpus/mechanism_postprocess.py:11`<br>`tests/corpus/test_consistency.py:4`<br>`tests/corpus/test_mechanism_postprocess.py:7` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | MEDIUM import/class/path compatibility; preserve IDs and evidence. |
| `src/psk_tmd/corpus/context.py` | `src/psk_tmd/corpus/extraction/context.py` | Section-bounded neighboring block windows for evidence; preserves anchor indices. | Scientific candidate/context processing, before curated labels. | `src/psk_tmd/corpus/mechanism_postprocess.py:15`<br>`tests/corpus/test_context.py:6` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | MEDIUM import/class/path compatibility; preserve IDs and evidence. |
| `src/psk_tmd/corpus/document.py` | `src/psk_tmd/corpus/documents/document.py` | Pydantic PDF/XML text containers with page/block/section indices and extraction metadata. | Cohesive document representation/reader layer. | `src/psk_tmd/corpus/context.py:9`<br>`src/psk_tmd/corpus/mechanism_postprocess.py:18`<br>`src/psk_tmd/corpus/passages.py:13`<br>`src/psk_tmd/corpus/pdf_text.py:6`<br>`src/psk_tmd/corpus/sections.py:11`<br>`src/psk_tmd/corpus/xml_text.py:5`<br>`tests/corpus/test_context.py:9`<br>`tests/corpus/test_mechanism_postprocess.py:11`<br>`tests/corpus/test_passages.py:1`<br>`tests/corpus/test_pdf_text.py:5`<br>`tests/corpus/test_sections.py:4` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | MEDIUM import/class/path compatibility; preserve IDs and evidence. |
| `src/psk_tmd/corpus/electronegativity_qc.py` | `src/psk_tmd/corpus/electronic/electronegativity_qc.py` | Reference JSON loading and thresholded element-by-element reference comparison. | Keep electronic-property evidence and calculations together. | `tests/corpus/test_electronegativity_qc.py:12`<br>`scripts/compare_electronegativity_references.py:3` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH numerical/provenance sensitivity; mechanical move only. |
| `src/psk_tmd/corpus/electronegativity.py` | `src/psk_tmd/corpus/electronic/electronegativity.py` | PubChem payload parsing, atomic electronegativity, availability handling and explicit primary/fallback reference merge. | Keep electronic-property evidence and calculations together. | `src/psk_tmd/corpus/electronegativity_qc.py:9`<br>`tests/corpus/test_electronegativity.py:9`<br>`tests/corpus/test_pubchem_reference_build.py:4`<br>`scripts/fetch_pubchem_electronegativity_reference.py:7` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH numerical/provenance sensitivity; mechanical move only. |
| `src/psk_tmd/corpus/extraction.py` | `src/psk_tmd/corpus/extraction/mechanism.py` | Mechanism claims, characterization-role scoring, evidence candidates and consolidation; no automatic ML class mapping. | Scientific candidate/context processing, before curated labels. | `src/psk_tmd/corpus/builders.py:11`<br>`src/psk_tmd/corpus/mechanism_postprocess.py:21`<br>`tests/corpus/test_builders.py:23`<br>`tests/corpus/test_extraction.py:7`<br>`tests/corpus/test_mechanism_postprocess.py:16`<br>`scripts/inspect_mechanism_extraction.py:5`<br>`scripts/preview_mechanism_records.py:9` | E: canonical extraction.mechanism; optional explicit package re-exports; never leave same-name module/package. | HIGH: module-to-package collision, class identity and eager exports. |
| `src/psk_tmd/corpus/material_band_calculation.py` | `src/psk_tmd/corpus/electronic/material_band_calculation.py` | Compose stoichiometric electronegativity and calculated band edges; clear ineligible claim-context calculations. | Keep electronic-property evidence and calculations together. | `tests/corpus/test_material_band_calculation.py:12`<br>`scripts/standardize_pilot_material_band_records.py:13` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH numerical/provenance sensitivity; mechanical move only. |
| `src/psk_tmd/corpus/material_band_record_builder.py` | `src/psk_tmd/corpus/electronic/material_band_record_builder.py` | Unique-property checks, context/reference resolution and provenance-rich material-band records. | Keep electronic-property evidence and calculations together. | `tests/corpus/test_material_band_record_builder.py:18`<br>`scripts/build_pilot_material_band_records.py:16` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH numerical/provenance sensitivity; mechanical move only. |
| `src/psk_tmd/corpus/mechanism_aggregation.py` | `src/psk_tmd/corpus/labels/mechanism_aggregation.py` | Sample-to-pair assessment grouping, consensus, disagreement and unresolved linkage reporting. | Pair aggregation or explicit label review. | `src/psk_tmd/corpus/builders.py:22`<br>`tests/corpus/test_builders.py:32`<br>`tests/corpus/test_mechanism_aggregation.py:9`<br>`scripts/build_pair_mechanism_labels.py:13`<br>`scripts/preview_pair_mechanism_aggregation.py:9` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | MEDIUM import/class/path compatibility; preserve IDs and evidence. |
| `src/psk_tmd/corpus/mechanism_postprocess.py` | `src/psk_tmd/corpus/extraction/mechanism_postprocess.py` | Evidence anchoring/context completion and consistency-result orchestration without relabeling. | Scientific candidate/context processing, before curated labels. | `tests/corpus/test_mechanism_postprocess.py:21`<br>`scripts/preview_mechanism_records.py:18` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | MEDIUM import/class/path compatibility; preserve IDs and evidence. |
| `src/psk_tmd/corpus/pair_band_alignment.py` | `src/psk_tmd/corpus/electronic/pair_band_alignment.py` | Explicit oxidation/reduction-role band difference with pair/record/class eligibility validation. | Keep electronic-property evidence and calculations together. | `tests/corpus/test_pair_band_alignment.py:11`<br>`scripts/build_pilot_pair_band_alignments.py:17` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH numerical/provenance sensitivity; mechanical move only. |
| `src/psk_tmd/corpus/pair_extraction.py` | `src/psk_tmd/corpus/extraction/pair_extraction.py` | Formula-pattern pair candidates, context scoring, provenance and ranked primary pair selection. | Scientific candidate/context processing, before curated labels. | `src/psk_tmd/corpus/builders.py:21`<br>`tests/corpus/test_builders.py:28`<br>`tests/corpus/test_pair_extraction.py:4`<br>`scripts/preview_pair_candidates.py:7` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | MEDIUM import/class/path compatibility; preserve IDs and evidence. |
| `src/psk_tmd/corpus/pair_label_review.py` | `src/psk_tmd/corpus/labels/pair_label_review.py` | Generic accept/uncertain/exclude label operations plus fixed pilot review notes and ID coverage checks. | Pair aggregation or explicit label review. | `tests/corpus/test_pair_label_review.py:12`<br>`tests/corpus/test_pilot_pair_label_review.py:13`<br>`scripts/review_pilot_pair_mechanism_labels.py:6`<br>`scripts/review_pilot_pair_mechanism_labels.py:7` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | HIGH: disagreement flag and fixed pilot decisions require review. |
| `src/psk_tmd/corpus/passages.py` | `src/psk_tmd/corpus/extraction/passages.py` | Keyword-based scientific passage selection, section provenance and false-positive/reference exclusions. | Scientific candidate/context processing, before curated labels. | `src/psk_tmd/corpus/extraction.py:15`<br>`src/psk_tmd/corpus/pair_extraction.py:11`<br>`tests/corpus/test_extraction.py:17`<br>`tests/corpus/test_pair_extraction.py:10`<br>`tests/corpus/test_passages.py:7`<br>`scripts/inspect_mechanism_extraction.py:8`<br>`scripts/inspect_pilot_passages.py:8`<br>`scripts/preview_mechanism_records.py:12`<br>`scripts/preview_pair_candidates.py:8` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | MEDIUM import/class/path compatibility; preserve IDs and evidence. |
| `src/psk_tmd/corpus/pdf_text.py` | `src/psk_tmd/corpus/documents/pdf_text.py` | Local PDF validation and PyMuPDF block extraction into document containers. | Cohesive document representation/reader layer. | `tests/corpus/test_pdf_text.py:10`<br>`scripts/build_pilot_material_band_records.py:19`<br>`scripts/inspect_mechanism_extraction.py:11`<br>`scripts/inspect_pilot_band_text.py:9`<br>`scripts/inspect_pilot_passages.py:13`<br>`scripts/preview_mechanism_records.py:15`<br>`scripts/preview_pair_candidates.py:9`<br>`scripts/preview_pilot_band_extraction.py:14` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | MEDIUM import/class/path compatibility; preserve IDs and evidence. |
| `src/psk_tmd/corpus/sections.py` | `src/psk_tmd/corpus/documents/sections.py` | Heading recognition and PDF-block/XML-section scientific role assignment. | Cohesive document representation/reader layer. | `src/psk_tmd/corpus/context.py:12`<br>`src/psk_tmd/corpus/mechanism_postprocess.py:25`<br>`src/psk_tmd/corpus/passages.py:16`<br>`tests/corpus/test_sections.py:9` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | MEDIUM import/class/path compatibility; preserve IDs and evidence. |
| `src/psk_tmd/corpus/storage.py` | `src/psk_tmd/corpus/storage.py` | Generic model JSON I/O plus frozen pilot table registry and relationship validation; retain corpus-level service. | Shared frozen pilot storage contract; avoid semantic relocation. | `tests/corpus/test_storage.py:6`<br>`scripts/inspect_pilot_v0_2.py:5`<br>`scripts/migrate_pilot_v0_1_to_v0_2.py:17` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | HIGH data-contract significance; no location change. |
| `src/psk_tmd/corpus/xml_text.py` | `src/psk_tmd/corpus/documents/xml_text.py` | Local XML parsing, namespaces, top-level section selection and document containers. | Cohesive document representation/reader layer. | `tests/corpus/test_xml_text.py:3` | M: update all consumers; optional old-path explicit wrapper; preserve signatures, object identity, errors and schemas. | MEDIUM import/class/path compatibility; preserve IDs and evidence. |
| `src/psk_tmd/corpus/access/__init__.py` | `src/psk_tmd/corpus/access/__init__.py` | Empty package initializer; no exports or executable statements. | Keep existing package boundary and empty initializer. | None observed | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/acquisition_blockers.py` | `src/psk_tmd/corpus/access/acquisition_blockers.py` | Enumerate acquisition blockers from access and policy state. | Preserve established discovery/access package responsibility. | `tests/corpus/access/test_acquisition_blockers.py:1`<br>`scripts/apply_pilot_acquisition_blockers.py:10` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/acquisition_decision.py` | `src/psk_tmd/corpus/access/acquisition_decision.py` | Resolve acquisition decision and reason from access/policy inputs. | Preserve established discovery/access package responsibility. | `tests/corpus/access/test_acquisition_decision.py:1`<br>`scripts/apply_pilot_acquisition_decisions.py:10` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/builders.py` | `src/psk_tmd/corpus/access/builders.py` | Build access IDs and initial records from discovery candidates/selection. | Preserve established discovery/access package responsibility. | `tests/corpus/access/test_builders.py:3`<br>`scripts/build_pilot_initial_access_records.py:10` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/combined_policy.py` | `src/psk_tmd/corpus/access/combined_policy.py` | Combine article-license and provider evidence, conditions and three permission statuses. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/acquisition_blockers.py:13`<br>`src/psk_tmd/corpus/access/acquisition_decision.py:13`<br>`src/psk_tmd/corpus/access/oa_eligibility.py:9`<br>`tests/corpus/access/test_acquisition_blockers.py:5`<br>`tests/corpus/access/test_acquisition_decision.py:5`<br>`tests/corpus/access/test_combined_policy.py:1`<br>`tests/corpus/access/test_oa_eligibility.py:1`<br>`scripts/apply_pilot_acquisition_blockers.py:13`<br>`scripts/apply_pilot_acquisition_decisions.py:13`<br>`scripts/apply_pilot_combined_policy_resolution.py:10` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/credentials.py` | `src/psk_tmd/corpus/access/credentials.py` | Credential-readiness helpers; import-time load_dotenv side effect. No secret values inspected. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/elsevier_api_client.py:20`<br>`tests/corpus/access/test_credentials.py:3`<br>`scripts/check_elsevier_api_readiness.py:1` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | HIGH import-time .env loading; keep path, guard tests. |
| `src/psk_tmd/corpus/access/elsevier_api_client.py` | `src/psk_tmd/corpus/access/elsevier_api_client.py` | Elsevier HTTP retrieval, SSL/content detection and entitlement classification; network at call time, credential dependency. | Preserve established discovery/access package responsibility. | `tests/corpus/access/test_elsevier_api_client.py:1`<br>`scripts/preview_elsevier_api_smoke_test.py:13` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/elsevier_api.py` | `src/psk_tmd/corpus/access/elsevier_api.py` | DOI normalization and official Elsevier request URL/model construction. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/elsevier_api_client.py:23`<br>`tests/corpus/access/test_elsevier_api.py:3`<br>`scripts/apply_pilot_elsevier_api_requests.py:10`<br>`scripts/preview_elsevier_api_smoke_test.py:10` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/evidence.py` | `src/psk_tmd/corpus/access/evidence.py` | Typed access-evidence records and source/evidence enums. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/openalex_resolution.py:1`<br>`src/psk_tmd/corpus/access/openalex_runner.py:9`<br>`src/psk_tmd/corpus/access/openalex.py:15`<br>`src/psk_tmd/corpus/access/resolution.py:9`<br>`tests/corpus/access/test_evidence.py:7`<br>`tests/corpus/access/test_openalex_resolution.py:3`<br>`tests/corpus/access/test_openalex_runner.py:5`<br>`tests/corpus/access/test_openalex.py:7`<br>`tests/corpus/access/test_resolution.py:7`<br>`scripts/apply_pilot_license_policy.py:10`<br>`scripts/apply_pilot_openalex_resolution.py:10` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/license_policy.py` | `src/psk_tmd/corpus/access/license_policy.py` | Article-license-based TDM/local-copy/redistribution assessments. | Preserve established discovery/access package responsibility. | `tests/corpus/access/test_combined_policy.py:12`<br>`tests/corpus/access/test_license_policy.py:5`<br>`scripts/apply_pilot_license_policy.py:17` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/license.py` | `src/psk_tmd/corpus/access/license.py` | License-token/version normalization and normalized license classification. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/license_policy.py:1`<br>`tests/corpus/access/test_combined_policy.py:9`<br>`tests/corpus/access/test_license_policy.py:1`<br>`tests/corpus/access/test_license.py:1`<br>`scripts/apply_pilot_license_policy.py:14` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/location.py` | `src/psk_tmd/corpus/access/location.py` | Repository/publisher/other source classification by URL host. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/oa_eligibility.py:12`<br>`src/psk_tmd/corpus/access/route_proposal.py:9`<br>`src/psk_tmd/corpus/access/verified_resolution.py:9`<br>`tests/corpus/access/test_location.py:1`<br>`tests/corpus/access/test_oa_eligibility.py:4`<br>`tests/corpus/access/test_route_proposal.py:1`<br>`tests/corpus/access/test_verified_resolution.py:1`<br>`scripts/apply_pilot_acquisition_route_proposals.py:10`<br>`scripts/apply_pilot_openalex_location_classification.py:10` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/models.py` | `src/psk_tmd/corpus/access/models.py` | Access state, routes, TDM/full-text enums and validated access records. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/acquisition_blockers.py:17`<br>`src/psk_tmd/corpus/access/acquisition_decision.py:17`<br>`src/psk_tmd/corpus/access/builders.py:1`<br>`src/psk_tmd/corpus/access/combined_policy.py:13`<br>`src/psk_tmd/corpus/access/license_policy.py:5`<br>`src/psk_tmd/corpus/access/openalex_resolution.py:5`<br>`src/psk_tmd/corpus/access/openalex_runner.py:12`<br>`src/psk_tmd/corpus/access/openalex.py:20`<br>`src/psk_tmd/corpus/access/policy.py:13`<br>`src/psk_tmd/corpus/access/resolution.py:12`<br>`src/psk_tmd/corpus/access/route_proposal.py:13`<br>`src/psk_tmd/corpus/access/route_refinement.py:13`<br>`src/psk_tmd/corpus/access/verified_resolution.py:13`<br>`tests/corpus/access/test_acquisition_blockers.py:9`<br>`tests/corpus/access/test_acquisition_decision.py:9`<br>`tests/corpus/access/test_builders.py:9`<br>`tests/corpus/access/test_combined_policy.py:15`<br>`tests/corpus/access/test_license_policy.py:12`<br>`tests/corpus/access/test_models.py:7`<br>`tests/corpus/access/test_openalex_resolution.py:8`<br>`tests/corpus/access/test_openalex_runner.py:10`<br>`tests/corpus/access/test_openalex.py:11`<br>`tests/corpus/access/test_policy.py:7`<br>`tests/corpus/access/test_resolution.py:12`<br>`tests/corpus/access/test_route_proposal.py:5`<br>`tests/corpus/access/test_route_refinement.py:1`<br>`tests/corpus/access/test_verified_resolution.py:4`<br>`scripts/apply_pilot_acquisition_blockers.py:16`<br>`scripts/apply_pilot_acquisition_decisions.py:16`<br>`scripts/apply_pilot_license_policy.py:20`<br>`scripts/apply_pilot_openalex_resolution.py:13`<br>`scripts/apply_pilot_route_refinement.py:10`<br>`scripts/preview_openalex_access_evidence.py:13`<br>`scripts/run_pilot_openalex_access.py:13` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/oa_eligibility.py` | `src/psk_tmd/corpus/access/oa_eligibility.py` | OA eligibility and automated/manual/metadata modes from URL and permission evidence. | Preserve established discovery/access package responsibility. | `tests/corpus/access/test_oa_eligibility.py:7`<br>`scripts/apply_pilot_oa_acquisition_eligibility.py:10` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/openalex_resolution.py` | `src/psk_tmd/corpus/access/openalex_resolution.py` | Evidence-based proposed OpenAlex access resolution. | Preserve established discovery/access package responsibility. | `tests/corpus/access/test_openalex_resolution.py:14`<br>`scripts/apply_pilot_openalex_resolution.py:17` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/openalex_runner.py` | `src/psk_tmd/corpus/access/openalex_runner.py` | Bounded/delayed lookup orchestration and per-call results. | Preserve established discovery/access package responsibility. | `tests/corpus/access/test_openalex_runner.py:13`<br>`scripts/run_pilot_openalex_access.py:16` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/openalex.py` | `src/psk_tmd/corpus/access/openalex.py` | DOI lookup HTTP client and OA/location/license/version evidence builders. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/openalex_runner.py:15`<br>`tests/corpus/access/test_openalex.py:14`<br>`scripts/preview_openalex_access_evidence.py:16` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/policy_evidence.py` | `src/psk_tmd/corpus/access/policy_evidence.py` | Provider policy evidence, scope, decisions, conditions and provenance models. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/combined_policy.py:20`<br>`tests/corpus/access/test_combined_policy.py:21`<br>`tests/corpus/access/test_policy_evidence.py:7`<br>`scripts/apply_pilot_combined_policy_resolution.py:16`<br>`scripts/build_pilot_provider_policy_evidence.py:13` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/policy.py` | `src/psk_tmd/corpus/access/policy.py` | TDM/AI-use policy-assessment records and basis enums. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/combined_policy.py:16`<br>`src/psk_tmd/corpus/access/license_policy.py:8`<br>`tests/corpus/access/test_acquisition_blockers.py:13`<br>`tests/corpus/access/test_acquisition_decision.py:13`<br>`tests/corpus/access/test_combined_policy.py:18`<br>`tests/corpus/access/test_license_policy.py:15`<br>`tests/corpus/access/test_policy.py:10`<br>`scripts/apply_pilot_combined_policy_resolution.py:13`<br>`scripts/apply_pilot_license_policy.py:23` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/provider.py` | `src/psk_tmd/corpus/access/provider.py` | Provider identification from publisher names and URL hosts. | Preserve established discovery/access package responsibility. | `tests/corpus/access/test_provider.py:1`<br>`scripts/apply_pilot_provider_identification.py:10` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/resolution.py` | `src/psk_tmd/corpus/access/resolution.py` | Validated proposed access resolution, evidence IDs and linkage. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/openalex_resolution.py:11`<br>`tests/corpus/access/test_resolution.py:19` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/route_proposal.py` | `src/psk_tmd/corpus/access/route_proposal.py` | Evidence-dependent acquisition-route proposals. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/verified_resolution.py:19`<br>`tests/corpus/access/test_route_proposal.py:8`<br>`tests/corpus/access/test_verified_resolution.py:10`<br>`scripts/apply_pilot_acquisition_route_proposals.py:14` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/route_refinement.py` | `src/psk_tmd/corpus/access/route_refinement.py` | Stable-source URL selection and refined route/basis. | Preserve established discovery/access package responsibility. | `tests/corpus/access/test_route_refinement.py:4`<br>`scripts/apply_pilot_route_refinement.py:13` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/url_verification.py` | `src/psk_tmd/corpus/access/url_verification.py` | Bounded URL HTTP probe, SSL/content headers and PDF/HTML detection. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/verified_resolution.py:22`<br>`tests/corpus/access/test_url_verification.py:5`<br>`tests/corpus/access/test_url_verification.py:483`<br>`tests/corpus/access/test_verified_resolution.py:13`<br>`scripts/preview_pilot_url_verification.py:10`<br>`scripts/run_pilot_url_verification.py:10` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/access/verified_resolution.py` | `src/psk_tmd/corpus/access/verified_resolution.py` | Combine verification and route evidence into access proposals. | Preserve established discovery/access package responsibility. | `tests/corpus/access/test_verified_resolution.py:16` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/acquisition/__init__.py` | `src/psk_tmd/corpus/acquisition/__init__.py` | Empty package initializer; no exports or executable statements. | Keep existing package boundary and empty initializer. | None observed | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/discovery/__init__.py` | `src/psk_tmd/corpus/discovery/__init__.py` | Empty package initializer; no exports or executable statements. | Keep existing package boundary and empty initializer. | None observed | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/discovery/association.py` | `src/psk_tmd/corpus/discovery/association.py` | Title association/QC decisions from screening and material signals. | Preserve established discovery/access package responsibility. | `tests/corpus/discovery/test_association.py:1`<br>`scripts/apply_pilot_association_qc.py:10` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/discovery/candidates.py` | `src/psk_tmd/corpus/discovery/candidates.py` | Group discovery hits and preserve source ranks/provenance in candidate records. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/builders.py:7`<br>`src/psk_tmd/corpus/discovery/selection.py:5`<br>`tests/corpus/access/test_builders.py:14`<br>`tests/corpus/discovery/test_candidates.py:3`<br>`tests/corpus/discovery/test_selection.py:1`<br>`scripts/build_pilot_initial_access_records.py:13`<br>`scripts/preview_discovery_runner.py:5`<br>`scripts/run_pilot_discovery.py:14` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/discovery/crossref.py` | `src/psk_tmd/corpus/discovery/crossref.py` | Crossref record normalization, URL building and network discovery functions. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/discovery/runner.py:10`<br>`tests/corpus/discovery/test_crossref.py:3`<br>`scripts/preview_combined_discovery.py:1`<br>`scripts/preview_crossref_discovery.py:1` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/discovery/deduplication.py` | `src/psk_tmd/corpus/discovery/deduplication.py` | DOI/title grouping and field-level discovery-record merging. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/discovery/candidates.py:5`<br>`tests/corpus/discovery/test_deduplication.py:3`<br>`scripts/preview_combined_discovery.py:4` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/discovery/execution_plan.py` | `src/psk_tmd/corpus/discovery/execution_plan.py` | Pilot query selection and source/query execution-plan records. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/discovery/runner.py:13`<br>`tests/corpus/discovery/test_execution_plan.py:3`<br>`tests/corpus/discovery/test_runner.py:3`<br>`scripts/preview_discovery_execution_plan.py:5`<br>`scripts/preview_discovery_runner.py:8`<br>`scripts/run_pilot_discovery.py:18` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/discovery/material_signals.py` | `src/psk_tmd/corpus/discovery/material_signals.py` | Formula and material-keyword signals for discovery screening. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/discovery/association.py:5`<br>`src/psk_tmd/corpus/discovery/screening.py:8`<br>`tests/corpus/discovery/test_material_signals.py:1` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/discovery/models.py` | `src/psk_tmd/corpus/discovery/models.py` | Validated discovery record and DOI/optional-text normalization. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/discovery/association.py:8`<br>`src/psk_tmd/corpus/discovery/candidates.py:9`<br>`src/psk_tmd/corpus/discovery/crossref.py:14`<br>`src/psk_tmd/corpus/discovery/deduplication.py:5`<br>`src/psk_tmd/corpus/discovery/openalex.py:12`<br>`src/psk_tmd/corpus/discovery/runner.py:16`<br>`src/psk_tmd/corpus/discovery/screening.py:11`<br>`tests/corpus/access/test_builders.py:17`<br>`tests/corpus/discovery/test_association.py:5`<br>`tests/corpus/discovery/test_candidates.py:10`<br>`tests/corpus/discovery/test_deduplication.py:11`<br>`tests/corpus/discovery/test_models.py:7`<br>`tests/corpus/discovery/test_runner.py:6`<br>`tests/corpus/discovery/test_screening.py:1`<br>`tests/corpus/discovery/test_selection.py:4`<br>`scripts/apply_pilot_association_qc.py:14`<br>`scripts/build_pilot_initial_access_records.py:17`<br>`scripts/rescreen_pilot_discovery.py:10` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/discovery/openalex.py` | `src/psk_tmd/corpus/discovery/openalex.py` | OpenAlex record normalization, abstract reconstruction, URL building and discovery retrieval. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/discovery/runner.py:19`<br>`tests/corpus/discovery/test_openalex.py:3`<br>`scripts/preview_combined_discovery.py:7`<br>`scripts/preview_openalex_discovery.py:1` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/discovery/query_strategy.py` | `src/psk_tmd/corpus/discovery/query_strategy.py` | Query families and default PSK/TMD discovery query construction. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/discovery/execution_plan.py:5`<br>`tests/corpus/discovery/test_execution_plan.py:9`<br>`tests/corpus/discovery/test_query_strategy.py:3`<br>`scripts/preview_discovery_execution_plan.py:9`<br>`scripts/preview_discovery_queries.py:5`<br>`scripts/preview_discovery_runner.py:12`<br>`scripts/run_pilot_discovery.py:22` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/discovery/runner.py` | `src/psk_tmd/corpus/discovery/runner.py` | Injected/default discovery fetcher orchestration, delays and per-hit/run metadata. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/discovery/candidates.py:12`<br>`tests/corpus/discovery/test_candidates.py:13`<br>`tests/corpus/discovery/test_runner.py:9`<br>`scripts/preview_discovery_runner.py:15`<br>`scripts/run_pilot_discovery.py:25` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/discovery/screening.py` | `src/psk_tmd/corpus/discovery/screening.py` | Photocatalytic/material relevance screening and PASS/REVIEW/REJECT reasons. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/builders.py:10`<br>`src/psk_tmd/corpus/discovery/association.py:11`<br>`src/psk_tmd/corpus/discovery/selection.py:8`<br>`tests/corpus/access/test_builders.py:20`<br>`tests/corpus/discovery/test_association.py:8`<br>`tests/corpus/discovery/test_screening.py:4`<br>`tests/corpus/discovery/test_selection.py:7`<br>`scripts/apply_pilot_association_qc.py:17`<br>`scripts/build_pilot_initial_access_records.py:20`<br>`scripts/preview_combined_discovery.py:10`<br>`scripts/preview_discovery_runner.py:18`<br>`scripts/rescreen_pilot_discovery.py:13`<br>`scripts/run_pilot_discovery.py:29` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/corpus/discovery/selection.py` | `src/psk_tmd/corpus/discovery/selection.py` | Select actionable candidates by screening status and bounded selection rules. | Preserve established discovery/access package responsibility. | `src/psk_tmd/corpus/access/builders.py:13`<br>`tests/corpus/access/test_builders.py:24`<br>`tests/corpus/discovery/test_selection.py:11`<br>`scripts/preview_discovery_runner.py:21`<br>`scripts/rescreen_pilot_discovery.py:16`<br>`scripts/run_pilot_discovery.py:33` | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/materials/__init__.py` | `src/psk_tmd/materials/__init__.py` | Empty package initializer; no exports or executable statements. | Keep existing package boundary and empty initializer. | None observed | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |
| `src/psk_tmd/ml/__init__.py` | `src/psk_tmd/ml/__init__.py` | Empty package initializer; no exports or executable statements. | Keep existing package boundary and empty initializer. | None observed | K: same public module path, symbols and serialized behavior; update outbound imports only if ledger target moves. | LOW move exposure; preserve behavior and current imports. |

## Exhaustive test map — 77 current files

All test logic is retained. Update imports in unmoved tests too. The import ledger gives every current imported symbol. Statements below describe static assertions/dependencies, not executed test outcomes. Collection risk applies even where file contents are unchanged.

| Old path | Proposed path | Responsibility/evidence | Current project imports | Required edits/compatibility | Collection and execution risk |
|---|---|---|---|---|---|
| `tests/common/test_config.py` | `tests/common/test_config.py` | Assertions include `test_project_root_exists`, `test_data_directory_exists`, `test_results_directory_exists`; 3 top-level test functions (not parametrized case count). | `psk_tmd.common.config` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. Checkout root/data/results existence assumptions. |
| `tests/common/test_constants.py` | `tests/common/test_constants.py` | Assertions include `test_material_type_values`, `test_data_source_values`, `test_charge_transfer_class_values`, `test_mechanism_label_values`; 22 top-level test functions (not parametrized case count). | `psk_tmd.common.constants` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/common/test_exceptions.py` | `tests/common/test_exceptions.py` | Assertions include `test_project_exceptions_inherit_from_base_exception`, `test_project_exception_can_be_raised_and_caught`; 2 top-level test functions (not parametrized case count). | `psk_tmd.common.exceptions` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/common/test_identifiers.py` | `tests/common/test_identifiers.py` | Assertions include `test_entity_prefix_values`, `test_make_sample_id`, `test_make_mapping_id`, `test_custom_width`; 6 top-level test functions (not parametrized case count). | `psk_tmd.common.identifiers` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/common/test_logging_utils.py` | `tests/common/test_logging_utils.py` | Assertions include `test_setup_logging_sets_root_level`; 1 top-level test functions (not parametrized case count). | `psk_tmd.common.logging_utils` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/common/test_models.py` | `tests/common/test_models.py` | Assertions include `test_paper_record_valid`, `test_paper_record_rejects_invalid_year`, `test_psk_description_with_doping`, `test_psk_description_allows_multiple_site_dopants`; 53 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.common.models` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/common/test_project.py` | `tests/common/test_project.py` | Assertions include `test_package_import`; 1 top-level test functions (not parametrized case count). | `psk_tmd` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/common/test_text_utils.py` | `tests/common/test_text_utils.py` | Assertions include `test_normalize_whitespace_collapses_multiple_spaces`, `test_normalize_whitespace_removes_line_breaks_and_tabs`, `test_normalize_whitespace_strips_edges`, `test_normalize_whitespace_handles_empty_string`; 5 top-level test functions (not parametrized case count). | `psk_tmd.common.text_utils` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/test_band_calculation.py` | `tests/corpus/electronic/test_band_calculation.py` | Assertions include `test_default_free_electron_energy`, `test_calculate_standard_band_edges`, `test_band_edge_difference_equals_band_gap`, `test_validate_band_edge_gap`; 8 top-level test functions (not parametrized case count). | `psk_tmd.corpus.band_calculation` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_band_candidates.py` | `tests/corpus/electronic/test_band_candidates.py` | Assertions include `test_extract_band_gap`, `test_extract_eg_terminology`, `test_extract_cbm`, `test_extract_vbm`; 12 top-level test functions (not parametrized case count). | `psk_tmd.corpus.band_candidates` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_band_claim_context.py` | `tests/corpus/electronic/test_band_claim_context.py` | Assertions include `test_current_work_this_study`, `test_current_work_we_determined`, `test_current_work_our_results`, `test_prior_literature_previously_reported`; 9 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.corpus.band_claim_context` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_band_claims.py` | `tests/corpus/electronic/test_band_claims.py` | Assertions include `test_find_sentence_span`, `test_current_work_band_gap_claim`, `test_prior_literature_claim`, `test_different_sentences_get_different_contexts`; 13 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.corpus.band_candidates`<br>`psk_tmd.corpus.band_claims` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_band_material_assignment.py` | `tests/corpus/electronic/test_band_material_assignment.py` | Assertions include `test_normalize_unicode_subscripts`, `test_formula_occurs_in_text`, `test_unicode_formula_occurs_in_text`, `test_assign_psk_claim`; 10 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.common.models`<br>`psk_tmd.corpus.band_candidates`<br>`psk_tmd.corpus.band_claims`<br>`psk_tmd.corpus.band_material_assignment` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_band_reference.py` | `tests/corpus/electronic/test_band_reference.py` | Assertions include `test_normalize_reference_detail`, `test_ag_agcl_default_offset`, `test_ag_agcl_explicit_offset`, `test_nhe_passes_through`; 12 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.corpus.band_reference` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_band_structured_extraction.py` | `tests/corpus/electronic/test_band_structured_extraction.py` | Assertions include `test_normalize_pdf_minus_artifact`, `test_mao_band_gap_respectively`, `test_rashki_heterostructure_gap_is_skipped`, `test_rashki_cb_respectively`; 15 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.common.models`<br>`psk_tmd.corpus.band_candidates`<br>`psk_tmd.corpus.band_structured_extraction` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_builders.py` | `tests/corpus/test_builders.py` | Assertions include `test_build_pair_record`, `test_pair_builder_does_not_normalize_formulas`, `test_build_pair_record_uses_primary_candidate`, `test_build_pair_mechanism_label`; 15 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.corpus.builders`<br>`psk_tmd.corpus.extraction`<br>`psk_tmd.corpus.pair_extraction`<br>`psk_tmd.corpus.mechanism_aggregation` | Keep file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/test_cardenas_reference.py` | `tests/corpus/electronic/test_cardenas_reference.py` | Assertions include `test_cardenas_reference_size`, `test_chemical_potential_to_electronegativity`, `test_cardenas_values_are_tabulated`, `test_cardenas_rare_earth_coverage`; 10 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.corpus.cardenas_reference` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_compound_electronegativity_real.py` | `tests/corpus/electronic/test_compound_electronegativity_real.py` | Assertions include `test_catio3_electronegativity`, `test_lanio3_electronegativity`, `test_pbtio3_electronegativity`, `test_mos2_electronegativity`; 5 top-level test functions (not parametrized case count). | `psk_tmd.corpus.cardenas_reference`<br>`psk_tmd.corpus.compound_electronegativity` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_compound_electronegativity.py` | `tests/corpus/electronic/test_compound_electronegativity.py` | Assertions include `test_simple_two_element_composition`, `test_abo3_composition`, `test_mx2_composition`, `test_fractional_stoichiometry`; 14 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.common.models`<br>`psk_tmd.corpus.compound_electronegativity` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_consistency.py` | `tests/corpus/extraction/test_consistency.py` | Assertions include `test_normalize_soft_hyphen`, `test_normalize_line_break_hyphen`, `test_classify_type_ii_like_pathway`, `test_classify_mediated_recombination_pathway`; 13 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.corpus.consistency` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_context.py` | `tests/corpus/extraction/test_context.py` | Assertions include `test_build_evidence_context_window`, `test_context_does_not_cross_section`, `test_missing_context_anchor_returns_none`, `test_negative_context_window_invalid`; 4 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.corpus.context`<br>`psk_tmd.corpus.document` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_electronegativity_qc.py` | `tests/corpus/electronic/test_electronegativity_qc.py` | Assertions include `test_compare_common_available_values`, `test_unavailable_validation_value_is_skipped`, `test_large_discrepancy_is_flagged`, `test_get_flagged_comparisons`; 6 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.common.models`<br>`psk_tmd.corpus.electronegativity_qc` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. Local tmp_path fixtures; do not substitute real pilot/article files. |
| `tests/corpus/test_electronegativity.py` | `tests/corpus/electronic/test_electronegativity.py` | Assertions include `test_parse_optional_float`, `test_invalid_optional_float_fails`, `test_calculate_atomic_absolute_electronegativity`, `test_negative_ionization_energy_fails`; 14 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.common.models`<br>`psk_tmd.corpus.electronegativity` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_extraction.py` | `tests/corpus/extraction/test_mechanism.py` | Assertions include `test_find_z_scheme_claim`, `test_find_broken_z_scheme_claim`, `test_find_type_ii_claim`, `test_type_iv_is_not_type_i`; 29 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.corpus.extraction`<br>`psk_tmd.corpus.passages` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_material_band_calculation.py` | `tests/corpus/electronic/test_material_band_calculation.py` | Assertions include `test_populate_material_electronegativity`, `test_populate_calculated_band_edges`, `test_missing_band_gap_leaves_band_edges_empty`, `test_prior_literature_does_not_get_standardized_band_edges`; 9 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.common.models`<br>`psk_tmd.corpus.material_band_calculation` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_material_band_record_builder.py` | `tests/corpus/electronic/test_material_band_record_builder.py` | Assertions include `test_build_complete_material_record`, `test_unknown_reference_scale_when_not_reported`, `test_missing_property_remains_none`, `test_conflicting_property_values_fail`; 8 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.common.models`<br>`psk_tmd.corpus.band_candidates`<br>`psk_tmd.corpus.band_structured_extraction`<br>`psk_tmd.corpus.material_band_record_builder` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_mechanism_aggregation.py` | `tests/corpus/labels/test_mechanism_aggregation.py` | Assertions include `test_single_mechanism_consensus`, `test_repeated_labels_collapse`, `test_contradictory_mechanisms`, `test_unknown_does_not_create_disagreement`; 11 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.common.models`<br>`psk_tmd.corpus.mechanism_aggregation` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_mechanism_postprocess.py` | `tests/corpus/extraction/test_mechanism_postprocess.py` | Assertions include `test_calculate_text_overlap`, `test_find_evidence_anchor_block`, `test_evidence_context_sizes`, `test_complete_single_evidence_candidate`; 9 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.corpus.consistency`<br>`psk_tmd.corpus.document`<br>`psk_tmd.corpus.extraction`<br>`psk_tmd.corpus.mechanism_postprocess` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_pair_band_alignment.py` | `tests/corpus/electronic/test_pair_band_alignment.py` | Assertions include `test_mediated_band_difference`, `test_mediated_band_difference_preserves_sign`, `test_build_pair_band_alignment`, `test_reversing_roles_changes_result`; 19 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.common.models`<br>`psk_tmd.corpus.pair_band_alignment` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_pair_extraction.py` | `tests/corpus/extraction/test_pair_extraction.py` | Assertions include `test_extract_simple_psk_formula`, `test_extract_simple_tmd_formula`, `test_reject_incomplete_tmd_formula`, `test_extract_common_pilot_pair`; 16 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.corpus.pair_extraction`<br>`psk_tmd.corpus.passages` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_pair_label_review.py` | `tests/corpus/labels/test_pair_label_review.py` | Assertions include `test_accept_pair_label`, `test_accept_pair_label_with_override`, `test_cannot_accept_unresolved_mechanism`, `test_cannot_accept_without_ml_class`; 7 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.common.models`<br>`psk_tmd.corpus.pair_label_review` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_passages.py` | `tests/corpus/extraction/test_passages.py` | Assertions include `test_split_into_paragraphs`, `test_find_matched_terms_case_insensitive`, `test_mott_schottky_does_not_match_schottky`, `test_select_relevant_passages_from_pdf`; 15 top-level test functions (not parametrized case count). | `psk_tmd.corpus.document`<br>`psk_tmd.corpus.passages`<br>`psk_tmd.common.constants` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_pdf_text.py` | `tests/corpus/documents/test_pdf_text.py` | Assertions include `test_document_page_valid`, `test_pdf_document_text_result_valid`, `test_extract_pdf_text`, `test_extract_pdf_text_rejects_missing_file`; 5 top-level test functions (not parametrized case count). | `psk_tmd.corpus.document`<br>`psk_tmd.corpus.pdf_text` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. PyMuPDF/fitz dependency; synthetic tmp_path PDF I/O. |
| `tests/corpus/test_pilot_pair_label_review.py` | `tests/corpus/labels/test_pilot_pair_label_review.py` | Assertions include `test_review_all_pilot_labels`, `test_pilot_review_preserves_label_values`, `test_unknown_pilot_pair_fails`, `test_missing_pilot_pair_fails`; 4 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.common.models`<br>`psk_tmd.corpus.pair_label_review` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_pubchem_reference_build.py` | `tests/corpus/electronic/test_pubchem_reference_build.py` | Assertions include `test_build_output_payload`, `test_output_preserves_unavailable_element`; 2 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.corpus.electronegativity` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_sections.py` | `tests/corpus/documents/test_sections.py` | Assertions include `test_strip_numbered_heading_prefix`, `test_detect_introduction_heading`, `test_detect_experimental_heading`, `test_detect_results_heading`; 13 top-level test functions (not parametrized case count). | `psk_tmd.common.constants`<br>`psk_tmd.corpus.document`<br>`psk_tmd.corpus.sections` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. |
| `tests/corpus/test_storage.py` | `tests/corpus/test_storage.py` | Assertions include `test_save_model_list`, `test_load_model_list`, `test_round_trip_model_list`, `test_load_model_list_rejects_non_list_json`; 14 top-level test functions (not parametrized case count). | `psk_tmd.common.models`<br>`psk_tmd.corpus.storage` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. Local tmp_path fixtures; do not substitute real pilot/article files. |
| `tests/corpus/test_xml_text.py` | `tests/corpus/documents/test_xml_text.py` | Assertions include `test_get_local_tag_without_namespace`, `test_get_local_tag_with_namespace`, `test_extract_xml_text`, `test_extract_namespaced_xml`; 7 top-level test functions (not parametrized case count). | `psk_tmd.corpus.xml_text` | Move entire file. Replace mapped import targets; preserve imported names and test assertions. No test wrappers/duplicates. | Moved node IDs/package names; compare guarded collection; no assertion changes. Local tmp_path fixtures; do not substitute real pilot/article files. |
| `tests/corpus/access/__init__.py` | `tests/corpus/access/__init__.py` | Empty test package initializer; no tests/exports. | None observed | Keep file. No relocated imports observed. No test wrappers/duplicates. | Keep package boundary empty. |
| `tests/corpus/access/test_acquisition_blockers.py` | `tests/corpus/access/test_acquisition_blockers.py` | Assertions include `test_ready_record_has_no_blockers`, `test_multiple_blockers_are_preserved`, `test_conditional_policy_is_not_a_blocker`, `test_unclear_automated_access_is_a_blocker`; 7 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.acquisition_blockers`<br>`psk_tmd.corpus.access.combined_policy`<br>`psk_tmd.corpus.access.models`<br>`psk_tmd.corpus.access.policy` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_acquisition_decision.py` | `tests/corpus/access/test_acquisition_decision.py` | Assertions include `test_verified_pdf_can_auto_acquire`, `test_conditional_automated_access_can_auto_acquire`, `test_unclear_tdm_requires_review`, `test_not_permitted_tdm_becomes_metadata_only`; 8 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.acquisition_decision`<br>`psk_tmd.corpus.access.combined_policy`<br>`psk_tmd.corpus.access.models`<br>`psk_tmd.corpus.access.policy` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_builders.py` | `tests/corpus/access/test_builders.py` | Assertions include `test_build_access_id`, `test_invalid_access_id_index`, `test_build_initial_access_record`, `test_oa_discovery_signal_does_not_resolve_access`; 9 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.builders`<br>`psk_tmd.corpus.access.models`<br>`psk_tmd.corpus.discovery.candidates`<br>`psk_tmd.corpus.discovery.models`<br>`psk_tmd.corpus.discovery.screening`<br>`psk_tmd.corpus.discovery.selection` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_combined_policy.py` | `tests/corpus/access/test_combined_policy.py` | Assertions include `test_license_permitted_tdm_stays_permitted`, `test_provider_prohibition_wins`, `test_unclear_license_can_be_resolved_by_permitted_policy`, `test_conditional_policy_does_not_override_unclear_license`; 12 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.combined_policy`<br>`psk_tmd.corpus.access.license`<br>`psk_tmd.corpus.access.license_policy`<br>`psk_tmd.corpus.access.models`<br>`psk_tmd.corpus.access.policy`<br>`psk_tmd.corpus.access.policy_evidence` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_credentials.py` | `tests/corpus/access/test_credentials.py` | Assertions include `test_missing_environment_secret`, `test_empty_environment_secret`, `test_environment_secret_is_normalized`, `test_elsevier_key_not_configured`; 7 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.credentials` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. HIGH: credential import transitively loads .env; full-suite guard required. |
| `tests/corpus/access/test_elsevier_api_client.py` | `tests/corpus/access/test_elsevier_api_client.py` | Assertions include `test_normalize_content_type`, `test_parse_content_length`, `test_detect_xml_from_mime_type`, `test_detect_xml_from_prefix`; 11 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.elsevier_api_client` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. HIGH: credential import transitively loads .env; full-suite guard required. |
| `tests/corpus/access/test_elsevier_api.py` | `tests/corpus/access/test_elsevier_api.py` | Assertions include `test_normalize_raw_doi`, `test_normalize_doi_url`, `test_normalize_doi_prefix`, `test_empty_doi_is_rejected`; 8 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.elsevier_api` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_evidence.py` | `tests/corpus/access/test_evidence.py` | Assertions include `test_minimal_evidence_record`, `test_normalize_optional_text`, `test_full_evidence_record`, `test_required_ids_must_not_be_empty`; 5 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.evidence` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_license_policy.py` | `tests/corpus/access/test_license_policy.py` | Assertions include `test_cc_by_permits_license_based_tdm`, `test_cc0_permits_license_based_tdm`, `test_public_domain_permits_license_based_tdm`, `test_cc_by_nc_requires_review`; 16 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.license`<br>`psk_tmd.corpus.access.license_policy`<br>`psk_tmd.corpus.access.models`<br>`psk_tmd.corpus.access.policy` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_license.py` | `tests/corpus/access/test_license.py` | Assertions include `test_normalize_license_token`, `test_creative_commons_wording`, `test_extract_license_version`, `test_normalize_cc_by`; 12 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.license` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_location.py` | `tests/corpus/access/test_location.py` | Assertions include `test_normalize_hostname`, `test_publisher_hostname`, `test_classify_doi`, `test_classify_arxiv`; 10 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.location` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_models.py` | `tests/corpus/access/test_models.py` | Assertions include `test_minimal_access_record`, `test_normalize_doi`, `test_normalize_optional_text`, `test_required_id_must_not_be_empty`; 7 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.models` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_oa_eligibility.py` | `tests/corpus/access/test_oa_eligibility.py` | Assertions include `test_repository_is_preferred_source`, `test_publisher_is_preferred_source`, `test_permitted_verified_pdf_is_automated`, `test_unresolved_tdm_requires_review`; 8 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.combined_policy`<br>`psk_tmd.corpus.access.location`<br>`psk_tmd.corpus.access.oa_eligibility` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_openalex_resolution.py` | `tests/corpus/access/test_openalex_resolution.py` | Assertions include `test_get_evidence_by_type`, `test_get_single_evidence`, `test_duplicate_single_evidence_fails`, `test_normalize_oa_status`; 10 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.evidence`<br>`psk_tmd.corpus.access.models`<br>`psk_tmd.corpus.access.openalex_resolution` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_openalex_runner.py` | `tests/corpus/access/test_openalex_runner.py` | Assertions include `test_all_calls_succeed`, `test_failure_does_not_stop_run`, `test_invalid_start_index`, `test_invalid_delay`; 5 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.evidence`<br>`psk_tmd.corpus.access.models`<br>`psk_tmd.corpus.access.openalex_runner` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. Keep concatenated monkeypatch target strings and fake network callables. |
| `tests/corpus/access/test_openalex.py` | `tests/corpus/access/test_openalex.py` | Assertions include `test_build_openalex_doi_url`, `test_build_openalex_doi_url_with_api_key`, `test_get_open_access`, `test_get_missing_open_access`; 18 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.evidence`<br>`psk_tmd.corpus.access.models`<br>`psk_tmd.corpus.access.openalex` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_policy_evidence.py` | `tests/corpus/access/test_policy_evidence.py` | Assertions include `test_minimal_policy_evidence`, `test_provider_key_is_normalized`, `test_optional_text_is_normalized`, `test_different_policy_scopes_are_distinct`; 7 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.policy_evidence` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_policy.py` | `tests/corpus/access/test_policy.py` | Assertions include `test_minimal_policy_assessment`, `test_full_policy_assessment`, `test_tdm_and_ai_status_are_independent`, `test_policy_can_be_unclear`; 7 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.models`<br>`psk_tmd.corpus.access.policy` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_provider.py` | `tests/corpus/access/test_provider.py` | Assertions include `test_match_elsevier_name`, `test_match_springer_nature_name`, `test_match_mdpi_name_variants`, `test_match_wiley_name`; 17 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.provider` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_resolution.py` | `tests/corpus/access/test_resolution.py` | Assertions include `test_minimal_resolution_result`, `test_build_resolution_with_evidence`, `test_access_id_linkage_must_match`, `test_candidate_id_linkage_must_match`; 8 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.evidence`<br>`psk_tmd.corpus.access.models`<br>`psk_tmd.corpus.access.resolution` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_route_proposal.py` | `tests/corpus/access/test_route_proposal.py` | Assertions include `test_repository_proposes_oa_repository`, `test_publisher_proposes_publisher_download`, `test_doi_proposes_none`, `test_other_proposes_none`; 6 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.location`<br>`psk_tmd.corpus.access.models`<br>`psk_tmd.corpus.access.route_proposal` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_route_refinement.py` | `tests/corpus/access/test_route_refinement.py` | Assertions include `test_requested_url_is_stable_source`, `test_final_url_is_fallback`, `test_elsevier_none_becomes_official_api`, `test_elsevier_publisher_download_becomes_api`; 9 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.models`<br>`psk_tmd.corpus.access.route_refinement` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/access/test_url_verification.py` | `tests/corpus/access/test_url_verification.py` | Assertions include `test_normalize_content_type`, `test_parse_content_length`, `test_detect_pdf_from_content_type`, `test_detect_pdf_from_magic_bytes`; 13 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.url_verification` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. Keep concatenated monkeypatch target strings and fake network callables. |
| `tests/corpus/access/test_verified_resolution.py` | `tests/corpus/access/test_verified_resolution.py` | Assertions include `test_verified_pdf_becomes_available`, `test_html_remains_review`, `test_http_failure_remains_review`, `test_doi_redirect_can_resolve_publisher_route`; 5 top-level test functions (not parametrized case count). | `psk_tmd.corpus.access.location`<br>`psk_tmd.corpus.access.models`<br>`psk_tmd.corpus.access.route_proposal`<br>`psk_tmd.corpus.access.url_verification`<br>`psk_tmd.corpus.access.verified_resolution` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/acquisition/__init__.py` | `tests/corpus/acquisition/__init__.py` | Empty test package initializer; no tests/exports. | None observed | Keep file. No relocated imports observed. No test wrappers/duplicates. | Keep package boundary empty. |
| `tests/corpus/discovery/__init__.py` | `tests/corpus/discovery/__init__.py` | Empty test package initializer; no tests/exports. | None observed | Keep file. No relocated imports observed. No test wrappers/duplicates. | Keep package boundary empty. |
| `tests/corpus/discovery/test_association.py` | `tests/corpus/discovery/test_association.py` | Assertions include `test_target_pair_in_title`, `test_materials_only_in_abstract`, `test_only_tmd_in_title`, `test_pass_with_title_pair_remains_pass`; 7 top-level test functions (not parametrized case count). | `psk_tmd.corpus.discovery.association`<br>`psk_tmd.corpus.discovery.models`<br>`psk_tmd.corpus.discovery.screening` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/discovery/test_candidates.py` | `tests/corpus/discovery/test_candidates.py` | Assertions include `test_group_same_doi`, `test_build_source_ranks_uses_best_rank`, `test_build_discovery_candidate`, `test_empty_candidate_fails`; 7 top-level test functions (not parametrized case count). | `psk_tmd.corpus.discovery.candidates`<br>`psk_tmd.corpus.discovery.models`<br>`psk_tmd.corpus.discovery.runner` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/discovery/test_crossref.py` | `tests/corpus/discovery/test_crossref.py` | Assertions include `test_clean_crossref_abstract`, `test_format_crossref_author`, `test_get_crossref_authors`, `test_get_crossref_year`; 11 top-level test functions (not parametrized case count). | `psk_tmd.corpus.discovery.crossref` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/discovery/test_deduplication.py` | `tests/corpus/discovery/test_deduplication.py` | Assertions include `test_normalize_title_key`, `test_group_key_prefers_doi`, `test_group_key_uses_title_without_doi`, `test_select_year_uses_earliest`; 8 top-level test functions (not parametrized case count). | `psk_tmd.corpus.discovery.deduplication`<br>`psk_tmd.corpus.discovery.models` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/discovery/test_execution_plan.py` | `tests/corpus/discovery/test_execution_plan.py` | Assertions include `test_generic_pilot_query_included`, `test_seed_pilot_query_included`, `test_non_pilot_tmd_excluded`, `test_non_pilot_photo_term_excluded`; 10 top-level test functions (not parametrized case count). | `psk_tmd.corpus.discovery.execution_plan`<br>`psk_tmd.corpus.discovery.query_strategy` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/discovery/test_material_signals.py` | `tests/corpus/discovery/test_material_signals.py` | Assertions include `test_normalize_material_text`, `test_detect_known_perovskite_and_tmd`, `test_detect_generic_perovskite_term`, `test_detect_unicode_subscripts`; 11 top-level test functions (not parametrized case count). | `psk_tmd.corpus.discovery.material_signals` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/discovery/test_models.py` | `tests/corpus/discovery/test_models.py` | Assertions include `test_normalize_optional_text`, `test_normalize_doi`, `test_minimal_discovery_record`, `test_complete_discovery_record`; 7 top-level test functions (not parametrized case count). | `psk_tmd.corpus.discovery.models` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/discovery/test_openalex.py` | `tests/corpus/discovery/test_openalex.py` | Assertions include `test_reconstruct_openalex_abstract`, `test_get_openalex_authors`, `test_get_openalex_journal`, `test_get_openalex_oa_status`; 10 top-level test functions (not parametrized case count). | `psk_tmd.corpus.discovery.openalex` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/discovery/test_query_strategy.py` | `tests/corpus/discovery/test_query_strategy.py` | Assertions include `test_normalize_query_text`, `test_build_query_text`, `test_empty_query_term_fails`, `test_build_query_family`; 13 top-level test functions (not parametrized case count). | `psk_tmd.corpus.discovery.query_strategy` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/discovery/test_runner.py` | `tests/corpus/discovery/test_runner.py` | Assertions include `test_build_discovery_hits`, `test_run_discovery_plan`, `test_failed_call_does_not_stop_run`, `test_unknown_source_counts_as_failure`; 6 top-level test functions (not parametrized case count). | `psk_tmd.corpus.discovery.execution_plan`<br>`psk_tmd.corpus.discovery.models`<br>`psk_tmd.corpus.discovery.runner` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. Injected fake source_fetchers, delay=0 in successful runner tests; never use defaults for a smoke run. |
| `tests/corpus/discovery/test_screening.py` | `tests/corpus/discovery/test_screening.py` | Assertions include `test_normalize_screening_text`, `test_build_screening_text_uses_title_and_abstract`, `test_build_material_text_preserves_formula_case`, `test_find_matched_terms`; 19 top-level test functions (not parametrized case count). | `psk_tmd.corpus.discovery.models`<br>`psk_tmd.corpus.discovery.screening` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |
| `tests/corpus/discovery/test_selection.py` | `tests/corpus/discovery/test_selection.py` | Assertions include `test_select_discovery_candidates`, `test_actionable_is_pass_plus_review`, `test_empty_input`; 3 top-level test functions (not parametrized case count). | `psk_tmd.corpus.discovery.candidates`<br>`psk_tmd.corpus.discovery.models`<br>`psk_tmd.corpus.discovery.screening`<br>`psk_tmd.corpus.discovery.selection` | Keep file. No relocated imports observed. No test wrappers/duplicates. | Path retained; preserve collection/import identity. |

## Proposed new initializers and optional compatibility locations

Required additional empty source/test package initializers (except possible explicit compatibility exports in source extraction initializer):

- `src/psk_tmd/corpus/documents/__init__.py`
- `tests/corpus/documents/__init__.py`
- `src/psk_tmd/corpus/extraction/__init__.py`
- `tests/corpus/extraction/__init__.py`
- `src/psk_tmd/corpus/labels/__init__.py`
- `tests/corpus/labels/__init__.py`
- `src/psk_tmd/corpus/electronic/__init__.py`
- `tests/corpus/electronic/__init__.py`

Optional wrappers, subject to approval; all canonical consumers should still migrate:

| Legacy path | Canonical target | Decision |
|---|---|---|
| `src/psk_tmd/corpus/band_calculation.py` | `src/psk_tmd/corpus/electronic/band_calculation.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/band_candidates.py` | `src/psk_tmd/corpus/electronic/band_candidates.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/band_claim_context.py` | `src/psk_tmd/corpus/electronic/band_claim_context.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/band_claims.py` | `src/psk_tmd/corpus/electronic/band_claims.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/band_material_assignment.py` | `src/psk_tmd/corpus/electronic/band_material_assignment.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/band_reference.py` | `src/psk_tmd/corpus/electronic/band_reference.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/band_structured_extraction.py` | `src/psk_tmd/corpus/electronic/band_structured_extraction.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/cardenas_reference.py` | `src/psk_tmd/corpus/electronic/cardenas_reference.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/compound_electronegativity.py` | `src/psk_tmd/corpus/electronic/compound_electronegativity.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/consistency.py` | `src/psk_tmd/corpus/extraction/consistency.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/context.py` | `src/psk_tmd/corpus/extraction/context.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/document.py` | `src/psk_tmd/corpus/documents/document.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/electronegativity_qc.py` | `src/psk_tmd/corpus/electronic/electronegativity_qc.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/electronegativity.py` | `src/psk_tmd/corpus/electronic/electronegativity.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/extraction.py` | `src/psk_tmd/corpus/extraction/mechanism.py` | No same-name file wrapper. Optional exports belong in `src/psk_tmd/corpus/extraction/__init__.py`. |
| `src/psk_tmd/corpus/material_band_calculation.py` | `src/psk_tmd/corpus/electronic/material_band_calculation.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/material_band_record_builder.py` | `src/psk_tmd/corpus/electronic/material_band_record_builder.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/mechanism_aggregation.py` | `src/psk_tmd/corpus/labels/mechanism_aggregation.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/mechanism_postprocess.py` | `src/psk_tmd/corpus/extraction/mechanism_postprocess.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/pair_band_alignment.py` | `src/psk_tmd/corpus/electronic/pair_band_alignment.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/pair_extraction.py` | `src/psk_tmd/corpus/extraction/pair_extraction.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/pair_label_review.py` | `src/psk_tmd/corpus/labels/pair_label_review.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/passages.py` | `src/psk_tmd/corpus/extraction/passages.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/pdf_text.py` | `src/psk_tmd/corpus/documents/pdf_text.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/sections.py` | `src/psk_tmd/corpus/documents/sections.py` | Optional explicit object re-export wrapper; not a second implementation. |
| `src/psk_tmd/corpus/xml_text.py` | `src/psk_tmd/corpus/documents/xml_text.py` | Optional explicit object re-export wrapper; not a second implementation. |

## Ordered bounded units

Execute only after separate approval. Each unit also updates every incoming caller listed in the map, including unmoved source/tests and affected scripts. Move counts exclude import-only edits, initializers and optional wrappers.

### U1: Documents — 4 source / 3 test moves

Create documents source/test initializers; update all direct consumers even where the consumer itself is not yet moved. PDF tests create a synthetic local PDF in tmp_path; no raw article acquisition.

Source files:

- `src/psk_tmd/corpus/document.py` → `src/psk_tmd/corpus/documents/document.py`
- `src/psk_tmd/corpus/pdf_text.py` → `src/psk_tmd/corpus/documents/pdf_text.py`
- `src/psk_tmd/corpus/sections.py` → `src/psk_tmd/corpus/documents/sections.py`
- `src/psk_tmd/corpus/xml_text.py` → `src/psk_tmd/corpus/documents/xml_text.py`

Targeted validation after this unit (not executed):

```powershell
python -m pytest -q tests/corpus/documents tests/corpus/test_context.py tests/corpus/test_passages.py tests/corpus/test_mechanism_postprocess.py
```

### U2: Extraction package conversion — 6 source / 6 test moves

Approve the extraction.py -> extraction/mechanism.py conversion and compatibility-export policy first. Move all six modules as one connected unit; update builders and script consumers atomically. Rename test_extraction to test_mechanism; do not split implementations.

Source files:

- `src/psk_tmd/corpus/consistency.py` → `src/psk_tmd/corpus/extraction/consistency.py`
- `src/psk_tmd/corpus/context.py` → `src/psk_tmd/corpus/extraction/context.py`
- `src/psk_tmd/corpus/extraction.py` → `src/psk_tmd/corpus/extraction/mechanism.py`
- `src/psk_tmd/corpus/mechanism_postprocess.py` → `src/psk_tmd/corpus/extraction/mechanism_postprocess.py`
- `src/psk_tmd/corpus/pair_extraction.py` → `src/psk_tmd/corpus/extraction/pair_extraction.py`
- `src/psk_tmd/corpus/passages.py` → `src/psk_tmd/corpus/extraction/passages.py`

Targeted validation after this unit (not executed):

```powershell
python -m pytest -q tests/corpus/extraction tests/corpus/test_builders.py
```

### U3: Pair aggregation — 1 source / 1 test moves

Create labels source/test initializers; preserve assessment provenance/UNKNOWN/None/disagreement behavior. Update builders and the two aggregation script consumers.

Source files:

- `src/psk_tmd/corpus/mechanism_aggregation.py` → `src/psk_tmd/corpus/labels/mechanism_aggregation.py`

Targeted validation after this unit (not executed):

```powershell
python -m pytest -q tests/corpus/labels/test_mechanism_aggregation.py tests/corpus/test_builders.py
```

### U4: Pair review module — 1 source / 2 test moves

HOLD until disagreement/pilot authority questions are reviewed. Structural relocation only, preserving all four pilot IDs and current outcomes; any behavioral repair is a separate task.

Source files:

- `src/psk_tmd/corpus/pair_label_review.py` → `src/psk_tmd/corpus/labels/pair_label_review.py`

Targeted validation after this unit (not executed):

```powershell
python -m pytest -q tests/corpus/labels/test_pair_label_review.py tests/corpus/labels/test_pilot_pair_label_review.py
```

### U5: Electronic calculation/reference primitives — 6 source / 8 test moves

Create electronic source/test initializers. Keep embedded reference data, numerical constants and explicit primary/fallback behavior unchanged; update material_band_calculation imports while its file is still flat.

Source files:

- `src/psk_tmd/corpus/band_calculation.py` → `src/psk_tmd/corpus/electronic/band_calculation.py`
- `src/psk_tmd/corpus/band_reference.py` → `src/psk_tmd/corpus/electronic/band_reference.py`
- `src/psk_tmd/corpus/cardenas_reference.py` → `src/psk_tmd/corpus/electronic/cardenas_reference.py`
- `src/psk_tmd/corpus/compound_electronegativity.py` → `src/psk_tmd/corpus/electronic/compound_electronegativity.py`
- `src/psk_tmd/corpus/electronegativity_qc.py` → `src/psk_tmd/corpus/electronic/electronegativity_qc.py`
- `src/psk_tmd/corpus/electronegativity.py` → `src/psk_tmd/corpus/electronic/electronegativity.py`

Targeted validation after this unit (not executed):

```powershell
python -m pytest -q tests/corpus/electronic/test_band_calculation.py tests/corpus/electronic/test_band_reference.py tests/corpus/electronic/test_cardenas_reference.py tests/corpus/electronic/test_electronegativity.py tests/corpus/electronic/test_compound_electronegativity.py tests/corpus/electronic/test_compound_electronegativity_real.py tests/corpus/electronic/test_electronegativity_qc.py tests/corpus/electronic/test_pubchem_reference_build.py tests/corpus/test_material_band_calculation.py
```

### U6: Electronic evidence extraction and record construction — 6 source / 6 test moves

Preserve complete formula identities, source offsets/text, ambiguity handling, pattern order and error behavior. Update affected band-builder/preview script imports without executing them.

Source files:

- `src/psk_tmd/corpus/band_candidates.py` → `src/psk_tmd/corpus/electronic/band_candidates.py`
- `src/psk_tmd/corpus/band_claim_context.py` → `src/psk_tmd/corpus/electronic/band_claim_context.py`
- `src/psk_tmd/corpus/band_claims.py` → `src/psk_tmd/corpus/electronic/band_claims.py`
- `src/psk_tmd/corpus/band_material_assignment.py` → `src/psk_tmd/corpus/electronic/band_material_assignment.py`
- `src/psk_tmd/corpus/band_structured_extraction.py` → `src/psk_tmd/corpus/electronic/band_structured_extraction.py`
- `src/psk_tmd/corpus/material_band_record_builder.py` → `src/psk_tmd/corpus/electronic/material_band_record_builder.py`

Targeted validation after this unit (not executed):

```powershell
python -m pytest -q tests/corpus/electronic/test_band_candidates.py tests/corpus/electronic/test_band_claim_context.py tests/corpus/electronic/test_band_claims.py tests/corpus/electronic/test_band_material_assignment.py tests/corpus/electronic/test_band_structured_extraction.py tests/corpus/electronic/test_material_band_record_builder.py
```

### U7: Electronic material/pair calculation orchestration — 2 source / 2 test moves

Preserve current-work gating, non-mutating model_copy behavior, sign/role eligibility and record links. Update standardization/alignment scripts only at import sites; no output regeneration.

Source files:

- `src/psk_tmd/corpus/material_band_calculation.py` → `src/psk_tmd/corpus/electronic/material_band_calculation.py`
- `src/psk_tmd/corpus/pair_band_alignment.py` → `src/psk_tmd/corpus/electronic/pair_band_alignment.py`

Targeted validation after this unit (not executed):

```powershell
python -m pytest -q tests/corpus/electronic/test_material_band_calculation.py tests/corpus/electronic/test_pair_band_alignment.py
```

## Ordered migration protocol and exact validation commands

All commands below are PROPOSED and NOT RUN in this audit. Use the researcher-selected Python interpreter from repository root. The installed version/dependencies are not established by static declarations. No dependency installation is included.

Before U1, approve the complete map, compatibility policy, pending scientific questions and a clean human-managed checkpoint. Record HEAD/status and the same guarded collection/full-suite baseline. For each unit: one approved logical move, update all incoming/outgoing imports and affected scripts in that unit, run the targeted checks below, inspect diff and stop for review. Do not silently perform U1–U7 as one authorization. Where review criteria call for a full suite, run it once at the appropriate end of that approved unit; do not repeat it without a new change or unresolved failure.

Configuration/shared-contract checks before and after the approved series:

```powershell
Set-Location -LiteralPath 'D:\PhD\Implement\psk-tmd-ml'
Get-Location
git branch --show-current
git rev-parse HEAD
git status --short --branch --untracked-files=all
python --version
python -m pytest -q tests/common tests/corpus/test_builders.py tests/corpus/test_storage.py
```

The shared-contract command uses paths deliberately retained by the proposal. Targeted commands in the unit list use the tree at that point in the stated order. They create pytest/cache/tmp artifacts when eventually authorized; they are not AUDIT commands.

### Full-suite and collection guard

Do not use unguarded `python -m pytest` while .env remains private. The following proposed in-memory harness prevents the observed import-time dotenv read and blocks the urllib.request.urlopen path used by current HTTP clients. It changes test-environment setup only; run the identical harness on the baseline and migrated tree. It is not proof against an unknown future network library or plugin. PYTEST_DISABLE_PLUGIN_AUTOLOAD avoids unreviewed installed plugins; current tests do not register additional plugins in the inspected files. Preserve any pre-existing environment setting afterward.

```powershell
$refactorPriorPluginSetting = $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD
try {
    $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD = '1'
    $refactorCollectionCheck = @'
import dotenv
import urllib.request

def prohibit_network(*args, **kwargs):
    raise RuntimeError("Live network disabled for refactor validation")

dotenv.load_dotenv = lambda *args, **kwargs: False
urllib.request.urlopen = prohibit_network

import pytest
raise SystemExit(pytest.main(["--collect-only", "-q"]))
'@
    $refactorCollectionCheck | python -
    $refactorCollectionExit = $LASTEXITCODE
    Write-Output "collection_exit=$refactorCollectionExit"
} finally {
    $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD = $refactorPriorPluginSetting
}
```

Full suite, once approved after successful collection:

```powershell
$refactorPriorPluginSetting = $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD
try {
    $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD = '1'
    $refactorFullCheck = @'
import dotenv
import urllib.request

def prohibit_network(*args, **kwargs):
    raise RuntimeError("Live network disabled for refactor validation")

dotenv.load_dotenv = lambda *args, **kwargs: False
urllib.request.urlopen = prohibit_network

import pytest
raise SystemExit(pytest.main(["-q"]))
'@
    $refactorFullCheck | python -
    $refactorFullExit = $LASTEXITCODE
    Write-Output "suite_exit=$refactorFullExit"
} finally {
    $env:PYTEST_DISABLE_PLUGIN_AUTOLOAD = $refactorPriorPluginSetting
}
```

Do not log environment contents, request headers or full article text. Record actual test counts, failures, exception messages and exit codes. A missing dependency, environment-sensitive failure or a guard-triggered network attempt is a real failure to report, not permission to install, fetch or unmask secrets. This harness is proposed, unexecuted; test-environment acceptance remains a human decision. Targeted commands can use the same harness by replacing the pytest argument list if the reviewer wants identical plugin/network isolation for every check.

Other review checks, after an approved move:

```powershell
git diff --check
git diff --stat
git diff --name-status
git status --short --branch --untracked-files=all
```

No smoke invocation of a project script is approved here; even --help can import modules. Later static compile/import checks should avoid accidentally executing main blocks, reading .env or regenerating outputs.

## Detecting unresolved old paths

Use the exact old-module list generated below, with a boundary that does not match canonical extraction.mechanism. Search both import syntax and string/path references; inspect concatenated strings separately. Compare results against a human-approved allowlist of compatibility wrappers/tests and historical documentation. A wrapper resolving an old import is not sufficient: internal source/test/script consumers must migrate to canonical paths. Do not blanket-exclude tests or scripts to obtain zero matches.

Negative results in this audit apply only to the current scoped files, not notebooks, external callers or serialized external objects. After each unit, search only that unit's old modules; after all units, use the complete list below. For rg: exit 0 means matches, 1 means no matches, >1 means search failure. Preserve unexpected matches and failures for review.

Also compare the before/after module dependency graph and package initialization order. Check that expected test node-ID changes correspond exactly to moved paths/package names; no lost cases, changed skip conditions or new duplicate-module collection errors. Static references and successful imports do not establish scientific equivalence; shared-contract and domain tests remain necessary.

## Human-review decisions required before implementation

1. Approve or revise the four package boundaries and the 26-source/28-test map, including keeping builders/storage flat and retaining every existing access/discovery/acquisition path.
2. Approve extraction.py becoming extraction/mechanism.py in one atomic unit. Should old from-imports be supported by extraction/__init__.py, and which public names must remain?
3. Choose explicit compatibility wrappers for the other 25 old module paths or accept a deliberate import break. Identify any external notebooks, users or Python-serialized objects; those were outside scope and remain unknown.
4. Resolve/record the disagreement-flag, single-assessment builder and fixed pilot-review authority questions. A structural unit must not silently repair or endorse these behaviors.
5. Approve the guarded offline test environment and interpreter; determine whether baseline failures predate moves. No tests have been executed, so no passing baseline is claimed.
6. Decide which bounded unit to authorize after independent review. This report does not authorize execution, commits, deletions, data migration, live acquisition or Stage 3.

## Audit limitations and completion

The source/test maps are exhaustive for the 79/77 current Python files, including unmoved files. Responsibility analysis is based on declarations, dependency traces and targeted body review. Runtime import behavior, installed versions, actual collected-case counts, historical scientific approval and unknown external consumers remain unverified. No policy claims were refreshed online. Frozen data were not read or regenerated.

Only docs/codex/refactor_audit/02_source_test_dependencies.md is created by this stage. Stage 1 is preserved. No code, test, script, configuration or data file was edited. No refactoring or Stage 3 work was performed. Stop for human and independent scientific review.

## Exact old-import search command for the full proposed map

```powershell
$refactorOldNames = @(
    'band_calculation',
    'band_candidates',
    'band_claim_context',
    'band_claims',
    'band_material_assignment',
    'band_reference',
    'band_structured_extraction',
    'cardenas_reference',
    'compound_electronegativity',
    'consistency',
    'context',
    'document',
    'electronegativity_qc',
    'electronegativity',
    'extraction',
    'material_band_calculation',
    'material_band_record_builder',
    'mechanism_aggregation',
    'mechanism_postprocess',
    'pair_band_alignment',
    'pair_extraction',
    'pair_label_review',
    'passages',
    'pdf_text',
    'sections',
    'xml_text'
)
$refactorOldPattern = 'psk_tmd\.corpus\.(' + ($refactorOldNames -join '|') + ')(?![A-Za-z0-9_.])'
rg -n --glob '*.py' -- $refactorOldPattern src/psk_tmd tests scripts
rg -n -U --glob '*.py' 'from\s+psk_tmd\.corpus\s+import\s*(\([^)]*\)|[^\r\n]+)' src/psk_tmd tests scripts
rg -n --glob '*.py' 'importlib|__import__|runpy|sys\.path|sys\.modules|monkeypatch|mock|patch\(|__all__|__file__|psk_tmd[/\\]corpus|tests[/\\]corpus' src/psk_tmd tests scripts
```

The first search intentionally also finds old import strings in compatibility checks. The second catches from-package imports; the third finds dynamic, split-string and path sites for manual inspection. These are necessary checks rather than a proof that arbitrary constructed strings cannot exist.

## Complete static import ledger

All 79 source and 77 test entries are included, even empty ones. Only the 16 affected scripts are listed. Each line number is the start of an import statement in the current file; whitespace is normalized to fit one line. Source maps link incoming imports to these exact statements. Third-party imports are included to expose collection dependencies. No imports were executed.

### `src/psk_tmd/__init__.py`

No import statements found; initializer is empty where applicable.

### `src/psk_tmd/common/__init__.py`

No import statements found; initializer is empty where applicable.

### `src/psk_tmd/common/config.py`

- Line 1: `from pathlib import Path`

### `src/psk_tmd/common/constants.py`

- Line 1: `from enum import Enum`

### `src/psk_tmd/common/exceptions.py`

No import statements found; initializer is empty where applicable.

### `src/psk_tmd/common/identifiers.py`

- Line 1: `from enum import Enum`

### `src/psk_tmd/common/logging_utils.py`

- Line 1: `import logging`
- Line 3: `from pathlib import Path`

### `src/psk_tmd/common/models.py`

- Line 1: `from datetime import date`
- Line 3: `from pydantic import ( BaseModel, Field, model_validator, )`
- Line 9: `from psk_tmd.common.constants import ( AccessType, CharacterizationRole, ChargeTransferClass, DisagreementStatus, DisagreementType, EvidenceContextType, EvidenceStrength, EvidenceSupport, EvidenceType, ExtractorType, FractionBasis, LabelStatus, ManualReviewStatus, MechanismLabel, PaperSectionRole, PhotocatalyticApplication, ProvenanceOperation, SynthesisTopology, BandClaimContext, BandGapType, BandReferenceScale, ElectronegativityValueStatus, MaterialType, )`

### `src/psk_tmd/common/text_utils.py`

- Line 1: `import re`

### `src/psk_tmd/corpus/__init__.py`

No import statements found; initializer is empty where applicable.

### `src/psk_tmd/corpus/band_calculation.py`

No import statements found; initializer is empty where applicable.

### `src/psk_tmd/corpus/band_candidates.py`

- Line 1: `import re`
- Line 3: `from dataclasses import dataclass`
- Line 4: `from enum import Enum`

### `src/psk_tmd/corpus/band_claim_context.py`

- Line 1: `import re`
- Line 3: `from psk_tmd.common.constants import ( BandClaimContext, )`

### `src/psk_tmd/corpus/band_claims.py`

- Line 1: `import re`
- Line 3: `from dataclasses import dataclass`
- Line 5: `from psk_tmd.common.constants import ( BandClaimContext, BandGapType, BandReferenceScale, )`
- Line 10: `from psk_tmd.corpus.band_candidates import ( BandPropertyCandidate, BandPropertyType, extract_band_gap_type_candidates, extract_band_property_candidates, extract_reference_scale_candidates, )`
- Line 17: `from psk_tmd.corpus.band_claim_context import ( classify_band_claim_context, )`

### `src/psk_tmd/corpus/band_material_assignment.py`

- Line 1: `import re`
- Line 3: `from dataclasses import dataclass`
- Line 5: `from psk_tmd.common.constants import ( MaterialType, )`
- Line 8: `from psk_tmd.common.models import ( PairRecord, )`
- Line 11: `from psk_tmd.corpus.band_claims import ( BandClaimCandidate, )`

### `src/psk_tmd/corpus/band_reference.py`

- Line 1: `from psk_tmd.common.constants import ( BandReferenceScale, )`

### `src/psk_tmd/corpus/band_structured_extraction.py`

- Line 1: `import re`
- Line 3: `from dataclasses import dataclass`
- Line 5: `from psk_tmd.common.constants import ( BandClaimContext, BandGapType, BandReferenceScale, MaterialType, )`
- Line 11: `from psk_tmd.common.models import ( PairRecord, )`
- Line 14: `from psk_tmd.corpus.band_candidates import ( BandPropertyType, )`
- Line 17: `from psk_tmd.corpus.band_claim_context import ( classify_band_claim_context, )`
- Line 20: `from psk_tmd.corpus.band_material_assignment import ( formula_occurs_in_text, )`

### `src/psk_tmd/corpus/builders.py`

- Line 1: `from pydantic import BaseModel, Field`
- Line 3: `from psk_tmd.common.constants import ( EvidenceStrength, EvidenceSupport, EvidenceType, LabelStatus, ManualReviewStatus, MechanismLabel, )`
- Line 11: `from psk_tmd.corpus.extraction import ( MechanismEvidenceCandidate, MechanismExtractionResult, )`
- Line 15: `from psk_tmd.common.models import ( MechanismAssessment, MechanismEvidence, PairMechanismLabel, PairRecord, )`
- Line 21: `from psk_tmd.corpus.pair_extraction import PairExtractionResult`
- Line 22: `from psk_tmd.corpus.mechanism_aggregation import PairMechanismAggregationResult`

### `src/psk_tmd/corpus/cardenas_reference.py`

- Line 1: `from psk_tmd.common.constants import ( ElectronegativityValueStatus, )`
- Line 4: `from psk_tmd.common.models import ( ElementElectronegativityRecord, )`

### `src/psk_tmd/corpus/compound_electronegativity.py`

- Line 1: `import math`
- Line 3: `from psk_tmd.common.models import ( ElementElectronegativityRecord, )`

### `src/psk_tmd/corpus/consistency.py`

- Line 1: `import re`
- Line 2: `from enum import Enum`
- Line 4: `from pydantic import BaseModel, Field`
- Line 6: `from psk_tmd.common.constants import ( MechanismLabel, )`
- Line 9: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`

### `src/psk_tmd/corpus/context.py`

- Line 1: `from pydantic import BaseModel, Field`
- Line 3: `from psk_tmd.common.constants import ( PaperSectionRole, )`
- Line 6: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 9: `from psk_tmd.corpus.document import ( DocumentTextResult, )`
- Line 12: `from psk_tmd.corpus.sections import ( SectionedTextBlock, assign_pdf_block_sections, )`

### `src/psk_tmd/corpus/document.py`

- Line 1: `from typing import Literal`
- Line 3: `from pydantic import BaseModel, Field`

### `src/psk_tmd/corpus/electronegativity_qc.py`

- Line 1: `import json`
- Line 3: `from dataclasses import dataclass`
- Line 4: `from pathlib import Path`
- Line 6: `from psk_tmd.common.models import ( ElementElectronegativityRecord, )`
- Line 9: `from psk_tmd.corpus.electronegativity import ( build_element_electronegativity_lookup, )`

### `src/psk_tmd/corpus/electronegativity.py`

- Line 1: `from typing import Any`
- Line 3: `from psk_tmd.common.constants import ( ElectronegativityValueStatus, )`
- Line 6: `from psk_tmd.common.models import ( ElementElectronegativityRecord, )`

### `src/psk_tmd/corpus/extraction.py`

- Line 1: `import re`
- Line 3: `from pydantic import BaseModel, Field`
- Line 5: `from psk_tmd.common.constants import ( CharacterizationRole, ChargeTransferClass, EvidenceContextType, MechanismLabel, PaperSectionRole, )`
- Line 12: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 15: `from psk_tmd.corpus.passages import ( PassageCategory, RelevantPassage, )`

### `src/psk_tmd/corpus/material_band_calculation.py`

- Line 1: `from psk_tmd.common.constants import ( BandClaimContext, )`
- Line 4: `from psk_tmd.common.models import ( ElementElectronegativityRecord, MaterialBandRecord, )`
- Line 8: `from psk_tmd.corpus.band_calculation import ( calculate_standard_band_edges, )`
- Line 11: `from psk_tmd.corpus.compound_electronegativity import ( calculate_compound_absolute_electronegativity, )`

### `src/psk_tmd/corpus/material_band_record_builder.py`

- Line 1: `from collections.abc import Iterable`
- Line 3: `from psk_tmd.common.constants import ( BandClaimContext, BandGapType, BandReferenceScale, ManualReviewStatus, MaterialType, )`
- Line 10: `from psk_tmd.common.models import ( MaterialBandRecord, PairRecord, )`
- Line 14: `from psk_tmd.corpus.band_candidates import ( BandPropertyType, )`
- Line 17: `from psk_tmd.corpus.band_structured_extraction import ( StructuredBandValue, )`

### `src/psk_tmd/corpus/mechanism_aggregation.py`

- Line 1: `from pydantic import BaseModel, Field`
- Line 3: `from psk_tmd.common.constants import ( ChargeTransferClass, MechanismLabel, )`
- Line 7: `from psk_tmd.common.models import ( ExperimentalSample, MechanismAssessment, )`

### `src/psk_tmd/corpus/mechanism_postprocess.py`

- Line 1: `import re`
- Line 3: `from pydantic import BaseModel`
- Line 5: `from psk_tmd.common.constants import ( PaperSectionRole, )`
- Line 8: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 11: `from psk_tmd.corpus.consistency import ( MechanismConsistencyResult, check_mechanism_consistency, )`
- Line 15: `from psk_tmd.corpus.context import ( build_evidence_context_window, )`
- Line 18: `from psk_tmd.corpus.document import ( DocumentTextResult, )`
- Line 21: `from psk_tmd.corpus.extraction import ( MechanismEvidenceCandidate, MechanismExtractionResult, )`
- Line 25: `from psk_tmd.corpus.sections import ( SectionedTextBlock, assign_pdf_block_sections, )`

### `src/psk_tmd/corpus/pair_band_alignment.py`

- Line 1: `from psk_tmd.common.constants import ( ChargeTransferClass, )`
- Line 4: `from psk_tmd.common.models import ( MaterialBandRecord, PairBandAlignmentRecord, )`

### `src/psk_tmd/corpus/pair_extraction.py`

- Line 1: `import re`
- Line 3: `from pydantic import BaseModel, Field`
- Line 5: `from psk_tmd.common.constants import ( PaperSectionRole, )`
- Line 8: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 11: `from psk_tmd.corpus.passages import ( RelevantPassage, )`

### `src/psk_tmd/corpus/pair_label_review.py`

- Line 1: `from psk_tmd.common.constants import ( ChargeTransferClass, LabelStatus, ManualReviewStatus, MechanismLabel, )`
- Line 7: `from psk_tmd.common.models import ( PairMechanismLabel, )`

### `src/psk_tmd/corpus/passages.py`

- Line 1: `import re`
- Line 3: `from enum import Enum`
- Line 5: `from pydantic import BaseModel, Field`
- Line 7: `from psk_tmd.common.constants import ( PaperSectionRole, )`
- Line 10: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 13: `from psk_tmd.corpus.document import ( DocumentTextResult, )`
- Line 16: `from psk_tmd.corpus.sections import ( assign_pdf_block_sections, classify_xml_section, )`

### `src/psk_tmd/corpus/pdf_text.py`

- Line 1: `from pathlib import Path`
- Line 3: `import pymupdf`
- Line 5: `from psk_tmd.common.text_utils import normalize_whitespace`
- Line 6: `from psk_tmd.corpus.document import ( DocumentBlock, DocumentPage, DocumentTextResult, )`

### `src/psk_tmd/corpus/sections.py`

- Line 1: `import re`
- Line 3: `from pydantic import BaseModel, Field`
- Line 5: `from psk_tmd.common.constants import ( PaperSectionRole, )`
- Line 8: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 11: `from psk_tmd.corpus.document import ( DocumentTextResult, )`

### `src/psk_tmd/corpus/storage.py`

- Line 1: `import json`
- Line 3: `from pathlib import Path`
- Line 4: `from typing import TypeVar`
- Line 6: `from pydantic import BaseModel`
- Line 8: `from psk_tmd.common.models import ( DisagreementRecord, ExperimentalSample, ExtractionRecord, MechanismAssessment, MechanismEvidence, PaperRecord, PhotocatalyticTest, SampleSeries, SynthesisRecord, )`

### `src/psk_tmd/corpus/xml_text.py`

- Line 1: `from pathlib import Path`
- Line 2: `from xml.etree import ElementTree`
- Line 4: `from psk_tmd.common.text_utils import normalize_whitespace`
- Line 5: `from psk_tmd.corpus.document import ( DocumentSection, DocumentTextResult, )`

### `src/psk_tmd/corpus/access/__init__.py`

No import statements found; initializer is empty where applicable.

### `src/psk_tmd/corpus/access/acquisition_blockers.py`

- Line 1: `from enum import ( Enum, )`
- Line 5: `from pydantic import ( BaseModel, field_validator, )`
- Line 10: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 13: `from psk_tmd.corpus.access.combined_policy import ( CombinedPolicyResolution, CombinedPolicyStatus, )`
- Line 17: `from psk_tmd.corpus.access.models import ( AcquisitionRoute, TDMStatus, )`

### `src/psk_tmd/corpus/access/acquisition_decision.py`

- Line 1: `from enum import ( Enum, )`
- Line 5: `from pydantic import ( BaseModel, field_validator, )`
- Line 10: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 13: `from psk_tmd.corpus.access.combined_policy import ( CombinedPolicyResolution, CombinedPolicyStatus, )`
- Line 17: `from psk_tmd.corpus.access.models import ( AcquisitionRoute, TDMStatus, )`

### `src/psk_tmd/corpus/access/builders.py`

- Line 1: `from psk_tmd.corpus.access.models import ( AccessRecord, AccessStatus, AcquisitionRoute, TDMStatus, )`
- Line 7: `from psk_tmd.corpus.discovery.candidates import ( DiscoveryCandidate, )`
- Line 10: `from psk_tmd.corpus.discovery.screening import ( DiscoveryScreeningResult, )`
- Line 13: `from psk_tmd.corpus.discovery.selection import ( DiscoveryCandidateSelection, ScreenedCandidate, )`

### `src/psk_tmd/corpus/access/combined_policy.py`

- Line 1: `from enum import ( Enum, )`
- Line 5: `from pydantic import ( BaseModel, field_validator, )`
- Line 10: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 13: `from psk_tmd.corpus.access.models import ( TDMStatus, )`
- Line 16: `from psk_tmd.corpus.access.policy import ( AIUseStatus, TDMPolicyAssessment, )`
- Line 20: `from psk_tmd.corpus.access.policy_evidence import ( PolicyDecision, PolicyEvidenceRecord, PolicyScope, )`

### `src/psk_tmd/corpus/access/credentials.py`

- Line 1: `import os`
- Line 3: `from dotenv import ( load_dotenv, )`
- Line 6: `from pydantic import ( BaseModel, )`
- Line 10: `from psk_tmd.common.config import ( PROJECT_ROOT, )`

### `src/psk_tmd/corpus/access/elsevier_api_client.py`

- Line 1: `import ssl`
- Line 3: `from urllib.error import ( HTTPError, URLError, )`
- Line 7: `from urllib.request import ( Request, urlopen, )`
- Line 12: `from pydantic import ( BaseModel, field_validator, )`
- Line 17: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 20: `from psk_tmd.corpus.access.credentials import ( get_elsevier_api_key, )`
- Line 23: `from psk_tmd.corpus.access.elsevier_api import ( ElsevierArticleAPIRequest, )`
- Line 92: `import certifi`

### `src/psk_tmd/corpus/access/elsevier_api.py`

- Line 1: `from urllib.parse import ( quote, urlencode, )`
- Line 6: `from pydantic import ( BaseModel, field_validator, )`
- Line 11: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`

### `src/psk_tmd/corpus/access/evidence.py`

- Line 1: `from datetime import ( date, )`
- Line 4: `from enum import ( Enum, )`
- Line 8: `from pydantic import ( BaseModel, field_validator, )`
- Line 13: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`

### `src/psk_tmd/corpus/access/license_policy.py`

- Line 1: `from psk_tmd.corpus.access.license import ( NormalizedLicense, NormalizedLicenseType, )`
- Line 5: `from psk_tmd.corpus.access.models import ( TDMStatus, )`
- Line 8: `from psk_tmd.corpus.access.policy import ( AIUseStatus, PolicyBasisType, TDMPolicyAssessment, )`

### `src/psk_tmd/corpus/access/license.py`

- Line 1: `from enum import ( Enum, )`
- Line 5: `from pydantic import ( BaseModel, field_validator, )`
- Line 10: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`

### `src/psk_tmd/corpus/access/location.py`

- Line 1: `from enum import ( Enum, )`
- Line 4: `from urllib.parse import ( urlparse, )`
- Line 8: `from pydantic import ( BaseModel, field_validator, )`
- Line 13: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`

### `src/psk_tmd/corpus/access/models.py`

- Line 1: `from datetime import ( date, )`
- Line 4: `from enum import ( Enum, )`
- Line 8: `from pydantic import ( BaseModel, Field, field_validator, )`
- Line 14: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`

### `src/psk_tmd/corpus/access/oa_eligibility.py`

- Line 1: `from enum import ( Enum, )`
- Line 5: `from pydantic import ( BaseModel, )`
- Line 9: `from psk_tmd.corpus.access.combined_policy import ( CombinedPolicyStatus, )`
- Line 12: `from psk_tmd.corpus.access.location import ( AccessLocationType, )`

### `src/psk_tmd/corpus/access/openalex_resolution.py`

- Line 1: `from psk_tmd.corpus.access.evidence import ( AccessEvidenceRecord, AccessEvidenceType, )`
- Line 5: `from psk_tmd.corpus.access.models import ( AccessRecord, AccessStatus, AcquisitionRoute, TDMStatus, )`
- Line 11: `from psk_tmd.corpus.access.resolution import ( AccessResolutionResult, build_access_resolution_result, )`

### `src/psk_tmd/corpus/access/openalex_runner.py`

- Line 1: `from dataclasses import ( dataclass, )`
- Line 4: `from datetime import ( date, )`
- Line 7: `import time`
- Line 9: `from psk_tmd.corpus.access.evidence import ( AccessEvidenceRecord, )`
- Line 12: `from psk_tmd.corpus.access.models import ( AccessRecord, )`
- Line 15: `from psk_tmd.corpus.access.openalex import ( resolve_openalex_evidence, )`

### `src/psk_tmd/corpus/access/openalex.py`

- Line 1: `import json`
- Line 3: `from datetime import ( date, )`
- Line 6: `from urllib.parse import ( quote, urlencode, )`
- Line 10: `from urllib.request import ( Request, urlopen, )`
- Line 15: `from psk_tmd.corpus.access.evidence import ( AccessEvidenceRecord, AccessEvidenceSource, AccessEvidenceType, )`
- Line 20: `from psk_tmd.corpus.access.models import ( AccessRecord, )`

### `src/psk_tmd/corpus/access/policy_evidence.py`

- Line 1: `from datetime import ( date, )`
- Line 4: `from enum import ( Enum, )`
- Line 8: `from pydantic import ( BaseModel, field_validator, )`
- Line 13: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`

### `src/psk_tmd/corpus/access/policy.py`

- Line 1: `from enum import ( Enum, )`
- Line 5: `from pydantic import ( BaseModel, field_validator, )`
- Line 10: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 13: `from psk_tmd.corpus.access.models import ( TDMStatus, )`

### `src/psk_tmd/corpus/access/provider.py`

- Line 1: `from enum import ( Enum, )`
- Line 4: `from urllib.parse import ( urlparse, )`
- Line 8: `from pydantic import ( BaseModel, field_validator, )`
- Line 13: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`

### `src/psk_tmd/corpus/access/resolution.py`

- Line 1: `from pydantic import ( BaseModel, field_validator, )`
- Line 6: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 9: `from psk_tmd.corpus.access.evidence import ( AccessEvidenceRecord, )`
- Line 12: `from psk_tmd.corpus.access.models import ( AccessRecord, AccessStatus, AcquisitionRoute, FullTextFormat, TDMStatus, )`

### `src/psk_tmd/corpus/access/route_proposal.py`

- Line 1: `from pydantic import ( BaseModel, field_validator, )`
- Line 6: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 9: `from psk_tmd.corpus.access.location import ( AccessLocationClassification, AccessLocationType, )`
- Line 13: `from psk_tmd.corpus.access.models import ( AcquisitionRoute, )`

### `src/psk_tmd/corpus/access/route_refinement.py`

- Line 1: `from enum import ( Enum, )`
- Line 5: `from pydantic import ( BaseModel, field_validator, )`
- Line 10: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 13: `from psk_tmd.corpus.access.models import ( AcquisitionRoute, )`

### `src/psk_tmd/corpus/access/url_verification.py`

- Line 1: `import ssl`
- Line 3: `from pydantic import ( BaseModel, field_validator, )`
- Line 7: `from urllib.request import ( Request, urlopen, )`
- Line 12: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 125: `import certifi`

### `src/psk_tmd/corpus/access/verified_resolution.py`

- Line 1: `from pydantic import ( BaseModel, field_validator, )`
- Line 6: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`
- Line 9: `from psk_tmd.corpus.access.location import ( AccessLocationType, classify_access_location, )`
- Line 13: `from psk_tmd.corpus.access.models import ( AccessStatus, AcquisitionRoute, FullTextFormat, TDMStatus, )`
- Line 19: `from psk_tmd.corpus.access.route_proposal import ( AcquisitionRouteProposal, )`
- Line 22: `from psk_tmd.corpus.access.url_verification import ( URLVerificationResult, )`

### `src/psk_tmd/corpus/acquisition/__init__.py`

No import statements found; initializer is empty where applicable.

### `src/psk_tmd/corpus/discovery/__init__.py`

No import statements found; initializer is empty where applicable.

### `src/psk_tmd/corpus/discovery/association.py`

- Line 1: `from dataclasses import ( dataclass, )`
- Line 5: `from psk_tmd.corpus.discovery.material_signals import ( detect_material_signals, )`
- Line 8: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )`
- Line 11: `from psk_tmd.corpus.discovery.screening import ( DiscoveryScreeningResult, DiscoveryScreeningStatus, )`

### `src/psk_tmd/corpus/discovery/candidates.py`

- Line 1: `from dataclasses import ( dataclass, )`
- Line 5: `from psk_tmd.corpus.discovery.deduplication import ( get_discovery_group_key, merge_discovery_group, )`
- Line 9: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )`
- Line 12: `from psk_tmd.corpus.discovery.runner import ( DiscoveryHit, )`

### `src/psk_tmd/corpus/discovery/crossref.py`

- Line 1: `import html`
- Line 2: `import json`
- Line 3: `import re`
- Line 5: `from typing import Any`
- Line 6: `from urllib.parse import ( urlencode, )`
- Line 9: `from urllib.request import ( Request, urlopen, )`
- Line 14: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, normalize_doi, )`

### `src/psk_tmd/corpus/discovery/deduplication.py`

- Line 1: `from collections import ( defaultdict, )`
- Line 5: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )`

### `src/psk_tmd/corpus/discovery/execution_plan.py`

- Line 1: `from dataclasses import ( dataclass, )`
- Line 5: `from psk_tmd.corpus.discovery.query_strategy import ( DiscoveryQuery, )`

### `src/psk_tmd/corpus/discovery/material_signals.py`

- Line 1: `import re`
- Line 3: `from dataclasses import ( dataclass, )`

### `src/psk_tmd/corpus/discovery/models.py`

- Line 1: `from pydantic import ( BaseModel, Field, field_validator, )`
- Line 7: `from psk_tmd.common.text_utils import ( normalize_whitespace, )`

### `src/psk_tmd/corpus/discovery/openalex.py`

- Line 1: `import json`
- Line 3: `from typing import Any`
- Line 4: `from urllib.parse import ( urlencode, )`
- Line 7: `from urllib.request import ( Request, urlopen, )`
- Line 12: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, normalize_doi, )`

### `src/psk_tmd/corpus/discovery/query_strategy.py`

- Line 1: `from dataclasses import ( dataclass, )`

### `src/psk_tmd/corpus/discovery/runner.py`

- Line 1: `import time`
- Line 3: `from dataclasses import ( dataclass, )`
- Line 6: `from typing import ( Callable, )`
- Line 10: `from psk_tmd.corpus.discovery.crossref import ( discover_crossref_records, )`
- Line 13: `from psk_tmd.corpus.discovery.execution_plan import ( QueryExecutionItem, )`
- Line 16: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )`
- Line 19: `from psk_tmd.corpus.discovery.openalex import ( discover_openalex_records, )`

### `src/psk_tmd/corpus/discovery/screening.py`

- Line 1: `from dataclasses import ( dataclass, )`
- Line 4: `from enum import ( Enum, )`
- Line 8: `from psk_tmd.corpus.discovery.material_signals import ( detect_material_signals, )`
- Line 11: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )`

### `src/psk_tmd/corpus/discovery/selection.py`

- Line 1: `from dataclasses import ( dataclass, )`
- Line 5: `from psk_tmd.corpus.discovery.candidates import ( DiscoveryCandidate, )`
- Line 8: `from psk_tmd.corpus.discovery.screening import ( DiscoveryScreeningResult, DiscoveryScreeningStatus, )`

### `src/psk_tmd/materials/__init__.py`

No import statements found; initializer is empty where applicable.

### `src/psk_tmd/ml/__init__.py`

No import statements found; initializer is empty where applicable.

### `tests/common/test_config.py`

- Line 1: `from psk_tmd.common.config import ( DATA_DIR, PROJECT_ROOT, RESULTS_DIR, )`

### `tests/common/test_constants.py`

- Line 1: `from psk_tmd.common.constants import ( AccessType, ChargeTransferClass, DataSource, EvidenceStrength, EvidenceSupport, EvidenceType, ExtractorType, FractionBasis, LabelStatus, ManualReviewStatus, MappingStatus, MaterialType, MechanismLabel, PhotocatalyticApplication, SynthesisTopology, ProvenanceOperation, DisagreementType, DisagreementStatus, BandClaimContext, BandGapType, BandReferenceScale, ElectronegativityValueStatus, )`

### `tests/common/test_exceptions.py`

- Line 1: `from psk_tmd.common.exceptions import ( CorpusError, MappingError, MaterialsError, ModelingError, PSKTMDException, )`

### `tests/common/test_identifiers.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.identifiers import ( EntityPrefix, make_sequential_id, )`

### `tests/common/test_logging_utils.py`

- Line 1: `import logging`
- Line 3: `from psk_tmd.common.logging_utils import setup_logging`

### `tests/common/test_models.py`

- Line 1: `import pytest`
- Line 3: `from pydantic import ValidationError`
- Line 5: `from psk_tmd.common.constants import ( CharacterizationRole, ChargeTransferClass, DisagreementStatus, DisagreementType, EvidenceContextType, EvidenceStrength, EvidenceSupport, EvidenceType, ExtractorType, FractionBasis, LabelStatus, MechanismLabel, PaperSectionRole, PhotocatalyticApplication, ProvenanceOperation, SynthesisTopology, ManualReviewStatus, BandClaimContext, BandGapType, BandReferenceScale, ElectronegativityValueStatus, MaterialType, )`
- Line 29: `from psk_tmd.common.models import ( ExperimentalSample, ExtractionRecord, HeterostructureDescription, MechanismAssessment, MechanismEvidence, PairRecord, PaperRecord, PhotocatalyticTest, PSKDescription, SynthesisRecord, TMDDescription, DisagreementRecord, SampleSeries, PairMechanismLabel, PairBandAlignmentRecord, MaterialBandRecord, ElementElectronegativityRecord, )`

### `tests/common/test_project.py`

- Line 1: `import psk_tmd`

### `tests/common/test_text_utils.py`

- Line 1: `from psk_tmd.common.text_utils import normalize_whitespace`

### `tests/corpus/test_band_calculation.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.band_calculation import ( FREE_ELECTRON_ENERGY_EV, calculate_standard_band_edges, validate_band_edge_gap, )`

### `tests/corpus/test_band_candidates.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.band_candidates import ( BandPropertyType, extract_band_gap_candidates, extract_band_gap_type_candidates, extract_band_property_candidates, extract_cbm_candidates, extract_reference_scale_candidates, extract_vbm_candidates, )`

### `tests/corpus/test_band_claim_context.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.constants import ( BandClaimContext, )`
- Line 6: `from psk_tmd.corpus.band_claim_context import ( classify_band_claim_context, )`

### `tests/corpus/test_band_claims.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.constants import ( BandClaimContext, BandGapType, BandReferenceScale, )`
- Line 8: `from psk_tmd.corpus.band_candidates import ( BandPropertyType, )`
- Line 11: `from psk_tmd.corpus.band_claims import ( extract_band_claim_candidates, find_sentence_span, resolve_sentence_band_gap_type, resolve_sentence_reference_scale, )`

### `tests/corpus/test_band_material_assignment.py`

- Line 1: `from psk_tmd.common.constants import ( BandClaimContext, MaterialType, )`
- Line 5: `from psk_tmd.common.models import ( PairRecord, )`
- Line 8: `from psk_tmd.corpus.band_candidates import ( BandPropertyType, )`
- Line 11: `from psk_tmd.corpus.band_claims import ( BandClaimCandidate, )`
- Line 14: `from psk_tmd.corpus.band_material_assignment import ( assign_band_claim_to_material, assign_band_claims_to_materials, formula_occurs_in_text, normalize_formula_text, )`

### `tests/corpus/test_band_reference.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.constants import ( BandReferenceScale, )`
- Line 6: `from psk_tmd.corpus.band_reference import ( convert_potential_to_nhe, convert_vacuum_energy_to_nhe, get_ag_agcl_offset_v, normalize_reference_detail, )`

### `tests/corpus/test_band_structured_extraction.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.constants import ( BandGapType, MaterialType, BandReferenceScale, BandClaimContext, )`
- Line 9: `from psk_tmd.common.models import ( PairRecord, )`
- Line 12: `from psk_tmd.corpus.band_candidates import ( BandPropertyType, )`
- Line 15: `from psk_tmd.corpus.band_structured_extraction import ( extract_structured_band_values, normalize_pdf_numeric_text, )`

### `tests/corpus/test_builders.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.constants import ( CharacterizationRole, EvidenceContextType, EvidenceStrength, EvidenceSupport, EvidenceType, LabelStatus, ManualReviewStatus, MechanismLabel, PaperSectionRole, ChargeTransferClass, )`
- Line 14: `from psk_tmd.corpus.builders import ( build_mechanism_assessment, build_mechanism_evidence, build_mechanism_records, build_pair_record, build_source_location, normalize_evidence_type, build_pair_mechanism_label, )`
- Line 23: `from psk_tmd.corpus.extraction import ( MechanismClaimCandidate, MechanismEvidenceCandidate, MechanismExtractionResult, )`
- Line 28: `from psk_tmd.corpus.pair_extraction import ( PairCandidate, PairExtractionResult, )`
- Line 32: `from psk_tmd.corpus.mechanism_aggregation import PairMechanismAggregationResult`

### `tests/corpus/test_cardenas_reference.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.constants import ( ElectronegativityValueStatus, )`
- Line 6: `from psk_tmd.corpus.cardenas_reference import ( CARDENAS_NEUTRAL_CHEMICAL_POTENTIAL_EV, CARDENAS_SOURCE_NAME, CARDENAS_SOURCE_REFERENCE, build_cardenas_element_record, build_cardenas_lookup, build_cardenas_reference, )`

### `tests/corpus/test_compound_electronegativity_real.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.cardenas_reference import ( build_cardenas_lookup, )`
- Line 6: `from psk_tmd.corpus.compound_electronegativity import ( calculate_compound_absolute_electronegativity, )`

### `tests/corpus/test_compound_electronegativity.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.constants import ( ElectronegativityValueStatus, )`
- Line 6: `from psk_tmd.common.models import ( ElementElectronegativityRecord, )`
- Line 9: `from psk_tmd.corpus.compound_electronegativity import ( build_psk_anion_doped_composition, build_tmd_anion_doped_composition, calculate_compound_absolute_electronegativity, validate_composition, )`

### `tests/corpus/test_consistency.py`

- Line 1: `from psk_tmd.common.constants import ( MechanismLabel, )`
- Line 4: `from psk_tmd.corpus.consistency import ( CarrierPathwayType, MechanismConsistencyStatus, check_mechanism_consistency, classify_carrier_pathway, normalize_mechanism_text, )`

### `tests/corpus/test_context.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.constants import ( PaperSectionRole, )`
- Line 6: `from psk_tmd.corpus.context import ( build_evidence_context_window, )`
- Line 9: `from psk_tmd.corpus.document import ( DocumentBlock, DocumentPage, DocumentTextResult, )`

### `tests/corpus/test_electronegativity_qc.py`

- Line 1: `import json`
- Line 2: `import pytest`
- Line 4: `from pathlib import Path`
- Line 6: `from psk_tmd.common.constants import ( ElectronegativityValueStatus, )`
- Line 9: `from psk_tmd.common.models import ( ElementElectronegativityRecord, )`
- Line 12: `from psk_tmd.corpus.electronegativity_qc import ( compare_electronegativity_references, get_flagged_comparisons, load_electronegativity_reference, )`

### `tests/corpus/test_electronegativity.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.constants import ( ElectronegativityValueStatus, )`
- Line 6: `from psk_tmd.common.models import ( ElementElectronegativityRecord, )`
- Line 9: `from psk_tmd.corpus.electronegativity import ( build_element_electronegativity_lookup, calculate_atomic_absolute_electronegativity, parse_optional_float, parse_pubchem_periodic_table, merge_electronegativity_references, resolve_element_electronegativity, )`

### `tests/corpus/test_extraction.py`

- Line 1: `from psk_tmd.common.constants import ( CharacterizationRole, EvidenceContextType, MechanismLabel, PaperSectionRole, )`
- Line 7: `from psk_tmd.corpus.extraction import ( CharacterizationCandidate, build_mechanism_evidence_candidates, classify_characterization_role, deduplicate_passages, extract_characterization_candidates, extract_mechanism_candidates, extract_mechanism_claims, find_mechanism_claim, )`
- Line 17: `from psk_tmd.corpus.passages import ( PassageCategory, RelevantPassage, )`

### `tests/corpus/test_material_band_calculation.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.constants import ( BandClaimContext, ElectronegativityValueStatus, MaterialType, )`
- Line 8: `from psk_tmd.common.models import ( ElementElectronegativityRecord, MaterialBandRecord, )`
- Line 12: `from psk_tmd.corpus.material_band_calculation import ( clear_standardized_band_calculation, populate_calculated_band_edges, populate_material_electronegativity, standardize_material_band_record, )`

### `tests/corpus/test_material_band_record_builder.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.constants import ( BandClaimContext, BandGapType, BandReferenceScale, MaterialType, )`
- Line 9: `from psk_tmd.common.models import ( PairRecord, )`
- Line 12: `from psk_tmd.corpus.band_candidates import ( BandPropertyType, )`
- Line 15: `from psk_tmd.corpus.band_structured_extraction import ( StructuredBandValue, )`
- Line 18: `from psk_tmd.corpus.material_band_record_builder import ( build_material_band_record, build_pair_material_band_records, )`

### `tests/corpus/test_mechanism_aggregation.py`

- Line 1: `from psk_tmd.common.constants import ( ChargeTransferClass, MechanismLabel, )`
- Line 5: `from psk_tmd.common.models import ( ExperimentalSample, MechanismAssessment, )`
- Line 9: `from psk_tmd.corpus.mechanism_aggregation import ( aggregate_mechanisms_by_pair, aggregate_pair_mechanisms, group_assessments_by_pair, )`

### `tests/corpus/test_mechanism_postprocess.py`

- Line 1: `from psk_tmd.common.constants import ( CharacterizationRole, EvidenceContextType, MechanismLabel, PaperSectionRole, )`
- Line 7: `from psk_tmd.corpus.consistency import ( CarrierPathwayType, MechanismConsistencyStatus, )`
- Line 11: `from psk_tmd.corpus.document import ( DocumentBlock, DocumentPage, DocumentTextResult, )`
- Line 16: `from psk_tmd.corpus.extraction import ( MechanismClaimCandidate, MechanismEvidenceCandidate, MechanismExtractionResult, )`
- Line 21: `from psk_tmd.corpus.mechanism_postprocess import ( build_consistency_source_text, calculate_text_overlap, complete_evidence_candidate, complete_mechanism_evidence, find_evidence_anchor_block, get_evidence_context_size, postprocess_mechanism_extraction, )`

### `tests/corpus/test_pair_band_alignment.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.constants import ( BandClaimContext, MaterialType, ChargeTransferClass, )`
- Line 8: `from psk_tmd.common.models import ( MaterialBandRecord, )`
- Line 11: `from psk_tmd.corpus.pair_band_alignment import ( validate_band_record_pair, build_pair_band_alignment, calculate_mediated_band_difference, is_band_offset_eligible, validate_band_offset_eligibility, )`

### `tests/corpus/test_pair_extraction.py`

- Line 1: `from psk_tmd.common.constants import ( PaperSectionRole, )`
- Line 4: `from psk_tmd.corpus.pair_extraction import ( extract_pair_candidates, extract_psk_formulas, extract_tmd_formulas, select_primary_pair_candidate, )`
- Line 10: `from psk_tmd.corpus.passages import ( PassageCategory, RelevantPassage, )`

### `tests/corpus/test_pair_label_review.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.constants import ( ChargeTransferClass, LabelStatus, ManualReviewStatus, MechanismLabel, )`
- Line 9: `from psk_tmd.common.models import ( PairMechanismLabel, )`
- Line 12: `from psk_tmd.corpus.pair_label_review import ( accept_pair_mechanism_label, exclude_pair_mechanism_label, mark_pair_mechanism_label_uncertain, )`

### `tests/corpus/test_passages.py`

- Line 1: `from psk_tmd.corpus.document import ( DocumentBlock, DocumentPage, DocumentSection, DocumentTextResult, )`
- Line 7: `from psk_tmd.corpus.passages import ( RelevantPassage, find_matched_terms, select_relevant_passages, split_into_paragraphs, PASSAGE_KEYWORDS, PassageCategory, find_matched_terms, )`
- Line 16: `from psk_tmd.common.constants import ( PaperSectionRole, )`

### `tests/corpus/test_pdf_text.py`

- Line 1: `import fitz`
- Line 3: `import pytest`
- Line 5: `from psk_tmd.corpus.document import ( DocumentBlock, DocumentPage, DocumentTextResult, )`
- Line 10: `from psk_tmd.corpus.pdf_text import extract_pdf_text`

### `tests/corpus/test_pilot_pair_label_review.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.common.constants import ( ChargeTransferClass, LabelStatus, ManualReviewStatus, MechanismLabel, )`
- Line 9: `from psk_tmd.common.models import ( PairMechanismLabel, )`
- Line 13: `from psk_tmd.corpus.pair_label_review import ( review_pilot_labels, )`

### `tests/corpus/test_pubchem_reference_build.py`

- Line 1: `from psk_tmd.common.constants import ( ElectronegativityValueStatus, )`
- Line 4: `from psk_tmd.corpus.electronegativity import ( build_electronegativity_reference_payload, )`

### `tests/corpus/test_sections.py`

- Line 1: `from psk_tmd.common.constants import ( PaperSectionRole, )`
- Line 4: `from psk_tmd.corpus.document import ( DocumentBlock, DocumentPage, DocumentTextResult, )`
- Line 9: `from psk_tmd.corpus.sections import ( assign_pdf_block_sections, classify_xml_section, detect_section_heading, strip_heading_prefix, )`

### `tests/corpus/test_storage.py`

- Line 1: `import json`
- Line 3: `import pytest`
- Line 5: `from psk_tmd.common.models import PaperRecord`
- Line 6: `from psk_tmd.corpus.storage import ( load_model_list, save_model_list, validate_pilot_directory, validate_pilot_relationships, )`

### `tests/corpus/test_xml_text.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.xml_text import extract_xml_text, get_local_tag`

### `tests/corpus/access/__init__.py`

No import statements found; initializer is empty where applicable.

### `tests/corpus/access/test_acquisition_blockers.py`

- Line 1: `from psk_tmd.corpus.access.acquisition_blockers import ( AcquisitionBlockerType, assess_acquisition_blockers, )`
- Line 5: `from psk_tmd.corpus.access.combined_policy import ( CombinedPolicyResolution, CombinedPolicyStatus, )`
- Line 9: `from psk_tmd.corpus.access.models import ( AcquisitionRoute, TDMStatus, )`
- Line 13: `from psk_tmd.corpus.access.policy import ( AIUseStatus, )`

### `tests/corpus/access/test_acquisition_decision.py`

- Line 1: `from psk_tmd.corpus.access.acquisition_decision import ( AcquisitionDecision, resolve_acquisition_decision, )`
- Line 5: `from psk_tmd.corpus.access.combined_policy import ( CombinedPolicyResolution, CombinedPolicyStatus, )`
- Line 9: `from psk_tmd.corpus.access.models import ( AcquisitionRoute, TDMStatus, )`
- Line 13: `from psk_tmd.corpus.access.policy import ( AIUseStatus, )`

### `tests/corpus/access/test_builders.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.access.builders import ( build_access_id, build_access_records_from_selection, build_initial_access_record, build_initial_access_records, )`
- Line 9: `from psk_tmd.corpus.access.models import ( AccessStatus, AcquisitionRoute, TDMStatus, )`
- Line 14: `from psk_tmd.corpus.discovery.candidates import ( DiscoveryCandidate, )`
- Line 17: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )`
- Line 20: `from psk_tmd.corpus.discovery.screening import ( DiscoveryScreeningResult, DiscoveryScreeningStatus, )`
- Line 24: `from psk_tmd.corpus.discovery.selection import ( DiscoveryCandidateSelection, )`

### `tests/corpus/access/test_combined_policy.py`

- Line 1: `from psk_tmd.corpus.access.combined_policy import ( CombinedPolicyStatus, build_combined_policy_resolution, index_provider_evidence_by_scope, resolve_automated_access_status, resolve_boolean_permission, resolve_combined_tdm_status, )`
- Line 9: `from psk_tmd.corpus.access.license import ( normalize_license, )`
- Line 12: `from psk_tmd.corpus.access.license_policy import ( build_license_policy_assessment, )`
- Line 15: `from psk_tmd.corpus.access.models import ( TDMStatus, )`
- Line 18: `from psk_tmd.corpus.access.policy import ( AIUseStatus, )`
- Line 21: `from psk_tmd.corpus.access.policy_evidence import ( PolicyDecision, PolicyEvidenceRecord, PolicyProviderType, PolicyScope, )`

### `tests/corpus/access/test_credentials.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.access.credentials import ( ELSEVIER_API_KEY_ENV, check_elsevier_api_key, get_elsevier_api_key, read_environment_secret, )`

### `tests/corpus/access/test_elsevier_api_client.py`

- Line 1: `from psk_tmd.corpus.access.elsevier_api_client import ( classify_entitlement, detect_full_text, detect_xml, normalize_content_type, parse_content_length, )`

### `tests/corpus/access/test_elsevier_api.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.access.elsevier_api import ( ELSEVIER_API_KEY_HEADER, ELSEVIER_DEFAULT_ACCEPT, build_elsevier_article_api_request, build_elsevier_article_doi_endpoint, build_elsevier_full_text_url, normalize_elsevier_doi, )`

### `tests/corpus/access/test_evidence.py`

- Line 1: `import pytest`
- Line 3: `from pydantic import ( ValidationError, )`
- Line 7: `from psk_tmd.corpus.access.evidence import ( AccessEvidenceRecord, AccessEvidenceSource, AccessEvidenceType, )`

### `tests/corpus/access/test_license_policy.py`

- Line 1: `from psk_tmd.corpus.access.license import ( NormalizedLicenseType, normalize_license, )`
- Line 5: `from psk_tmd.corpus.access.license_policy import ( build_license_basis_text, build_license_policy_assessment, resolve_license_tdm_status, resolve_local_copy_permission, resolve_redistribution_permission, )`
- Line 12: `from psk_tmd.corpus.access.models import ( TDMStatus, )`
- Line 15: `from psk_tmd.corpus.access.policy import ( AIUseStatus, PolicyBasisType, )`

### `tests/corpus/access/test_license.py`

- Line 1: `from psk_tmd.corpus.access.license import ( NormalizedLicenseType, build_normalized_license_name, classify_normalized_license, extract_license_version, normalize_license, normalize_license_token, )`

### `tests/corpus/access/test_location.py`

- Line 1: `from psk_tmd.corpus.access.location import ( AccessLocationType, classify_access_location, is_publisher_hostname, normalize_hostname, )`

### `tests/corpus/access/test_models.py`

- Line 1: `import pytest`
- Line 3: `from pydantic import ( ValidationError, )`
- Line 7: `from psk_tmd.corpus.access.models import ( AccessRecord, AccessStatus, AcquisitionRoute, FullTextFormat, TDMStatus, )`

### `tests/corpus/access/test_oa_eligibility.py`

- Line 1: `from psk_tmd.corpus.access.combined_policy import ( CombinedPolicyStatus, )`
- Line 4: `from psk_tmd.corpus.access.location import ( AccessLocationType, )`
- Line 7: `from psk_tmd.corpus.access.oa_eligibility import ( OAAcquisitionMode, OAPreferredSource, resolve_oa_eligibility, resolve_preferred_source, )`

### `tests/corpus/access/test_openalex_resolution.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.access.evidence import ( AccessEvidenceRecord, AccessEvidenceSource, AccessEvidenceType, )`
- Line 8: `from psk_tmd.corpus.access.models import ( AccessRecord, AccessStatus, AcquisitionRoute, TDMStatus, )`
- Line 14: `from psk_tmd.corpus.access.openalex_resolution import ( get_evidence_by_type, get_single_evidence, normalize_oa_status, propose_openalex_resolution, )`

### `tests/corpus/access/test_openalex_runner.py`

- Line 1: `from datetime import ( date, )`
- Line 5: `from psk_tmd.corpus.access.evidence import ( AccessEvidenceRecord, AccessEvidenceSource, AccessEvidenceType, )`
- Line 10: `from psk_tmd.corpus.access.models import ( AccessRecord, )`
- Line 13: `from psk_tmd.corpus.access.openalex_runner import ( run_openalex_access_lookups, )`

### `tests/corpus/access/test_openalex.py`

- Line 1: `from datetime import ( date, )`
- Line 5: `import pytest`
- Line 7: `from psk_tmd.corpus.access.evidence import ( AccessEvidenceSource, AccessEvidenceType, )`
- Line 11: `from psk_tmd.corpus.access.models import ( AccessRecord, )`
- Line 14: `from psk_tmd.corpus.access.openalex import ( build_license_evidence, build_location_evidence, build_oa_status_evidence, build_openalex_access_evidence, build_openalex_doi_url, build_version_evidence, get_best_oa_location, get_location_source_name, get_location_url, get_open_access, )`

### `tests/corpus/access/test_policy_evidence.py`

- Line 1: `import pytest`
- Line 3: `from pydantic import ( ValidationError, )`
- Line 7: `from psk_tmd.corpus.access.policy_evidence import ( PolicyDecision, PolicyEvidenceRecord, PolicyProviderType, PolicyScope, )`

### `tests/corpus/access/test_policy.py`

- Line 1: `import pytest`
- Line 3: `from pydantic import ( ValidationError, )`
- Line 7: `from psk_tmd.corpus.access.models import ( TDMStatus, )`
- Line 10: `from psk_tmd.corpus.access.policy import ( AIUseStatus, PolicyBasisType, TDMPolicyAssessment, )`

### `tests/corpus/access/test_provider.py`

- Line 1: `from psk_tmd.corpus.access.provider import ( ProviderType, get_provider_hostname, identify_provider, match_provider_from_hostname, match_provider_from_name, normalize_provider_hostname, )`

### `tests/corpus/access/test_resolution.py`

- Line 1: `import pytest`
- Line 3: `from pydantic import ( ValidationError, )`
- Line 7: `from psk_tmd.corpus.access.evidence import ( AccessEvidenceRecord, AccessEvidenceSource, AccessEvidenceType, )`
- Line 12: `from psk_tmd.corpus.access.models import ( AccessRecord, AccessStatus, AcquisitionRoute, FullTextFormat, TDMStatus, )`
- Line 19: `from psk_tmd.corpus.access.resolution import ( AccessResolutionResult, build_access_resolution_result, get_evidence_ids, validate_evidence_linkage, )`

### `tests/corpus/access/test_route_proposal.py`

- Line 1: `from psk_tmd.corpus.access.location import ( AccessLocationClassification, AccessLocationType, )`
- Line 5: `from psk_tmd.corpus.access.models import ( AcquisitionRoute, )`
- Line 8: `from psk_tmd.corpus.access.route_proposal import ( propose_acquisition_route, )`

### `tests/corpus/access/test_route_refinement.py`

- Line 1: `from psk_tmd.corpus.access.models import ( AcquisitionRoute, )`
- Line 4: `from psk_tmd.corpus.access.route_refinement import ( RouteRefinementBasis, refine_acquisition_route, select_stable_source_url, )`

### `tests/corpus/access/test_url_verification.py`

- Line 1: `from email.message import ( Message, )`
- Line 5: `from psk_tmd.corpus.access.url_verification import ( detect_html, detect_pdf, normalize_content_type, parse_content_length, verify_url, )`
- Line 479: `from ssl import ( SSLContext, )`
- Line 483: `from psk_tmd.corpus.access.url_verification import ( build_ssl_context, )`

### `tests/corpus/access/test_verified_resolution.py`

- Line 1: `from psk_tmd.corpus.access.location import ( AccessLocationType, )`
- Line 4: `from psk_tmd.corpus.access.models import ( AccessStatus, AcquisitionRoute, FullTextFormat, TDMStatus, )`
- Line 10: `from psk_tmd.corpus.access.route_proposal import ( AcquisitionRouteProposal, )`
- Line 13: `from psk_tmd.corpus.access.url_verification import ( URLVerificationResult, )`
- Line 16: `from psk_tmd.corpus.access.verified_resolution import ( build_verified_access_proposal, resolve_final_route, )`

### `tests/corpus/acquisition/__init__.py`

No import statements found; initializer is empty where applicable.

### `tests/corpus/discovery/__init__.py`

No import statements found; initializer is empty where applicable.

### `tests/corpus/discovery/test_association.py`

- Line 1: `from psk_tmd.corpus.discovery.association import ( detect_title_association, resolve_association_status, )`
- Line 5: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )`
- Line 8: `from psk_tmd.corpus.discovery.screening import ( DiscoveryScreeningStatus, screen_discovery_record, )`

### `tests/corpus/discovery/test_candidates.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.discovery.candidates import ( DiscoveryCandidate, build_discovery_candidate, build_discovery_candidates, build_source_ranks, group_discovery_hits, )`
- Line 10: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )`
- Line 13: `from psk_tmd.corpus.discovery.runner import ( DiscoveryHit, )`

### `tests/corpus/discovery/test_crossref.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.discovery.crossref import ( build_crossref_discovery_record, build_crossref_discovery_records, build_crossref_url, clean_crossref_abstract, format_crossref_author, get_crossref_authors, get_crossref_year, )`

### `tests/corpus/discovery/test_deduplication.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.discovery.deduplication import ( deduplicate_discovery_records, get_discovery_group_key, merge_discovery_group, normalize_title_key, select_open_access_status, select_year, )`
- Line 11: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )`

### `tests/corpus/discovery/test_execution_plan.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.discovery.execution_plan import ( QueryExecutionItem, build_execution_plan, is_pilot_query, select_pilot_queries, )`
- Line 9: `from psk_tmd.corpus.discovery.query_strategy import ( DiscoveryQuery, build_default_discovery_queries, )`

### `tests/corpus/discovery/test_material_signals.py`

- Line 1: `from psk_tmd.corpus.discovery.material_signals import ( detect_material_signals, find_abo3_formulas, find_known_perovskite_formulas, normalize_material_text, )`

### `tests/corpus/discovery/test_models.py`

- Line 1: `import pytest`
- Line 3: `from pydantic import ( ValidationError, )`
- Line 7: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, normalize_doi, normalize_optional_text, )`

### `tests/corpus/discovery/test_openalex.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.discovery.openalex import ( build_openalex_discovery_record, build_openalex_discovery_records, build_openalex_url, get_openalex_authors, get_openalex_journal, get_openalex_oa_status, reconstruct_openalex_abstract, )`

### `tests/corpus/discovery/test_query_strategy.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.discovery.query_strategy import ( DiscoveryQuery, build_default_discovery_queries, build_query_family, build_query_text, normalize_query_text, )`

### `tests/corpus/discovery/test_runner.py`

- Line 1: `import pytest`
- Line 3: `from psk_tmd.corpus.discovery.execution_plan import ( QueryExecutionItem, )`
- Line 6: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )`
- Line 9: `from psk_tmd.corpus.discovery.runner import ( DiscoveryHit, build_discovery_hits, run_discovery_plan, )`

### `tests/corpus/discovery/test_screening.py`

- Line 1: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )`
- Line 4: `from psk_tmd.corpus.discovery.screening import ( DiscoveryScreeningStatus, build_material_text, build_screening_text, find_case_sensitive_formulas, find_matched_terms, normalize_screening_text, resolve_screening_status, screen_discovery_record, )`

### `tests/corpus/discovery/test_selection.py`

- Line 1: `from psk_tmd.corpus.discovery.candidates import ( DiscoveryCandidate, )`
- Line 4: `from psk_tmd.corpus.discovery.models import ( DiscoveryRecord, )`
- Line 7: `from psk_tmd.corpus.discovery.screening import ( DiscoveryScreeningResult, DiscoveryScreeningStatus, )`
- Line 11: `from psk_tmd.corpus.discovery.selection import ( DiscoveryCandidateSelection, select_discovery_candidates, )`

### `scripts/build_cardenas_electronegativity_reference.py`

- Line 1: `import json`
- Line 3: `from pathlib import Path`
- Line 5: `from psk_tmd.corpus.cardenas_reference import ( CARDENAS_METHOD, CARDENAS_SOURCE_NAME, CARDENAS_SOURCE_REFERENCE, build_cardenas_reference, )`

### `scripts/build_pair_mechanism_labels.py`

- Line 1: `import argparse`
- Line 2: `import json`
- Line 4: `from pathlib import Path`
- Line 6: `from psk_tmd.common.models import ( ExperimentalSample, MechanismAssessment, )`
- Line 10: `from psk_tmd.corpus.builders import ( build_pair_mechanism_label, )`
- Line 13: `from psk_tmd.corpus.mechanism_aggregation import ( aggregate_mechanisms_by_pair, )`

### `scripts/build_pilot_material_band_records.py`

- Line 1: `import json`
- Line 3: `from dataclasses import dataclass`
- Line 4: `from pathlib import Path`
- Line 6: `from psk_tmd.common.config import ( PROJECT_ROOT, )`
- Line 9: `from psk_tmd.common.models import ( MaterialBandRecord, PairRecord, )`
- Line 13: `from psk_tmd.corpus.band_structured_extraction import ( extract_structured_band_values, )`
- Line 16: `from psk_tmd.corpus.material_band_record_builder import ( build_pair_material_band_records, )`
- Line 19: `from psk_tmd.corpus.pdf_text import ( extract_pdf_text, )`

### `scripts/build_pilot_pair_band_alignments.py`

- Line 1: `import json`
- Line 3: `from dataclasses import dataclass`
- Line 4: `from pathlib import Path`
- Line 6: `from psk_tmd.common.config import ( PROJECT_ROOT, )`
- Line 9: `from psk_tmd.common.constants import ( ChargeTransferClass, ManualReviewStatus, )`
- Line 13: `from psk_tmd.common.models import ( MaterialBandRecord, PairBandAlignmentRecord, )`
- Line 17: `from psk_tmd.corpus.pair_band_alignment import ( build_pair_band_alignment, is_band_offset_eligible, )`

### `scripts/compare_electronegativity_references.py`

- Line 1: `from pathlib import Path`
- Line 3: `from psk_tmd.corpus.electronegativity_qc import ( compare_electronegativity_references, get_flagged_comparisons, load_electronegativity_reference, )`

### `scripts/fetch_pubchem_electronegativity_reference.py`

- Line 1: `import json`
- Line 3: `from datetime import date`
- Line 4: `from pathlib import Path`
- Line 5: `from urllib.request import urlopen`
- Line 7: `from psk_tmd.corpus.electronegativity import ( build_electronegativity_reference_payload, parse_pubchem_periodic_table, )`

### `scripts/inspect_mechanism_extraction.py`

- Line 1: `import argparse`
- Line 3: `from pathlib import Path`
- Line 5: `from psk_tmd.corpus.extraction import ( extract_mechanism_candidates, )`
- Line 8: `from psk_tmd.corpus.passages import ( select_relevant_passages, )`
- Line 11: `from psk_tmd.corpus.pdf_text import ( extract_pdf_text, )`

### `scripts/inspect_pilot_band_text.py`

- Line 1: `import sys`
- Line 2: `import re`
- Line 4: `from pathlib import Path`
- Line 6: `from psk_tmd.common.config import ( PROJECT_ROOT, )`
- Line 9: `from psk_tmd.corpus.pdf_text import ( extract_pdf_text, )`

### `scripts/inspect_pilot_passages.py`

- Line 1: `import re`
- Line 2: `import argparse`
- Line 3: `import json`
- Line 5: `from collections import Counter`
- Line 6: `from pathlib import Path`
- Line 8: `from psk_tmd.corpus.passages import ( PassageCategory, RelevantPassage, select_relevant_passages, )`
- Line 13: `from psk_tmd.corpus.pdf_text import extract_pdf_text`

### `scripts/preview_compound_electronegativity.py`

- Line 1: `from psk_tmd.corpus.cardenas_reference import ( build_cardenas_lookup, )`
- Line 4: `from psk_tmd.corpus.compound_electronegativity import ( calculate_compound_absolute_electronegativity, )`

### `scripts/preview_mechanism_records.py`

- Line 1: `import argparse`
- Line 2: `import json`
- Line 4: `from pathlib import Path`
- Line 6: `from psk_tmd.corpus.builders import ( build_mechanism_records, )`
- Line 9: `from psk_tmd.corpus.extraction import ( extract_mechanism_candidates, )`
- Line 12: `from psk_tmd.corpus.passages import ( select_relevant_passages, )`
- Line 15: `from psk_tmd.corpus.pdf_text import ( extract_pdf_text, )`
- Line 18: `from psk_tmd.corpus.mechanism_postprocess import ( postprocess_mechanism_extraction, )`

### `scripts/preview_pair_candidates.py`

- Line 1: `import argparse`
- Line 2: `import json`
- Line 4: `from pathlib import Path`
- Line 6: `from psk_tmd.corpus.builders import build_pair_record`
- Line 7: `from psk_tmd.corpus.pair_extraction import extract_pair_candidates`
- Line 8: `from psk_tmd.corpus.passages import select_relevant_passages`
- Line 9: `from psk_tmd.corpus.pdf_text import extract_pdf_text`

### `scripts/preview_pair_mechanism_aggregation.py`

- Line 1: `import json`
- Line 3: `from pathlib import Path`
- Line 5: `from psk_tmd.common.models import ( ExperimentalSample, MechanismAssessment, )`
- Line 9: `from psk_tmd.corpus.mechanism_aggregation import ( aggregate_mechanisms_by_pair, )`

### `scripts/preview_pilot_band_extraction.py`

- Line 1: `from dataclasses import dataclass`
- Line 2: `from pathlib import Path`
- Line 4: `from psk_tmd.common.config import ( PROJECT_ROOT, )`
- Line 7: `from psk_tmd.common.models import ( PairRecord, )`
- Line 10: `from psk_tmd.corpus.band_structured_extraction import ( StructuredBandValue, extract_structured_band_values, )`
- Line 14: `from psk_tmd.corpus.pdf_text import ( extract_pdf_text, )`

### `scripts/review_pilot_pair_mechanism_labels.py`

- Line 1: `import json`
- Line 3: `from pathlib import Path`
- Line 5: `from psk_tmd.common.models import PairMechanismLabel`
- Line 6: `from psk_tmd.corpus.pair_label_review import accept_pair_mechanism_label`
- Line 7: `from psk_tmd.corpus.pair_label_review import ( review_pilot_labels, )`

### `scripts/standardize_pilot_material_band_records.py`

- Line 1: `import json`
- Line 3: `from copy import deepcopy`
- Line 4: `from pathlib import Path`
- Line 6: `from psk_tmd.common.config import ( PROJECT_ROOT, )`
- Line 9: `from psk_tmd.common.models import ( ElementElectronegativityRecord, MaterialBandRecord, )`
- Line 13: `from psk_tmd.corpus.material_band_calculation import ( standardize_material_band_record, )`

## Local source-definition inventory for compatibility review

These are locally defined top-level classes/functions for every source module. This supplements observed imports; assignment-defined constants and imported aliases also require review if backward compatibility is selected. Empty initializers/config-only modules have no class/function definitions. No public-interface deletion is authorized.

| Source file | Locally defined classes/functions |
|---|---|
| `src/psk_tmd/__init__.py` | None (configuration/constants/imports or empty initializer) |
| `src/psk_tmd/common/__init__.py` | None (configuration/constants/imports or empty initializer) |
| `src/psk_tmd/common/config.py` | None (configuration/constants/imports or empty initializer) |
| `src/psk_tmd/common/constants.py` | `MaterialType`<br>`DataSource`<br>`MechanismLabel`<br>`ChargeTransferClass`<br>`AccessType`<br>`PaperSectionRole`<br>`FractionBasis`<br>`SynthesisTopology`<br>`LabelStatus`<br>`ManualReviewStatus`<br>`EvidenceSupport`<br>`EvidenceStrength`<br>`EvidenceType`<br>`CharacterizationRole`<br>`EvidenceContextType`<br>`PhotocatalyticApplication`<br>`ExtractorType`<br>`ProvenanceOperation`<br>`MappingStatus`<br>`DisagreementType`<br>`DisagreementStatus`<br>`BandGapType`<br>`BandClaimContext`<br>`BandReferenceScale`<br>`ElectronegativityValueStatus` |
| `src/psk_tmd/common/exceptions.py` | `PSKTMDException`<br>`CorpusError`<br>`MaterialsError`<br>`MappingError`<br>`ModelingError` |
| `src/psk_tmd/common/identifiers.py` | `EntityPrefix`<br>`make_sequential_id` |
| `src/psk_tmd/common/logging_utils.py` | `setup_logging` |
| `src/psk_tmd/common/models.py` | `PaperRecord`<br>`PSKDescription`<br>`TMDDescription`<br>`HeterostructureDescription`<br>`PairRecord`<br>`PairMechanismLabel`<br>`ElementElectronegativityRecord`<br>`MaterialBandRecord`<br>`PairBandAlignmentRecord`<br>`SampleSeries`<br>`ExperimentalSample`<br>`SynthesisRecord`<br>`MechanismAssessment`<br>`MechanismEvidence`<br>`PhotocatalyticTest`<br>`ExtractionRecord`<br>`DisagreementRecord` |
| `src/psk_tmd/common/text_utils.py` | `normalize_whitespace` |
| `src/psk_tmd/corpus/__init__.py` | None (configuration/constants/imports or empty initializer) |
| `src/psk_tmd/corpus/band_calculation.py` | `calculate_standard_band_edges`<br>`validate_band_edge_gap` |
| `src/psk_tmd/corpus/band_candidates.py` | `BandPropertyType`<br>`BandPropertyCandidate`<br>`extract_numeric_candidates`<br>`extract_band_gap_candidates`<br>`extract_cbm_candidates`<br>`extract_vbm_candidates`<br>`extract_band_gap_type_candidates`<br>`extract_reference_scale_candidates`<br>`extract_band_property_candidates` |
| `src/psk_tmd/corpus/band_claim_context.py` | `has_pattern_match`<br>`classify_band_claim_context` |
| `src/psk_tmd/corpus/band_claims.py` | `BandClaimCandidate`<br>`find_sentence_span`<br>`resolve_sentence_band_gap_type`<br>`resolve_sentence_reference_scale`<br>`build_band_claim_candidate`<br>`extract_band_claim_candidates` |
| `src/psk_tmd/corpus/band_material_assignment.py` | `BandClaimMaterialAssignment`<br>`normalize_formula_text`<br>`normalize_search_text`<br>`formula_occurs_in_text`<br>`build_formula_variants`<br>`material_is_mentioned`<br>`assign_band_claim_to_material`<br>`assign_band_claims_to_materials` |
| `src/psk_tmd/corpus/band_reference.py` | `normalize_reference_detail`<br>`get_ag_agcl_offset_v`<br>`convert_potential_to_nhe`<br>`convert_vacuum_energy_to_nhe` |
| `src/psk_tmd/corpus/band_structured_extraction.py` | `StructuredBandValue`<br>`SubjectEntry`<br>`normalize_pdf_numeric_text`<br>`clean_source_text`<br>`get_material_formula`<br>`get_formula_material_type`<br>`resolve_reference_scale`<br>`resolve_claim_context`<br>`extract_numeric_values`<br>`split_subject_text`<br>`classify_subject`<br>`extract_subjects`<br>`find_nearest_gap_type`<br>`build_list_candidates`<br>`extract_list_pattern`<br>`extract_band_gap_value_for_formula`<br>`extract_parenthetical_band_edges`<br>`extract_local_formula_band_edges`<br>`extract_paired_cb_vb_statements`<br>`extract_vb_xps_respectively_list`<br>`extract_simple_cb_respectively_pairs`<br>`deduplicate_band_values`<br>`extract_structured_band_values` |
| `src/psk_tmd/corpus/builders.py` | `build_pair_record`<br>`MechanismRecordBuildResult`<br>`normalize_evidence_type`<br>`build_source_location`<br>`build_mechanism_assessment`<br>`build_mechanism_evidence`<br>`build_pair_mechanism_label`<br>`build_mechanism_records` |
| `src/psk_tmd/corpus/cardenas_reference.py` | `build_cardenas_element_record`<br>`build_cardenas_reference`<br>`build_cardenas_lookup` |
| `src/psk_tmd/corpus/compound_electronegativity.py` | `validate_composition`<br>`build_anion_substituted_composition`<br>`build_psk_anion_doped_composition`<br>`build_tmd_anion_doped_composition`<br>`calculate_compound_absolute_electronegativity` |
| `src/psk_tmd/corpus/consistency.py` | `CarrierPathwayType`<br>`MechanismConsistencyStatus`<br>`MechanismConsistencyResult`<br>`normalize_mechanism_text`<br>`find_pattern_matches`<br>`find_type_ii_like_matches`<br>`classify_carrier_pathway`<br>`check_mechanism_consistency` |
| `src/psk_tmd/corpus/context.py` | `EvidenceContextWindow`<br>`find_sectioned_block_position`<br>`is_same_scientific_section`<br>`build_evidence_context_window` |
| `src/psk_tmd/corpus/document.py` | `DocumentBlock`<br>`DocumentPage`<br>`DocumentSection`<br>`DocumentTextResult` |
| `src/psk_tmd/corpus/electronegativity_qc.py` | `ElectronegativityComparison`<br>`load_electronegativity_reference`<br>`compare_electronegativity_references`<br>`get_flagged_comparisons` |
| `src/psk_tmd/corpus/electronegativity.py` | `parse_optional_float`<br>`calculate_atomic_absolute_electronegativity`<br>`calculate_atomic_chemical_potential`<br>`build_pubchem_column_lookup`<br>`get_required_column_index`<br>`build_element_electronegativity_record`<br>`parse_pubchem_periodic_table`<br>`build_element_electronegativity_lookup`<br>`build_electronegativity_reference_payload`<br>`resolve_element_electronegativity`<br>`merge_electronegativity_references` |
| `src/psk_tmd/corpus/extraction.py` | `MechanismClaimCandidate`<br>`CharacterizationCandidate`<br>`MechanismEvidenceCandidate`<br>`MechanismExtractionResult`<br>`deduplicate_passages`<br>`is_mechanism_section_eligible`<br>`find_mechanism_claim`<br>`is_bet_context`<br>`find_matched_terms`<br>`count_term_matches`<br>`get_section_score`<br>`classify_characterization_role`<br>`score_mechanism_claim`<br>`score_characterization_candidate`<br>`extract_raw_mechanism_claims`<br>`consolidate_mechanism_claims`<br>`extract_characterization_candidates`<br>`consolidate_characterization_candidates`<br>`build_mechanism_evidence_candidates`<br>`extract_mechanism_claims`<br>`extract_mechanism_candidates` |
| `src/psk_tmd/corpus/material_band_calculation.py` | `clear_standardized_band_calculation`<br>`populate_material_electronegativity`<br>`populate_calculated_band_edges`<br>`standardize_material_band_record` |
| `src/psk_tmd/corpus/material_band_record_builder.py` | `get_material_formulas`<br>`filter_material_values`<br>`filter_property_values`<br>`resolve_unique_property_claim`<br>`resolve_band_gap_type`<br>`resolve_record_claim_context`<br>`resolve_record_reference_scale`<br>`build_source_text`<br>`build_material_band_record`<br>`build_pair_material_band_records` |
| `src/psk_tmd/corpus/mechanism_aggregation.py` | `PairMechanismAggregationResult`<br>`PairMechanismLinkageResult`<br>`collect_mechanism_labels`<br>`collect_charge_transfer_classes`<br>`aggregate_pair_mechanisms`<br>`group_assessments_by_pair`<br>`aggregate_mechanisms_by_pair` |
| `src/psk_tmd/corpus/mechanism_postprocess.py` | `MechanismPostprocessResult`<br>`tokenize_text`<br>`calculate_text_overlap`<br>`find_evidence_anchor_block`<br>`get_evidence_context_size`<br>`complete_evidence_candidate`<br>`complete_mechanism_evidence`<br>`contains_carrier_path_terms`<br>`build_consistency_source_text`<br>`postprocess_mechanism_extraction` |
| `src/psk_tmd/corpus/pair_band_alignment.py` | `is_band_offset_eligible`<br>`validate_band_offset_eligibility`<br>`validate_band_record_pair`<br>`calculate_mediated_band_difference`<br>`build_pair_band_alignment` |
| `src/psk_tmd/corpus/pair_extraction.py` | `PairCandidate`<br>`PairExtractionResult`<br>`deduplicate_formulas`<br>`extract_psk_formulas`<br>`extract_tmd_formulas`<br>`has_heterojunction_context`<br>`has_primary_study_context`<br>`is_explicit_pair_link`<br>`score_pair_candidate`<br>`extract_raw_pair_candidates`<br>`consolidate_pair_candidates`<br>`select_primary_pair_candidate`<br>`extract_pair_candidates` |
| `src/psk_tmd/corpus/pair_label_review.py` | `accept_pair_mechanism_label`<br>`mark_pair_mechanism_label_uncertain`<br>`exclude_pair_mechanism_label`<br>`review_pilot_labels` |
| `src/psk_tmd/corpus/passages.py` | `PassageCategory`<br>`RelevantPassage`<br>`split_into_paragraphs`<br>`build_keyword_pattern`<br>`is_bet_context`<br>`find_matched_terms`<br>`select_page_passages`<br>`select_section_passages`<br>`select_relevant_passages` |
| `src/psk_tmd/corpus/pdf_text.py` | `extract_pdf_text` |
| `src/psk_tmd/corpus/sections.py` | `SectionedTextBlock`<br>`strip_heading_prefix`<br>`detect_section_heading`<br>`assign_pdf_block_sections`<br>`classify_xml_section` |
| `src/psk_tmd/corpus/storage.py` | `save_model_list`<br>`load_model_list`<br>`validate_pilot_directory`<br>`load_pilot_tables`<br>`get_record_ids`<br>`require_foreign_key`<br>`validate_pilot_relationships` |
| `src/psk_tmd/corpus/xml_text.py` | `get_local_tag`<br>`get_element_text`<br>`get_section_title`<br>`find_top_level_sections`<br>`extract_xml_text` |
| `src/psk_tmd/corpus/access/__init__.py` | None (configuration/constants/imports or empty initializer) |
| `src/psk_tmd/corpus/access/acquisition_blockers.py` | `AcquisitionBlockerType`<br>`AcquisitionBlocker`<br>`AcquisitionBlockerAssessment`<br>`build_blocker`<br>`assess_acquisition_blockers` |
| `src/psk_tmd/corpus/access/acquisition_decision.py` | `AcquisitionDecision`<br>`AcquisitionDecisionResult`<br>`resolve_acquisition_decision` |
| `src/psk_tmd/corpus/access/builders.py` | `build_access_id`<br>`build_initial_access_record`<br>`build_initial_access_records`<br>`build_access_records_from_selection` |
| `src/psk_tmd/corpus/access/combined_policy.py` | `CombinedPolicyStatus`<br>`CombinedPolicyResolution`<br>`index_provider_evidence_by_scope`<br>`resolve_combined_tdm_status`<br>`resolve_boolean_permission`<br>`resolve_automated_access_status`<br>`collect_provider_conditions`<br>`build_combined_policy_resolution` |
| `src/psk_tmd/corpus/access/credentials.py` | `CredentialReadiness`<br>`read_environment_secret`<br>`check_elsevier_api_key`<br>`get_elsevier_api_key` |
| `src/psk_tmd/corpus/access/elsevier_api_client.py` | `ElsevierAPIResponse`<br>`build_ssl_context`<br>`normalize_content_type`<br>`parse_content_length`<br>`detect_xml`<br>`detect_full_text`<br>`classify_entitlement`<br>`fetch_elsevier_article` |
| `src/psk_tmd/corpus/access/elsevier_api.py` | `ElsevierArticleAPIRequest`<br>`normalize_elsevier_doi`<br>`build_elsevier_article_doi_endpoint`<br>`build_elsevier_full_text_url`<br>`build_elsevier_article_api_request` |
| `src/psk_tmd/corpus/access/evidence.py` | `AccessEvidenceType`<br>`AccessEvidenceSource`<br>`AccessEvidenceRecord` |
| `src/psk_tmd/corpus/access/license_policy.py` | `build_license_basis_text`<br>`resolve_license_tdm_status`<br>`resolve_local_copy_permission`<br>`resolve_redistribution_permission`<br>`build_license_policy_assessment` |
| `src/psk_tmd/corpus/access/license.py` | `NormalizedLicenseType`<br>`NormalizedLicense`<br>`normalize_license_token`<br>`extract_license_version`<br>`classify_normalized_license`<br>`build_normalized_license_name`<br>`normalize_license` |
| `src/psk_tmd/corpus/access/location.py` | `AccessLocationType`<br>`AccessLocationClassification`<br>`normalize_hostname`<br>`is_publisher_hostname`<br>`classify_access_location` |
| `src/psk_tmd/corpus/access/models.py` | `AccessStatus`<br>`AcquisitionRoute`<br>`TDMStatus`<br>`FullTextFormat`<br>`AccessRecord` |
| `src/psk_tmd/corpus/access/oa_eligibility.py` | `OAAcquisitionMode`<br>`OAPreferredSource`<br>`OAEligibilityResolution`<br>`resolve_preferred_source`<br>`normalize_policy_status`<br>`resolve_oa_eligibility` |
| `src/psk_tmd/corpus/access/openalex_resolution.py` | `get_evidence_by_type`<br>`get_single_evidence`<br>`normalize_oa_status`<br>`propose_openalex_resolution` |
| `src/psk_tmd/corpus/access/openalex_runner.py` | `OpenAlexAccessCallResult`<br>`OpenAlexAccessRunResult`<br>`run_openalex_access_lookups` |
| `src/psk_tmd/corpus/access/openalex.py` | `build_openalex_doi_url`<br>`fetch_openalex_work`<br>`get_open_access`<br>`get_best_oa_location`<br>`get_location_source_name`<br>`get_location_url`<br>`build_oa_status_evidence`<br>`build_location_evidence`<br>`build_license_evidence`<br>`build_version_evidence`<br>`build_openalex_access_evidence`<br>`resolve_openalex_evidence` |
| `src/psk_tmd/corpus/access/policy_evidence.py` | `PolicyProviderType`<br>`PolicyScope`<br>`PolicyDecision`<br>`PolicyEvidenceRecord` |
| `src/psk_tmd/corpus/access/policy.py` | `PolicyBasisType`<br>`AIUseStatus`<br>`TDMPolicyAssessment` |
| `src/psk_tmd/corpus/access/provider.py` | `ProviderType`<br>`ProviderIdentification`<br>`normalize_provider_text`<br>`normalize_provider_hostname`<br>`match_provider_from_name`<br>`match_provider_from_hostname`<br>`get_provider_hostname`<br>`build_provider_identification`<br>`identify_provider` |
| `src/psk_tmd/corpus/access/resolution.py` | `AccessResolutionResult`<br>`validate_evidence_linkage`<br>`get_evidence_ids`<br>`build_access_resolution_result` |
| `src/psk_tmd/corpus/access/route_proposal.py` | `AcquisitionRouteProposal`<br>`propose_acquisition_route` |
| `src/psk_tmd/corpus/access/route_refinement.py` | `RouteRefinementBasis`<br>`RouteRefinementResult`<br>`select_stable_source_url`<br>`refine_acquisition_route` |
| `src/psk_tmd/corpus/access/url_verification.py` | `URLVerificationResult`<br>`build_ssl_context`<br>`normalize_content_type`<br>`parse_content_length`<br>`detect_pdf`<br>`detect_html`<br>`verify_url` |
| `src/psk_tmd/corpus/access/verified_resolution.py` | `VerifiedAccessProposal`<br>`resolve_final_route`<br>`build_verified_access_proposal` |
| `src/psk_tmd/corpus/acquisition/__init__.py` | None (configuration/constants/imports or empty initializer) |
| `src/psk_tmd/corpus/discovery/__init__.py` | None (configuration/constants/imports or empty initializer) |
| `src/psk_tmd/corpus/discovery/association.py` | `DiscoveryAssociationResult`<br>`detect_title_association`<br>`resolve_association_status` |
| `src/psk_tmd/corpus/discovery/candidates.py` | `DiscoverySourceRank`<br>`DiscoveryCandidate`<br>`group_discovery_hits`<br>`get_unique_values`<br>`build_source_ranks`<br>`build_discovery_candidate`<br>`build_discovery_candidates` |
| `src/psk_tmd/corpus/discovery/crossref.py` | `clean_crossref_abstract`<br>`get_first_text_value`<br>`get_crossref_year`<br>`format_crossref_author`<br>`get_crossref_authors`<br>`build_crossref_discovery_record`<br>`build_crossref_discovery_records`<br>`build_crossref_url`<br>`fetch_crossref_items`<br>`discover_crossref_records` |
| `src/psk_tmd/corpus/discovery/deduplication.py` | `normalize_title_key`<br>`get_doi_group_key`<br>`get_title_group_key`<br>`get_discovery_group_key`<br>`group_discovery_records`<br>`select_preferred_text`<br>`merge_authors`<br>`select_year`<br>`select_open_access_status`<br>`merge_discovery_group`<br>`deduplicate_discovery_records` |
| `src/psk_tmd/corpus/discovery/execution_plan.py` | `QueryExecutionItem`<br>`is_pilot_query`<br>`select_pilot_queries`<br>`build_execution_plan` |
| `src/psk_tmd/corpus/discovery/material_signals.py` | `MaterialSignalResult`<br>`normalize_material_text`<br>`find_matched_terms`<br>`find_abo3_formulas`<br>`find_known_perovskite_formulas`<br>`detect_material_signals` |
| `src/psk_tmd/corpus/discovery/models.py` | `normalize_optional_text`<br>`normalize_doi`<br>`DiscoveryRecord` |
| `src/psk_tmd/corpus/discovery/openalex.py` | `get_openalex_doi`<br>`get_openalex_authors`<br>`get_openalex_journal`<br>`get_openalex_publisher`<br>`reconstruct_openalex_abstract`<br>`get_openalex_oa_status`<br>`get_openalex_landing_page`<br>`build_openalex_discovery_record`<br>`build_openalex_discovery_records`<br>`build_openalex_url`<br>`fetch_openalex_items`<br>`discover_openalex_records` |
| `src/psk_tmd/corpus/discovery/query_strategy.py` | `DiscoveryQuery`<br>`normalize_query_text`<br>`build_query_text`<br>`build_query_family`<br>`build_default_discovery_queries` |
| `src/psk_tmd/corpus/discovery/runner.py` | `DiscoveryHit`<br>`DiscoveryRunResult`<br>`fetch_crossref_records`<br>`fetch_openalex_records`<br>`get_source_fetchers`<br>`build_discovery_hits`<br>`run_discovery_plan` |
| `src/psk_tmd/corpus/discovery/screening.py` | `DiscoveryScreeningStatus`<br>`DiscoveryScreeningResult`<br>`normalize_screening_text`<br>`build_screening_text`<br>`build_material_text`<br>`find_matched_terms`<br>`find_case_sensitive_formulas`<br>`resolve_screening_status`<br>`screen_discovery_record`<br>`screen_discovery_records` |
| `src/psk_tmd/corpus/discovery/selection.py` | `DiscoveryCandidateSelection`<br>`select_discovery_candidates` |
| `src/psk_tmd/materials/__init__.py` | None (configuration/constants/imports or empty initializer) |
| `src/psk_tmd/ml/__init__.py` | None (configuration/constants/imports or empty initializer) |

## Final verification evidence

Static verification after report creation returned:

```text
source_map_rows=79
test_map_rows=77
verified_source_test_files=156
source_test_sha256_mismatches=0
missing_source_test_files=0
unique_current_paths=156
unique_proposed_canonical_paths=156
```

The proposed canonical mapping has no path collisions. Source moves/retained: 26/53. Test moves/retained: 28/49. SHA-256 values captured during source/test inspection were compared with the final files; all 156 were unchanged. This is an integrity comparison, not a test run.

Stage 1 report SHA-256 before/after final verification:

```text
B04617CB0215E8379EAC82322FF1FABBB701D8D3C5630F60C71AF63AFD58D5D1
```

`git diff --name-only` returned no output (exit 0): no tracked changes. Final `git status --short --branch --untracked-files=all` (exit 0):

```text
## main...origin/main [ahead 1]
?? docs/codex/refactor_audit/01_repository_baseline.md
?? docs/codex/refactor_audit/02_source_test_dependencies.md
```

Stage 1 was already untracked at task start. Stage 2 is the only file created by this task. No tests, project scripts, live calls, refactoring or Stage 3 actions were executed. Stop for human review.


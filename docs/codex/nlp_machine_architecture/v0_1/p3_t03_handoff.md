# P3-T03 | Scientific resolution design handoff · v0.1

## 1. Scope and reading order

Researcher checkpoint 6a3674de838d8496ed33ae509a59307ce700b7ca. Phase 3 is in progress with two of four packages accepted with limitations. The researcher's subsequent authorization governs over earlier checkpoint timing. This proposal implements documentation only. No acceptance, experimental performance or release follows.

- **R** [Scientific resolution](scientific_resolution_architecture.md) takes reader outputs through entity alternatives, preparation, context and measurement attribution.
- **I** [Evidence integration](scientific_evidence_integration.md) separates shared event identity from assertion compatibility, then defines scoped operational requests.
- **U** [Mechanism and review](mechanism_review_and_uncertainty.md) specifies evidence bundles, uncertainty, effective views, prediction isolation and synthetic tests.
- **H** This handoff maps the design to repository interfaces and records the decisions requested.

Set the execution plane in U §5 before acquiring any inputs. Only the operational plane can consume historical corrections. The blind path terminates in sealed predictions including abstentions.

## 2. Inspection and reuse map

Read directly in this directory: unified_architecture.md, scientific_data_contracts.md, architecture_decisions.md, p3_t01_handoff.md, multimodal_extraction_architecture.md, modality_reader_contracts.md, extraction_backend_strategy.md and p3_t02_handoff.md. In docs/codex consulted PROJECT_MEMORY_INDEX.md, CHAT_HANDOFF.md, PROJECT_CONTEXT.md, CURRENT_STATE.md, WORKFLOW_PROTOCOL.md, SCIENTIFIC_RULES.md, DECISION_REGISTER.md and history/PHASE2_ACCEPTANCE_RECEIPT.md. A01–A08 and M01–M06 stand with the supplied M04/M06 qualifications.

Source paths below are relative to src/psk_tmd. C means corpus and E means corpus/extraction. REUSE preserves the named implementation. EXTEND describes future adapters or additive records. NEW denotes a proposed capability only.

| Source and inspected surface | Disposition and boundary |
|---|---|
| common/identifiers.py EntityPrefix, make_sequential_id and common/models.py PaperRecord, ExtractionRecord | REUSE assigned keys. NEW durable candidate and revision crosswalk in R §1. |
| common/models.py PSKDescription, TMDDescription, HeterostructureDescription, PairRecord, SampleSeries, ExperimentalSample | EXTEND via accepted subject extension for pure controls and unknown components. Existing ExperimentalSample requires both components even though pair_id is optional. |
| common/models.py SynthesisRecord, PhotocatalyticTest | EXTEND with step dependencies, field applicability and run identity. |
| common/models.py DisagreementRecord, MechanismAssessment, MechanismEvidence, PairMechanismLabel, MaterialBandRecord, PairBandAlignmentRecord and common/constants.py MechanismLabel, ChargeTransferClass | REUSE eligible scoped projections and vocabularies. EXTEND evidence and disagreement links separately. |
| E/evidence.py SourceLocation, CandidateLink, EvidenceObservation, validate_evidence_collection | REUSE compatible observations. EXTEND native anchors and resolution history alongside limited link states. |
| E/pair_extraction.py extract_pair_candidates, select_primary_pair_candidate and C/band_material_assignment.py normalize_formula_text, build_formula_variants, assign_band_claim_to_material | REUSE candidate clues. Primary selection cannot collapse variants. Ambiguous band ownership can remain unassigned. |
| C/band_claim_context.py classify_band_claim_context, C/band_reference.py convert_potential_to_nhe, convert_vacuum_energy_to_nhe and C/material_band_record_builder.py resolve_unique_property_claim, resolve_record_reference_scale, build_material_band_record | REUSE only with attributable material and justified scale/context. Preserve competing claims. |
| E/mechanism.py extract_mechanism_candidates, classify_characterization_role, score_mechanism_claim and E/mechanism_postprocess.py find_evidence_anchor_block, complete_mechanism_evidence, postprocess_mechanism_extraction | REUSE candidate and anchor assistance. NEW subject-specific evidence assembly. No classifier authority. |
| E/quantitative_qc.py classify, assess, comparable_fits and E/derived_validation.py FORMULAS, validate_derivation | REUSE origin, compatibility and reproducibility checks within scope. |
| E/scientific_rules.py from_evidence, evaluate_evidence, evaluate and E/scientific_validation.py historical, parents, consume | REUSE operation boundary. EXTEND caller-side dependency closure and revision checks for new contracts. |
| E/qc_overlay.py build_overlay, Overlay.effective, reviewed_scope, validate_operation, require_assertion_use, require_no_hold | REUSE approved views and vetoes in historical processing only. |
| E/qc_rules_v1.py semantics, plan, E/qc_effects_v1.py project_tables, record_edits, scope_effect and E/batch07_qc.py assertion_sources, proposal | REUSE through the trusted overlay. Exclude answer-bearing modules from blind dependencies. |
| Repository scripts/validate_scientific_extraction.py validate, bind, operational, metric_unit_compatibility, operation_guard and mechanism_guards outputs | REUSE applicable guards. Diagnostics cannot authorize operations. |

## 3. Proposed choices for joint researcher review

| ID | Choice | Benefit and cost |
|---|---|---|
| R01 | Persist typed, revisioned alternative edges in local indexed records | Reversible joins without a graph service. Requires stable key allocation and invalidation. |
| R02 | Bind preparation and test context field by field with explicit applicability | Avoid sibling contamination. Sparse methods produce scoped gaps. |
| R03 | Group by event before comparing individual assertions | Prevent double counting and preserve conflicts. Unidentified repeats remain ineligible for pooling. |
| R04 | Require dependency closure and current Phase 2 guards on every operational projection | Prevent renamed or cached bypasses. Missing lineage can block useful operations. |
| R05 | Keep evidence bundles and scoped review revisions separate from labels and release | Supports disagreement and replay at the cost of explicit review work. |
| R06 | Provision blind resolution from an allowlist before startup and seal a complete prediction ledger | Protect evaluation integrity. Shared code needs import and resource isolation. |

These choices refine accepted decisions. No amendment to the prior packages or new scientific policy is proposed.

## 4. Design acceptance matrix

| Criterion | Assessment | Exact design sections |
|---|---|---|
| AC-01 Repository grounding | SUPPORTED | H §2 |
| AC-02 Relationships and identity | SUPPORTED | R §§1–2 |
| AC-03 Materials, samples and controls | SUPPORTED | R §3 |
| AC-04 Synthesis attribution | SUPPORTED | R §4 |
| AC-05 Context and independence | SUPPORTED | R §5 |
| AC-06 Measurement attribution and semantics | SUPPORTED | R §6 and I §3 |
| AC-07 Cross-modal integration | SUPPORTED | I §§1–2 |
| AC-08 Normalization and derivation | SUPPORTED | I §§4–5 |
| AC-09 Mechanism and ML separation | SUPPORTED | U §§1–2 |
| AC-10 Conflict, uncertainty and review | SUPPORTED | I §2 and U §§3–4 |
| AC-11 Operational inheritance | SUPPORTED | I §§4–5 and U §4 |
| AC-12 Blind resolution | SUPPORTED | U §5 |
| AC-13 Algorithms, fixtures and implementation boundaries | SUPPORTED | R §§2–6, I §4, U §6 and H §5 |

## 5. Remaining boundaries and continuation

Phase 4 would need local typed indexes and native anchors, provenance-preserving joins, dependency traversal, review replay, isolated execution and independent fixture oracles. Keep per-work indexes bounded, spill or checkpoint by source revision, and mark budget-truncated candidate sets incomplete. Never resolve a unique winner from truncated search. Invalidated descendants must be rebuilt before use. No new dependency selected.

P3-T04 should specify stage inputs, restart boundaries, resource ceilings, invalidation and acceptance gates for those units. Include separate planning for log axes, multiple series, overlap, bars and automated component discovery beyond verified linear points. Carry unsupported regions through coverage and review. Require blind access-denial and sealed-ledger tests before benchmark use.

Only documentation and targeted source inspection were performed. No runtime enforcement, benchmark independence, scientific accuracy or generalization was demonstrated. No Git, tests, validators, extraction, scientific sources, historical modifications or checkpoint refresh. Researcher review of R01–R06 and separate authorization precede continuation.

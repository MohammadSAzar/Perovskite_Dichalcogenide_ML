# P3-T01 · Independent review handoff

## 1. Scope and authority

Researcher-authorized architecture design at main `6a3674de838d8496ed33ae509a59307ce700b7ca`. Transferred receipts establish clean synchronized status, local mirror 6a3674d_r1 installed, 17 Project files reported synchronized and limited 7/7 updated-file readback. Phase 1 and Phase 2 closed with limitations. Researcher results of 66 focused passes (8.16s) and 1382 full passes, one skip, known First34 warning, zero failures (30.22s) apply to the accepted implementation. No rerun or inference of extraction accuracy.

Phase 3 authorization supersedes dated pending wording in active guidance and the previous receipt. The roadmap's historical Batch07 outstanding count describes the earlier position. The 18 current dispositions are FINAL under Phase 2 authority. Preserve the roadmap and dated receipts.

Package map:

- [Unified architecture](unified_architecture.md) defines twelve ports, the operational path, failure accounting and separation of blind scoring.
- [Scientific contracts](scientific_data_contracts.md) maps native entities to typed extensions and defines scope, optionality, multiplicity, provenance and lifecycle.
- [Architecture decisions](architecture_decisions.md) records alternatives, inherited restrictions and future approvals.
- This handoff records evidence, review criteria and continuation boundaries.

## 2. Source map and limits of inspection

Paths below are repository relative. This is a focused source and accepted-evidence synthesis. Symbol inspection does not certify runtime compatibility.

| Source | Relevant interface or governing scope |
|---|---|
| docs/codex/PROJECT_MEMORY_INDEX.md, CHAT_HANDOFF.md, CURRENT_STATE.md, PROJECT_CONTEXT.md, WORKFLOW_PROTOCOL.md | Active knowledge precedence, scope, limitations and human-assisted execution. All five under docs/codex/. |
| docs/codex/APPROVED_ROADMAP.md, SCIENTIFIC_RULES.md, DECISION_REGISTER.md and history/PHASE2_ACCEPTANCE_RECEIPT.md | Phases 3–5 boundaries, DR-006 vocabulary, scoped authority and approval evidence. Paths relative to docs/codex/. |
| docs/label_dataset_schema_v0.1.md and docs/label_dataset_schema_v0.2.md | Missingness and historical label-data purpose. Legacy binary terminology cannot determine active ML targets. |
| src/psk_tmd/common/models.py and identifiers.py | PaperRecord, PSKDescription, TMDDescription, HeterostructureDescription, PairRecord, PairMechanismLabel, SampleSeries, ExperimentalSample, SynthesisRecord, PhotocatalyticTest, MechanismAssessment, MechanismEvidence, DisagreementRecord, ExtractionRecord, EntityPrefix, make_sequential_id. |
| src/psk_tmd/corpus/documents/identity.py and document.py | DocumentIdentity and validators, DocumentBlock, DocumentPage, DocumentSection, DocumentTextResult. |
| src/psk_tmd/corpus/documents/pdf_text.py, xml_text.py and sections.py | extract_pdf_text, extract_xml_text, assign_pdf_block_sections and classify_xml_section. Format-specific text access and section classification. |
| scripts/validate_scientific_extraction.py | validate, metric_unit_compatibility, bind and operational inside validate, operation_guard and mechanism_guards. Legacy source diagnostics remain separate. |

Under `src/psk_tmd/corpus/extraction/`:

| Interface | Reuse and boundary |
|---|---|
| passages.py — select_page_passages, select_section_passages, select_relevant_passages | Candidate routing. Passage selection cannot certify completeness. |
| evidence.py — SourceLocation, CandidateLink, AxisCalibration, GraphReading, EvidenceObservation, validate_evidence_collection | Retain native required fields and parent checks. SourceLocation requires PDF identity. |
| pdf_evidence.py — verified_pdf, region_text, discover_tables, extract_table, figure_annotation, text_figure_assertion, linear_coordinate, digitize_point | Bounded table layouts, labels and calibrated points. Logarithmic or unknown axes require review. No fully automatic discovery guarantee. |
| qc_overlay.py — build_overlay, Overlay.effective, reviewed_scope, validate_operation, final_dispositions | Historical authority and scoped holds. No blind extraction answers. |
| qc_rules_v1.py — semantics, plan, UNBOUND. qc_effects_v1.py — project_tables, record_edits, scope_effect. batch07_qc.py — assertion_sources, proposal | Existing case-specific logic stays inside the approved historical path. A proposal alone carries no approval. |
| quantitative_qc.py — classify, assess, comparable_fits. derived_validation.py — FORMULAS, validate_derivation | Origin and bounded compatibility/arithmetic advisories. |
| scientific_rules.py — from_evidence, evaluate_evidence, evaluate, conditions, composition, metric | Evidence binding and operation-specific rules. No alternate direct use of private helpers. |
| scientific_validation.py — historical, parents, consume | Reserved identity detection, effective dependency resolution and restrictions for supported inputs. Future joins require persistent parent lineage. |

Phase 1 references reused from accepted receipts: `data/interim/corpus/consolidated_inventory_v0_1/corpus_inventory.json` and `findings_register.json`. Use inventory evidence for registration and screening. Carry forward FND-011/GAP-01 attribution, FND-012/GAP-02 decision scope, FND-013/GAP-09 derivations and FND-014/GAP-10 label separation. Historical SCH-08 and SCH-19 motivate explicit projection and decision records. These are scoped safeguards. No corpus, workbook, Git, mirror, regression or inventory reinspection.

## 3. Acceptance checklist

A = unified_architecture.md, C = scientific_data_contracts.md, D = architecture_decisions.md, H = this handoff. Ratings concern design support. No proposed component has been experimentally verified here.

| Criterion | Assessment | Evidence |
|---|---|---|
| 1 Repository grounding | SUPPORTED | H §2, C §§2–4 |
| 2 Boundaries and dependencies | SUPPORTED | A §§1–3 |
| 3 Required scientific domains | SUPPORTED | C §§2–4 |
| 4 Identity, granularity, provenance and uncertainty | SUPPORTED | C §§1–5 |
| 5 Historical versus general extraction | SUPPORTED | A §§3,5 and D §2 |
| 6 Guard bypass prevention in proposed consumers | SUPPORTED | A §3 mandates vetoes, dependency closure and stale-result denial. Implementation proof remains future work. |
| 7 Existing capability reuse | SUPPORTED | H §2 and C §§2–4 |
| 8 Unsupported capabilities identified | SUPPORTED | A §§2–4 and H §4 |
| 9 Benchmark leakage boundaries | SUPPORTED | A §5 and D §1 A07 |
| 10 Phase 4 decomposability | SUPPORTED | A §2, C §§1–5 and H §4 |
| 11 No scientific authority inferred | SUPPORTED | D §§2–3 and A §3 |

## 4. Risks and continuation

For later implementation, each port needs a positive fixture, an abstention, a malformed or missing dependency and a replay check. Contract-level integration cases must include an unpaired control, an SI revision mismatch, a partial table, a withheld operand behind an alias, a stale guard after a decision change, conflicting mechanisms and a split-contaminated run. Verify coverage and trace preservation, including when no scientific output is usable.

The present code cannot guarantee mandatory enforcement in unbuilt consumers. Missing typed context, incomplete SI links, graphical calibration limits, new identifier allocation and benchmark exposure remain explicit design constraints. See D §3 for decisions requiring approval before implementation or release.

Recommended next bounded task after researcher review: P3-T02 modality design. Specify region discovery and reader behavior for text, table, printed labels, calibrated graph series and SI, including evidence, failure and resource contracts. Leave detailed entity/context resolution to P3-T03 and orchestration and sequencing to P3-T04. No new extraction, code, migration, dependencies, benchmark selection or checkpoint operation is part of this package.

# Phase 3 architecture review | P3-T04 v0.1

## 1. Position and repository anchors

Researcher-reported checkpoint 6a3674de838d8496ed33ae509a59307ce700b7ca. Phase 3 IN_PROGRESS, three of four packages accepted with limitations. Researcher authorization supersedes earlier NOT_STARTED timing in current state and the Phase 2 receipt. The roadmap's historical Batch07 outstanding count is superseded by final Phase 2 dispositions. Neither changes the roadmap's objectives. Phase 4 NOT_STARTED.

Read all twelve accepted v0_1 documents directly. Consulted PROJECT_MEMORY_INDEX, CHAT_HANDOFF, PROJECT_CONTEXT, CURRENT_STATE, APPROVED_ROADMAP Track A, SCIENTIFIC_RULES, WORKFLOW_PROTOCOL and history/PHASE2_ACCEPTANCE_RECEIPT under docs/codex. New package references:

- **O** [Execution](pipeline_orchestration_and_execution.md) defines control flow, durable state, retry and observability.
- **V** [Validation](pipeline_validation_and_isolation.md) defines authority, denial, custody and engineering gates.
- **P** [Plan](phase4_implementation_plan.md) assigns modules, tests, capability limits and stop points.
- **H** This handoff records inspection, traceability and proposed decisions.

Focused repository evidence below. Paths under src/psk_tmd use C = corpus and X = corpus/extraction. These are integration anchors, not evidence that the planned pipeline already exists.

|Inspected surface|Use|
|---|---|
|pyproject.toml setuptools src discovery, Python >=3.10, pytest tests/src configuration and requirements.txt|REUSE Python 3.10.11 target, Pydantic and PyMuPDF declarations. No new runtime requirement. Do not copy editable dependency declarations into blind environments.|
|common/config.py PROJECT_ROOT, DATA_DIR, INTERIM_DATA_DIR, RESULTS_DIR, LOGS_DIR and common/logging_utils.py setup_logging|EXTEND path and logging conventions with explicit private roots, structured events and redaction. Avoid repository defaults in B.|
|scripts/build_consolidated_inventory.py argparse, sorted finite UTF-8 JSON, validate and reporting|REUSE serialization convention only. NEW commit protocol, independent CLI and task journal.|
|C/documents/document.py DocumentBlock, DocumentPage, DocumentSection, DocumentTextResult and pdf_text.py/extract_pdf_text, xml_text.py/extract_xml_text|EXTEND into revision-scoped unit and region dispatch.|
|X/pdf_evidence.py ExtractionResult, discover_tables, extract_table, figure_annotation, digitize_point and X/evidence.py SourceLocation, CandidateLink, AxisCalibration, GraphReading, EvidenceObservation|REUSE under verified reader conditions. EXTEND via native companions and coverage records.|
|X/scientific_rules.py evaluate, evaluate_evidence, absolute rate units and imports, X/quantitative_qc.py assess, comparable_fits and derivation import|REUSE scientific checks. NEW adapter and dependency manifest.|
|X/scientific_validation.py historical, parents, consume and effective dependency processing, X/qc_overlay.py Overlay, build_overlay|REUSE historical controls within authorized scope. EXTEND consumer-side transitive traversal and stale-view rejection.|
|scripts/validate_scientific_extraction.py validate, operation_guard and mechanism_guards outputs, argparse and JSON display|REUSE applicable guards. NEW output authorization checks.|
|tests/corpus/extraction/test_scientific_validation.py invented observation fixture, script import and conversion assertions, adjacent QC, evidence and snapshot test names|REUSE focused pytest organization and independent expectations. NEW package tests in P §2.|

## 2. Roadmap and decision traceability

[Approved roadmap](../../APPROVED_ROADMAP.md) Phase 3 requires versioned contracts, modular implementation baseline and independent validation design. Task numbers below refer to proposed Phase 4 packages. Gate IDs refer to V §4. GAP references denote architecture coverage only.

|Roadmap objective / earlier gap|Accepted intent|Design chain → T04|Phase 2 obligation|Task / gates|
|---|---|---|---|---|
|Document identity, provenance, GAP12 compatibility|A01 modular Python, A02 reversible identities, M01 unit ledger first, M02 native fragments and offsets|scientific_data_contracts §§1–2 → modality_reader_contracts §§1–3 → scientific_resolution_architecture §1 → O §§1–2|Keep originals, typed owners and snapshot IDs|01–02 / G01–03,07|
|Multimodal baseline, GAP07 numerical attribution|A03 replaceable readers, M03 layout, assistance and confirmation separated, M04 verified linear points initially|unified_architecture §2 → multimodal_extraction_architecture §§2–6 → scientific_evidence_integration §§1–3 → P §3|Compatible evidence only, no quantitative release|02–03 / G03–10|
|Identity, preparation, conditions, GAP04 synthesis and GAP01 attribution|A04 explicit candidate resolution, R01 typed revisioned alternatives, R02 field-specific applicability|scientific_data_contracts §3 → modality_reader_contracts §1 → scientific_resolution_architecture §§2–6 → O §1|No forced sample, test or component join|03 / G08–09|
|Units, derivations and conflicts, GAP09|A05 shared operational boundary, R03 event before assertion comparison, R04 full current dependency closure|unified_architecture §3 → modality_reader_contracts §3 → scientific_evidence_integration §§1–5 → V §2|Quantitative holds and guard vetoes survive projections|01,03–04 / G10–13|
|Review, mechanisms, GAP02 and GAP10|A06 immutable sources and versioned views, R05 scoped reviews separate from labels and release|scientific_data_contracts §4 → modality_reader_contracts §4 → mechanism_review_and_uncertainty §§1–4 → V §§1–2|Approved overlay, limited review authority, null unresolved ML|03–04 / G12–13|
|Modular execution and documentation, GAP12|A08 bounded resumable operation, M05 one terminal per request with attempt history|architecture_decisions §1 → modality_reader_contracts §5 → scientific_evidence_integration §4 → O §§2–4|Revalidate changed authority without rewriting evidence|01,04 / G14–15|
|Independent validation|A07 separate prediction and scoring, M06 seal before historical integration, R06 isolate before startup through sealing|unified_architecture §5 → extraction_backend_strategy §§3–4 → mechanism_review_and_uncertainty §§5–6 → V §§3–4|Exclude answer-bearing QC from B entirely|05 / G16–17|

Prior acceptance maps are p3_t01_handoff §3, p3_t02_handoff §4 and p3_t03_handoff §4. All twenty decisions remain in force. M04 expansion and explicit coverage losses are in P §3. B isolation starts before any reader or resolver, even when using a common stage specification.

## 3. Decisions proposed for researcher approval

|ID|Proposal and tradeoff|
|---|---|
|O01|One profile per admitted process and independent blind custody. Extra provisioning prevents accidental answer access.|
|O02|Immutable partition objects with JSON commits and separate attempt history. Local recovery is simple but requires disk budgets.|
|O03|Invalidate by consumed fields, alternatives and authority. Rebuild a broader scope when dependency completeness is uncertain.|
|O04|Require current operational proof at use and publication. Hold unsupported native views even when parsing succeeded.|
|O05|Start sequentially and calibrate local budgets. Track automation, confirmation and adjudication separately.|
|O06|Adopt five vertical development packages and 17 gates with explicit capability dispositions. Avoid a foundation-only milestone.|

Approval of a design does not provision a Windows account, approve dependencies, accept a future coverage loss or authorize scientific release.

## 4. Design assessment

|Criterion|Assessment|Section|
|---|---|---|
|AC-01 Repository grounding|SUPPORTED|H §1|
|AC-02 Dependency model|SUPPORTED|O §§1,3|
|AC-03 Execution and authority|SUPPORTED|V §1|
|AC-04 Artifact identities|SUPPORTED|O §2|
|AC-05 Restart and invalidation|SUPPORTED|O §3|
|AC-06 Local resource bounds|SUPPORTED|O §4|
|AC-07 Automation and observability|SUPPORTED|O §4|
|AC-08 Operational guards|SUPPORTED|V §§2,4|
|AC-09 Isolation and denial design|SUPPORTED|V §§3–4|
|AC-10 Validation gates|SUPPORTED|V §4|
|AC-11 Bounded packages|SUPPORTED|P §§1–2|
|AC-12 Capability roadmap|SUPPORTED|P §3|
|AC-13 Decision preservation|SUPPORTED|H §2 and V §2|
|AC-14 Roadmap and gaps|SUPPORTED|H §2|
|AC-15 Implementation entry|SUPPORTED|P §2 P4-T01 and H §5|

## 5. Closure recommendation and limits

Prior accepted design assessments total 36/36. This proposal adds 15 design criteria, giving 51/51 addressed at specification level only. Recommend ACCEPTED_WITH_LIMITATIONS for T04 and subsequent researcher consideration of CLOSED_WITH_LIMITATIONS for Phase 3. Neither decision is taken here. No essential contradiction or amendment identified.

The architecture supports starting P4-T01 after approval without another design phase. Unknown workstation ceilings, process isolation, complete dependency lineage and hard modality coverage remain engineering risks. An ordinary shared Windows user is insufficient for independent evaluation. Lack of a demonstrably restricted environment blocks G16 and independent claims, not synthetic slice development. Optional backend adoption and actual deferrals require researcher review. No benchmark thresholds or accuracy claims.

Checks limited to local document and interface inspection and new-file metadata. No runtime, scientific source inspection, Git, validators, tests, dependency changes or PPKS refresh. The commands in P §2 are future researcher commands only. Stop for independent review and explicit Phase 4 authorization.

# Unified scientific extraction architecture · v0.1

P3-T01 design proposal for independent review. No runtime, policy or data change. [Contracts](scientific_data_contracts.md) define the ports below. [Decisions](architecture_decisions.md) explain tradeoffs. [Handoff](p3_t01_handoff.md) inventories the source interfaces and acceptance evidence.

## 1. One pipeline, separate evidence and authority

The unit of scheduling is a registered document revision within a canonical work. The unit of science is a scoped assertion about an entity or relationship. A file, a detected cell, an observation, an independent experiment and an eligible training example all have different identities. Start from the 51-work reconciliation inventory. Keep screening, availability, permission and completeness separate. Accept new registry entries through the same port. Never fix an extractor's expected output count to this corpus.

```mermaid
flowchart TD
 A[Work registry and access scope] --> B[Document revision and region inventory]
 B --> C[Text / tables / graphs / SI adapters]
 C --> D[Immutable candidates and source anchors]
 D --> E[Entities and candidate links]
 E --> F[Context bindings and conflicts]
 F --> G[Operation request with operands]
 G --> H[Phase 2 consume and validator guards]
 Q[Historical overlay and scoped decisions] --> H
 H --> I[Versioned technical results and restrictions]
 I --> J[Researcher review]
 J --> Q
 I --> K[Purpose-specific authorized projection]
 D --> L[Frozen blind predictions]
 L --> M[Independent scorer]
 N[Sealed reference and split] --> M
```

Arrows denote typed dependencies. Review produces a **new** view revision. Original assertions remain immutable. The blind branch is a separate run without access to Q, J, K or reference answers. A prediction can include candidate links and context proposed before historical correction. Section 5 defines permissible scoring.

## 2. Component ports

Each numbered component is a proposed Python boundary within the existing corpus package. Names in the reuse column are existing seams. Inputs name required dependencies. Outputs are records or references in the linked contracts. Every component returns a result envelope, including on failure.

| # / responsibility and limit | Input → output | Existing reuse → required extension | Abstention and provenance |
|---|---|---|---|
| 1 Register source, never grant access | registry + inventory + purpose → work, revision, source relation | PaperRecord, DocumentIdentity → eligibility and permission gate, SI ownership | Unknown clearance blocks affected processing. Keep metadata and decision source, version and digest. |
| 2 Discover structure, no value interpretation | permitted revision → regions, expected modality coverage | DocumentTextResult, assign_pdf_block_sections, discover_tables → region inventory across panels, captions, references and attachments | Mark unreadable regions and unsupported formats. Keep page/section coordinate space, method and input digest. |
| 3 Collect evidence, no identity assignment | regions + approved backend configuration → fragments and candidates | passages, extract_table, figure_annotation, text_figure_assertion, digitize_point → interchangeable readers and SI dispatch | Preserve unparsed cells, competing transcriptions, calibration failures and original location. No invented zeros. |
| 4 Unify observations, no adjudication | candidates + anchors → validated evidence graph | EvidenceObservation, validate_evidence_collection → native non-PDF and qualitative anchors | Quarantine invalid payloads. Keep source wording, IDs, method and graph diagnostics. Graph integrity alone cannot establish truth. |
| 5 Resolve candidate relationships, no representative sample | graph + scoped registry → entity references and candidate edges | CandidateLink, common models, accepted crosswalk → typed n-ary membership and control roles | Preserve ties as alternatives. Record supporting and rejecting anchors per edge. No formula-only joins. |
| 6 Bind experimental context, no inheritance by proximity | edges + conditions + source assertions → context bundle per observation | snapshot test/condition relations, from_evidence → evidence-backed applicability by run, stage and series | Missing or competing targets restrict that operation. Keep candidate IDs, field sources and rejected links. |
| 7 Plan transformations, no direct publication of calculated values | scoped bundle + ordered operands → operation request → guarded result from 8 | quantitative_qc, derived_validation, scientific_rules → typed request adapters and retained rounding metadata | No unsupported conversion or fit reconstruction. Keep original, proposed output, assumptions and operand order. |
| 8 Enforce scientific and QC restrictions, no release | request + overlay where historical + applicable extraction diagnostics → guard record | build_overlay, consume, validator → common consumer checks and version binding | Fail closed on missing dependency, context or guard. Store effective input references, reasons, rule version and QC trace. |
| 9 Track conflicts, never choose a preferred value automatically | assertions, edges or guard reasons → conflict groups and restriction links | DisagreementRecord, evidence conflicts → cross-modality assertion sets and scoped uncertainty | Retain all alternatives and locations. Detect before planning and after validation. A new conflict invalidates affected results. |
| 10 Review, no edits to historical data | conflicts + evidence + guard records → scoped decision or documented hold | Overlay.effective, reviewed_scope, Final P/Q and final dispositions → review packet for new sources | Record authority, rationale and exact fields. Unattributed decisions stay separate. Re-evaluate only dependent views. |
| 11 Materialize versioned outputs, no implied permission | immutable sources + scoped decisions + current guards + purpose → evidence, effective and permitted projections | ExtractionRecord and overlay views, validator diagnostics → output manifest and application checks | Keep restrictions in evidence views. Deny missing authorization or stale guards. Record exclusions and lineage for each output. |
| 12 Evaluate independently, never supply answers to extraction | frozen predictions + sealed work split and reference → scored matches, errors and abstentions | evidence IDs and regression fixtures supply interface examples only → independent scoring adapter | Reject overlaps and contaminated runs. Record split, reference version, matching policy and denominators. |

## 3. Operational call contract

Proposed local ports use Python 3.10 iterables of records or immutable references. A reader receives only an allowed revision, region and configuration. It emits zero or more fragments plus one terminal coverage record per requested region. A resolver returns candidates with evidence, even when no binding succeeds. A consuming adapter takes a named operation and explicit scoped input references. It returns a detached result and never writes an input. Record the contract version separately from library versions.

1. Resolve source identity and allowed purpose before opening content. A known SI dependency with no verified association creates a coverage gap. No speculative joins to other versions.
2. Stage raw evidence separately from proposed links. Validate identity uniqueness and parent closure. A missing foreign key remains an unresolved assertion. A conflicting key cannot be silently replaced by the last record in a dictionary.
3. For supported PDF evidence call `evaluate_evidence(operation, observations, contexts, **options)` with contexts indexed by observation_id. It validates the collection and binds source-supported sample/test/condition links. Preserve raw fields. For extraction dictionaries call `evaluate(operation, primary, *inputs, target_unit=None, overlay=...)` or `overlay.validate_operation(...)`. Both reach `scientific_validation.consume`. Do not call private rule internals.
4. Bind the approved overlay once per historical input revision via normal `build_overlay()`. Match reserved namespaces and overlay membership plus persisted lineage and the accepted crosswalk. Inspect every parent transitively before introducing aliases or new IDs. Require original-to-effective trace for reviewed dependencies. An unresolvable historical reference, missing overlay, ambiguous target, unsupported chain or identity mismatch restricts the dependent operation. Never retry as new evidence. New unrelated observations remain independently assessable.
5. Where a snapshot is consumed, require the extraction validator's matching measurement `operation_guard` and applicable `mechanism_guards` as additional vetoes. Match by paper, record, version and input identity, never row position. Missing, stale, contradictory or restricted applicable results deny that use. For native candidates without a snapshot, require the operation-specific consume result. Creating a projection cannot erase an applicable upstream guard.
6. Only SUPPORTED with no upstream veto permits a **technical** result for that exact operation. Bind results to inputs, context, target unit, rules and overlay revision. Recheck on changes. Preserve restricted evidence and reason codes. An exception is a recorded failure, never a success. Scientific approval, purpose authorization and ML eligibility require their own positive evidence. No release mechanism is created here.

| Operation | Supported intent and limits |
|---|---|
| preserve | Retain original assertions, missingness and conflicts. Never use as a gate for another operation. |
| attribute / mechanism | Test explicit scope or preserve interpretation layers. No automatic sample assignment, pair propagation, ML projection or researcher label inference. |
| normalize / convert | Scale like-basis composition fractions or supported hydrogen units only. Keep original precision, basis and uncertainty. |
| assess / compare / aggregate | Check compatibility, conditions and independent-run evidence. Aggregate is a permission check for technical compatibility only. It does not compute pooled statistics. |
| derive | Proposed output first, declared parents in order. Match same assay and context. Only an accepted formula and conditional arithmetic result may populate the calculated field. No inference of raw fit data. |
| other operations | Preserve request and reject unsupported use. Dataset, statistics and ML consumers must also check their own authorization. |

The current validator can retain favorable legacy completeness diagnostics alongside a restricted guard. Raw structural checks and low-level arithmetic are diagnostics. They cannot be used as alternate projection paths. Complete transitive lineage, stale-result rejection, non-PDF adapters and mandatory coverage in future consumers are design obligations, not claims about existing code.

## 4. Failure, resumption and resource limits

Use local files and existing Python dependencies. Process one document at a time by default, streaming regions and rendering only bounded crops. No default GPU, network, server, hosted inference or new dependencies. Record configured page, memory, pixel, duration and retry budgets. When exceeded, save the region reference and reason, then continue independent work. Optional OCR or model backends need approval, pinned versions, local resource limits and a record of nondeterminism.

Checkpoint each completed component by input content identifiers, parent output digests, configuration, contract and tool versions. Include review and policy revisions only where consumed. Stable ordering uses paper, document, region, local assertion key and revision. Separate run timestamps from content identity. Persist proposed local manifests and partitioned records atomically after reference checks. Resume verified partitions only. Invalid or interrupted partitions remain identifiable and cannot count as completed. A review change invalidates dependent operations and projections, never the original extraction.

For each requested region keep one terminal state: complete, partial, abstained, inaccessible, unsupported or failed. Retain emitted and rejected counts, diagnostics and source pointers. A complete region with no detected evidence differs from an unreadable one. Coverage reconciles requested units against these disjoint states. Report unresolved context, duplicate evidence and withheld uses separately. Keep content within applicable local access restrictions.

## 5. Independent evaluation boundary

Group canonical works with aliases, document versions, SI and shared-source duplicates before splitting. Keep a linked group in one partition. Record exposure to historical QC, rule tuning and reviewer assistance. Previously exposed groups are development or explicitly qualified challenge data unless independence is established. No benchmark selection here.

The prediction process receives permitted documents, opaque IDs and frozen extraction settings only. Exclude reviewed outcomes, case adapters, curated links, gold values and reference-derived prompts or caches. Seal candidate bytes, proposed links, abstentions, configuration and source versions before scoring. Historical operational guards may require the answer-bearing overlay. In that case score only the pre-overlay candidate task, keep operational reuse blocked, and report assisted effective-view assessment separately. Never disable a historical veto to obtain an export.

The independent scorer alone reads sealed reference annotations. Predeclare matching units, duplicate policy, tolerances, denominators, treatment of unscorable evidence and thresholds before evaluation. Report modality coverage, precision/recall, linkage, metric/unit and attribution errors, conflicts and abstention rates by work and task. Keep inaccessible sources and missing ground truth visible outside scorable denominators. No test receipt establishes corpus accuracy.

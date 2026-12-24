# Cross-source integration and scientific operations · v0.1

P3-T03 proposed contract. Inputs are [resolved slots and alternatives](scientific_resolution_architecture.md), immutable reader records, and purpose-specific policy. Output is a versioned evidence view and an operation-specific decision. No migration or release authorization.

## 1. Observation equivalence

Use a local inverted index keyed by work, assay candidate, subject, quantity family and explicit object references. Search both exact matches and incomplete-key alternatives. Missing keys cannot establish identity. Distinguish the physical mention, underlying observation and scientific assertion about it.

1. For each pair check verified source revision and work association. Resolve main/SI callouts by literal object, revision, caption and target evidence. A filename or common DOI does not establish version equivalence. If compatibility is unknown, keep a possible-correspondence edge. Preserve separate manuscript and published claims.
2. Compare subject scope, preparation branch, assay, condition stage, analyte/product, measurement method, signal, point/clock/cycle, statistical role, unit dimension, denominator and origin. Require a positive same-event anchor such as an explicit restatement of the same table cell, uniquely identified run/point or exact shared data reference. Compatible values alone cannot identify an event.
3. Classify relationships using the table. Preserve each mention, locator, literal unit and original precision. A relation to the same event never authorizes selecting a disputed value.

| Relation | Evidence and output |
|---|---|
| Same representation | Same revision, locator, span and scalar role read twice. Retain attempts, index once in that candidate revision. Different readings of one span trigger a transcription conflict. |
| Repeated reporting | Text explicitly restates a scoped table result or caption quotes the same measured point. Link one event to both mentions, count once for that event. |
| Complementary | Caption supplies conditions for a panel or SI identifies a method. Link only supported fields. A graphical estimate and printed value may describe one event while remaining different assertions. |
| Independent | Separate documented runs and independence evidence. Keep separate even if values coincide. A repeat scan or technical replicate gets its own point without automatic independence. |
| Conflicting | Mutually incompatible assertions about a common slot. Preserve competing readings and the shared scope. |
| Unresolved | Event, SI owner, version, context or precision is uncertain. Keep possible links. No pooling or deletion. |

Avoid transitive over-merging. Before joining an equivalence group require the same positive event key and pairwise compatibility with every member. A bridge mention with two possible events remains ambiguous. Keep same-event links when conflicting assertions are excluded from a value projection. If a comparison needs normalization, defer the comparison until §4 permits that operation. Never use a tentative conversion as evidence for its own parents.

## 2. Conflict construction and precedence

Group by (subject or candidate set, predicate, experimental scope, stage/point, basis, source revision relation). For each proposed group:

- Establish common applicability first. Different physical quantities, nominal versus measured composition and different test stages normally require separate slots. Disputed applicability creates an attribution conflict rather than an invented numerical discrepancy.
- Build explicit incompatibility edges with both source anchors and a reason. Distinguish inconsistent transcription, unit, value, identity, version, interpretation and scope. Compare like quantities using reported bounds and precision only when justified. Overlapping uncertainty is not proof of equality. If rounding convention or graph error is unknown, record comparison uncertainty. Never invent tolerance.
- Create a versioned DisagreementRecord-compatible group when two or more assertions compete. Retain pairwise reasons within each group. A connected component for review does not imply every pair conflicts. A single missing source gets a missingness diagnostic.
- Record status, affected field paths, downstream consumers, all alternatives and any scoped decision. Restrict only uses depending on the disputed field, subject to all existing broader vetoes. A decision about a transcription cannot resolve a scientific disagreement.
- Allow demonstrable replay of a source transcription to correct an extraction mistake in a new revision. Preserve a documented source correction, explicit override or researcher preference with scope. If source assertions themselves disagree, retain both. No modality hierarchy, averaging, maximum selection, voting by mentions or automatic latest-edition preference.

## 3. Metric compatibility and origins

Keep quantity_type, signal and method, original expression, original_unit, measurement_basis, normalization_basis, denominator, timing, uncertainty and provenance separate. For a request, first classify its origin using quantitative_qc.classify and scientific_rules.origin where applicable. Preserve raw origin assertions and flag conflicting classification. A historical derived flag alone is insufficient.

| Family | Required comparison checks and restriction |
|---|---|
| H2 | Distinguish amount, rate, mass-specific and area-specific activity. Require reaction product, time basis, actual mass or exposed area where applicable. No conversion of a cumulative point to a rate by assuming linear evolution. |
| Removal and products | Distinguish disappearance, reduction, conversion, degradation and product yield. Preserve species, analytical signal, baseline and adsorption stage. A concentration ratio is dimensionless. Percentage conversion requires a supported operation. |
| COD, TOC and spectra | Oxygen demand, carbon concentration and absorbance are separate signals. A shared percentage does not create equivalence. Require a supported calibration before a signal can stand for concentration. |
| Stability | Keep cycle number, endpoint metric, reference cycle and matched run protocol. Final removal percentage is neither relative retention nor relative loss. Require positive initial denominator and ordered endpoints. |
| Kinetics | Bind analyte, reaction, model, order, dimension, signal, interval, conditions and fit statistics. Use assess and comparable_fits. Unreported raw series prevents an independent reproduction claim. Retain the author parameter and assessment separately. |
| Photon efficiency | Keep AQE, internal and external quantum efficiency and solar-to-hydrogen distinct. Preserve product, wavelength, incident/absorbed basis, flux, irradiation, amount and electron stoichiometry. Never invent missing photons or route AQE through an unrelated formula. |
| Composition | Match material, component, fraction type, kind, stage and denominator. Feed, coating input and deposit cannot be interchanged. No nominal-to-measured or mass-to-molar inference. |
| Precision | Track qualifiers, displayed precision, error bars, SD, SE, n and graph-reading uncertainty separately. Scale uncertainty only with a supported transformation. Reject pooling of incompatible summaries. |

DIRECT_REPORT, AUTHOR_CALCULATION, AUTHOR_FIT, GRAPHICAL_ESTIMATE, MACHINE_CALCULATION and UNRESOLVED describe origin. A printed annotation is a modality and can contain an author fit. Digitizing a fitted line cannot create measured data. M04 permits initial verified linear point evidence only. Preserve unsupported marks and review outcomes. Phase 4 planning must explicitly consider logarithmic axes, multiple series, overlapping curves, bars and automated component discovery, with independent calibration, assignment and abstention fixtures before expanding support.

## 4. Operational request and dependency closure

The following is proposed consumer logic, not an alternative scientific validator. Use only in the operational plane of [review §5](mechanism_review_and_uncertainty.md#5-isolate-before-prediction).

**Request.** Bind request_ref, operation, purpose, output proposal if derived, ordered input refs and field selectors, context refs, optional target unit, source revisions, approved overlay identity, rule version, applicable guard identities and required authorizations. Resolve the supplied keys against authoritative registries. A caller cannot declare its own complete dependency set.

```text
preserve submitted assertions and exact source references
resolve typed endpoints and required fields for the requested operation
check scope, metric, origin, unit and basis prerequisites without computing
expand dependencies from stored relations, original IDs and projection lineage
for each dependency in parents-first order:
    reject cycles, unresolved aliases, missing parents and stale revisions
    bind the approved effective view for known historical scope
    include any additional dependencies of the effective fields
    require applicable current guards and retain each veto
if closure changes, recheck affected paths until stable or deny
if a veto exists, return preserved evidence and scoped restriction only
dispatch exactly the bound request to the Phase 2 operation interface
require SUPPORTED and absence of applicable upstream or snapshot vetoes
store detached technical result with full transformation and restriction history
check purpose authorization separately before any downstream view
```

**Expansion.** Use a visited key of revision, field and use, plus an active ancestry stack for dependency cycles. Traverse consumed measurement, test, subject, material membership, condition, stimulus, endpoint, unit denominator, series, decision and ordered derivation-parent links. Include original and effective dependencies conservatively. A comparison or citation edge is not automatically an operand. Mutual references in the evidence graph must not be interpreted as computational cycles. Refuse an incomplete expansion on budget exhaustion. Resolve keys through their owner and namespace. Never accept a projection with absent lineage as demonstrably fresh input.

**Existing scope.** scientific_validation.historical recognizes the historical flag, PAP-NC01 and reserved extraction identifiers including X[PBV] plus numbers and XVAL prefixes, checking observation, parent and provenance IDs as applicable. consume also checks overlay membership and resolves supported historical record, test, sample, condition, component and parent dependencies. A proposed new calculation may still consume historical inputs. The current path can look up omitted declared operands in supported cases. It is not a general transitive lineage service. Proposed persistent lineage and reverse invalidation are mandatory extensions for new consumers.

**Binding.** Use normal build_overlay(), which verifies and applies P2-T02-F-v1. Read Overlay.effective(paper_id, record_id), including original, effective, qc_fields, trace, isolated_assertions and quantitative_use. Use reviewed_scope for contextual decisions. No automatic expansion from a list of contextual records. Respect require_no_hold and require_assertion_use within their contracts. If a current guard vetoes an entire input, a proposed narrower use cannot override it. Use a separate independently evidenced unaffected input or abstain.

**Dispatch.** For native PDF observations use scientific_rules.evaluate_evidence with exact contexts keyed by observation ID and complete parent graph. For supported extraction dictionaries use scientific_rules.evaluate or overlay.validate_operation. These reach scientific_validation.consume. Non-PDF side records need a lossless adapter first. Never construct fake PDF metadata or call private rule internals as a fallback. The preserve path retains raw evidence only.

For snapshot consumption require matching measurement operation_guard and applicable mechanism_guards from scripts/validate_scientific_extraction.py. Verify record, owner, revision, scope and input identity in the enclosing result. When a native guard omits version metadata, require the enclosing validated snapshot and run manifest to supply it. Missing or stale applicable evidence denies use. Snapshot assessment alone cannot stand in for the requested conversion, comparison or derivation. A favorable legacy quantitative_reuse recommendation cannot erase a restricted guard.

## 5. Calculation and output boundaries

- Use attribute, assess and mechanism only for their declared scopes. A technical attribution result cannot adjudicate a claim. Use normalize only for supported same-basis composition scaling and convert only for supported hydrogen units. Keep the original value alongside the result. Compare requires matched test semantics and context. Aggregate checks compatibility and independence only. No pooled statistic follows automatically.
- For derive supply a proposed output first, then exact ordered parents. Require formula_id, version "1", parent_ids, nonempty assumptions, decimal_places, review_status, traceable source and consistent paper, sample, test, assay and normalization basis. Check condition, metric dimensions and endpoint chronology. Validate through the guarded path using derived_validation.validate_derivation. Concentration removal and COD reduction use one matching ratio each. TOC reduction uses two ordered compatible concentrations. Relative cycling loss uses two matched endpoints. No substitution between these formulas.
- Arithmetic CONDITIONALLY_VALID means the declared result reproduces under the declared assumptions. It grants no scientific validity or release. A transitive traversal can expose a hold but cannot authorize unsupported derived-parent chains. Keep author fits and calculations separate from machine outputs.
- Persist request and input digests, original and effective field refs, applied decision IDs, rule and formula versions, transformation parameters, output precision, reproducibility, source verification, technical compatibility, restriction reasons and purpose decision. For vetoes retain source evidence and reason paths without exposing a substitute usable derived result. Recompute on any changed source, parent, context, decision, policy or purpose. Reject exports, alternate IDs and cached results that omit applicable restrictions.
- Any future scientific aggregation, model input, training or publication view must satisfy both current operational guards and independent positive authorization. None is granted here.

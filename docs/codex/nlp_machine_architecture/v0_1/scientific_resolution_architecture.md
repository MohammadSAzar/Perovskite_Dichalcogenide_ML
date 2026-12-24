# Scientific entity and context resolution · v0.1

P3-T03 proposal for components 5–6 of the [unified architecture](unified_architecture.md). Extend the [scientific contracts](scientific_data_contracts.md) and [reader outputs](modality_reader_contracts.md). No replacement schema. This specification describes future resolution behavior. Reused classes are named explicitly.

## 1. Ports and identity

```text
permitted region ledger + immutable fragments + candidates + edges
 → scoped entity index → alternative links and rejection evidence
 → preparation lineage + experiment stages → field applicability
 → attributed assertions or abstentions → integration and guarded operations
```

Choose blind or reviewed access **before** constructing the index, as specified in [review §5](mechanism_review_and_uncertainty.md#5-isolate-before-prediction). Work within one permitted work partition. Use Python dictionaries keyed by typed references, sets of candidate IDs, adjacency lists and ordered step/operand arrays. No graph service or global all-pairs search. Index by role, explicit label, source scope, definition and reverse dependency. If a candidate block exceeds a configured budget, emit an incomplete-search diagnostic. Never promote the last surviving truncated match.

Inherit the envelope (namespace, entity_kind, stable_id, revision), source anchors, parents, field_evidence, missing, restrictions, stage and run_ref. Preserve accepted crosswalk and registry IDs in operational mode. Blind mode uses opaque partition keys assigned before access. Use EntityPrefix and make_sequential_id only in existing allocation domains. Persist an opaque key per new local candidate and original anchor. Reject collisions and ambiguous rematches. A renamed output retains immutable origin refs. A material, specimen, experimental sample, reported family, series and pair have separate identities.

### Edge extension

Extend a reader edge by a resolution side record. Each revision requires edge_ref, from_ref, predicate, target_ref or unresolved literal, role, applicability scope, alternative_set_ref, supporting_refs[], opposing_refs[], dependency_refs[], status, rationale_code, rule_version, uncertainty dimensions and review requirement. Include rank basis and optional calibrated confidence with method and scale. Absence of calibration is explicit. Never assign a scientific confidence from lexical match strength. Optional predecessor, decision and exclusion refs preserve chronology. Every accepted edge requires positive evidence and both endpoints. A diagnostic may point only to an expectation and reason. Retain the original edge and alternatives including rejected ones.

| Directed predicate | Resolved cardinality per left entity | Constraint |
|---|---|---|
| Work → document → source revision → region | 0..* children at each step | One owning revision per region. SI and main linked separately. An unregistered attachment can remain unbound. |
| Assertion → observation/fragment → region | 1..* anchors per assertion, 1..* regions across fragments | Keep exact span and contributor role. Cited work cannot supply a current-study owner. |
| Material variant → composition claim | 0..* | One stage, kind and basis per claim. Distinguish parent and actual material. |
| Sample → material membership → component | 0..* memberships, exactly one component per bound membership | Each role separately evidenced. A control may have one component or a blank may have none. |
| Interface → participants, pair → PSK/TMD | 2..* participants, one PSK and one TMD per binary pair | Contact, pairing and co-mention are different relations. Pair projection optional. |
| Sample → series, family, comparator | 0..1 native series, 0..* family and comparator edges | A family may have no named physical members. Control roles are assay-scoped. |
| Process → step → input/output material lots | 1..* steps, 0..* input and output refs per step | Keep incomplete steps. Distinguish shared procedure from shared physical batch. |
| Test → subject / condition stages | 1 scoped subject or explicit blank, 1..* applicable stage bundles for complete tests | A group subject cannot populate an individual sample slot. Unknown subject remains unbound. |
| Test → physical run → replicate set | 0..* runs, 0..* membership edges | Replicate grouping requires evidence and a defined independence unit. |
| Run or reported series → cycle → point | 0..* children, cycle optional for time-only series | A point has a series and clock or cycle reference. No run allocation from a row alone. |
| Measurement → test, point, assertion | 1 test for a bound experimental result, 0..1 point per scalar, 1..* assertions | Aggregate summaries keep contributing refs and statistic separately. |
| Assessment → subject / supporting or opposing assertions | 1 scoped subject, 0..* evidence edges | Preserve alternatives and disagreement. |
| Conflict → competing members, review → target fields | 2..* members, 0..* review targets | Zero exact targets permits a decision-only record, never edits. |
| Transformation → inputs | 1..* ordered dependencies | Acyclic, exact revision and field scope. Reverse index supports invalidation. |

## 2. Matching and alias resolution

Input is the task ledger plus scoped reader claims, including unresolved literals. Output is an edge set and a per-slot decision. A slot identifies subject, predicate, field, role, time/stage and source scope. Resolve multi-valued predicates per evidenced role or membership rather than forcing one winner.

1. Collect explicit object references, local definitions, table stub/header paths, figure legend mappings, section-qualified aliases and preparation lineage. Retain literal spelling, case, typography and anchor. Index normalized forms for retrieval only.
2. Generate candidates in the declared work, version, experiment and role. Admit cross-document candidates only through a supported relation. Keep possible out-of-scope targets as rejected links with reasons. An unresolved boundary suspends the join.
3. Check endpoint types, ownership, version, role, phase, composition basis and stage. Record contradictions separately from missing constraints. Reject proven incompatibilities. Unknown discriminating information cannot be treated as agreement.
4. Rank for inspection by direct scoped definition or explicit ID, then supported structural association, then contextual consistency, then lexical resemblance. Collapse repeated copies of one support source for ranking. Stable ID orders display ties only. A high rank cannot resolve a contradiction.
5. For each single-valued slot, apply the following states. Persist all evidence, including why a competing alias did not apply.

| State | Decision |
|---|---|
| CANDIDATE | Search or dependency checks incomplete. Never operational. |
| NOT_ASSESSABLE | Evidence absent, unlocatable, insufficient, or search incomplete at termination. |
| REJECTED | This edge violates a demonstrated constraint. If all fail, keep an unbound slot with rejection reasons. |
| CONFLICTING | Incompatible explicit assertions apply to the same slot. Preserve both, even if one ranks higher. |
| AMBIGUOUS | More than one viable interpretation survives without a decisive scope distinction. |
| RESOLVED | One explicitly supported compatible target, complete required checks, no live incompatible evidence or viable alternative for that slot. |

Apply conflict before ambiguity and never infer identity by elimination alone. New evidence creates a successor revision with recomputed status, including possible loss of resolution. A decision selects only the reviewed scope. Export a derived CandidateLink only for native sample, test or condition types. Use source_supported only with actual source support. Keep ambiguous and rejected history in the side record, outside any effective unique-link projection.

For alias lookup, bind each definition to its declared interval, section, panel or table and preparation branch. Expand an acronym only within that domain. At a redefinition, end the prior domain only when the source establishes the boundary. For overlapping definitions, carry both. For lists require explicit correspondence and matched lengths. Never choose by passage distance, formula frequency, best performance or primary pair score.

## 3. Material and sample matching

- Store source formula and reversible normalized search form. Parse site, element, coefficient or variable, dopant fraction, substitution host, vacancy, defect and charge qualifiers with source spans. Preserve unspecified stoichiometry and polymorphs. PSKDescription and TMDDescription supply native fields. A parent formula supports a parent edge only. Distinct annealing, phase, defect or morphology assertions create variant candidates.
- Compare component role sets, preparation provenance, actual sample labels and interface evidence. Use pair_extraction candidates for retrieval. Reconcile all supported pairs. A physical mixture and an in-situ synthesized junction can share formulas but must remain distinct experimental samples. Preserve additional components, mediator, cocatalyst, substrate and binder roles. Do not label every contact an active heterointerface.
- Use SampleSeries for an explicit series and ExperimentalSample only where both required descriptions exist. Otherwise use the accepted scoped identity extension. Preserve pure controls, unpaired samples, family conclusions and blanks without placeholders. A series alias is never a representative specimen.
- Resolve loading by component, stage, numerator, denominator, unit, quantity type, method and uncertainty. Keep nominal, theoretical, measured and unspecified author-reported claims separately. Preserve feed mass ratios, atomic/molar/mass fractions, coating input, deposited loading, exposed area and catalyst dose. A nominal label and a measured fraction may coexist. A conflict requires competing claims for the same basis. No forced MP/CMR mapping or initial loading feature under DR-P05.

## 4. Preparation lineage

Input preparation clauses and anchored method references. Output SynthesisRecord-compatible summaries plus process, step, lot and applicability edges.

1. Extract each operation with input lots, reagent amounts, solvent and concentration, method, temperature, duration, atmosphere, vessel, output and evidence. Keep hydrothermal treatment, washing, drying, annealing, deposition, mixing, interface formation and post-treatment distinct. Preserve ranges and unreported conditions.
2. Construct precedence only from explicit sequencing or necessary consumption of an identified prior output. Branch parallel precursor preparations and join them at a supported mixing step. Preserve unknown order as a partial order. Detect cycles, conflicting order and unmatched inputs. Quarantine the disputed path without discarding independent steps.
3. Represent a shared procedure once. Expand an applicability edge only for a named set or explicit universal scope with known membership. Apply a supported exception to its parameter and stage alone. Preserve the shared value and exception anchors. Two incompatible same-scope temperatures without an exception remain conflicting.
4. Bind process outputs to specific sample variants through names and lineage. Never equate identical recipe with a shared physical batch or precursor amount with final composition. Keep unknown yield and missing steps explicit. Synthesis illumination or heating cannot supply test conditions.

## 5. Experimental context and independence

For each test construct a staged bundle. Index each condition as (field, value, unit, source scope, applicability predicate, stage, clock, exceptions, support refs). Collect paper, family, test and measurement statements. Require evidence that a purported default covers this exact member and stage. Remove explicit exclusions before inheritance. Where the source documents an override, retain both assertions and the narrowing edge. Otherwise coalesce compatible repeats with separate anchors and expose inconsistent values as conflicts. A narrower location alone gives no authority. Missing values stay missing.

| Context | Binding checks |
|---|---|
| Application and reaction | Separate H2 evolution, supported overall splitting, degradation, removal and other objectives. Bind product, analyte, medium and reported regime independently. Do not infer overall splitting from H2 alone. |
| Stimulus | Separate photocatalytic, electrochemical, photoelectrochemical, piezo-driven and coupled stages. Preserve source terms. Require evidence for electrocatalytic or piezocatalytic interpretation, concurrent versus sequential stimuli and controls. |
| Time and light | Anchor dark equilibration, irradiation, sampling and reaction start independently. Preserve spectrum, wavelength, cutoff direction, intensity units and measurement plane. Rated electrical power is insufficient. |
| Electrical and mechanical | Record bias, reference electrode, configuration, current mode, area, acoustic frequency and power when relevant. Unresolved reference or contradictory regimes restrict dependent comparisons. |
| Chemistry | Bind catalyst mass, exposed area, volume, initial concentration, species, pH, temperature, additives, doses and roles. Distinguish scavenger, oxidant, sacrificial agent and cocatalyst. Preserve unknown rather than assuming no additives. |
| Controls and independence | Link comparator to its actual test and changed factors. Separate physical runs from reported condition groups. Preserve repeated scans, technical repeats, timepoints, cycling endpoints and summary statistics. |

Allocate a run only on positive evidence of a separate experiment. Require distinct run identities, explicit independence evidence and matched context before proposing independent aggregation. Distinguish separately prepared materials from repeated aliquots of one batch. Retain reported n with its stated unit, never synthesize run IDs from it. Unknown run identity permits scoped evidence retention but blocks independence-dependent use.

## 6. Measurement attribution

For each scalar or qualified quantity, enumerate supported tuples of (subject and material roles, test, condition revision, stage, optional run/series/cycle/time, metric, analytical signal, original unit, basis, origin). Join on explicit links and compatible scope, pruning hard contradictions before expanding alternatives. Match table headers, panel legends and timing references to the same tuple. Never form a synthetic tuple by taking independently high-ranked fields from incompatible branches.

Emit a scoped measurement only for a unique supported tuple at its actual granularity. An explicitly identified test-level summary can omit physical run identity. A timepoint needing a missing clock remains unbound. Preserve all tuple alternatives, field anchors, qualifiers and rejection reasons. Pass raw and bound assertions to [integration](scientific_evidence_integration.md). No reader or matcher can authorize numerical reuse, mechanism labels or release.

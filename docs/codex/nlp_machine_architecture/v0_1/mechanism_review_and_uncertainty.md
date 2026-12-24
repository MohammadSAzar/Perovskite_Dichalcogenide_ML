# Mechanism, uncertainty, review and blind resolution · v0.1

This design applies [scientific guidance](../../SCIENTIFIC_RULES.md), DR-006 and the [Phase 2 receipt](../../history/PHASE2_ACCEPTANCE_RECEIPT.md). It proposes evidence assembly and workflow, with no new scientific ruling.

## 1. Evidence bundle per subject

Input claims, characterization candidates, source anchors, scoped links, controls, alternative interpretations and conflicting evidence. Output one revision per (work, subject type, subject ref, experimental scope, claim). Retain author_mechanism_claim, reported carrier path and direction, original wording, claim_explicit, evidence edges, contrary evidence, alternatives, reviewed_mechanism_label, confidence, has_disagreement, review refs, ChargeTransferClass and purpose-specific eligibility independently. Use a scoped companion where MechanismAssessment or MechanismEvidence cannot express the subject. Do not silently substitute a sample for a paper or family.

1. Collect claim and evidence candidates from mechanism.extract_mechanism_candidates and the reader ledger. Preserve raw candidates before consolidation. Treat role scores and mechanism_postprocess context completion as search aids. Require an actual anchored span for each assertion. Flag competing context matches.
2. Resolve interface, constituent, heterostructure, control, conditions, illumination and subject with the [relationship procedure](scientific_resolution_architecture.md). Keep a band claim unbound when both materials are mentioned without discriminating evidence. Distinguish current measurement, cited value, author estimate, calculated quantity and theoretical prediction.
3. For each alternative pathway represent its claimed origin, destination, carrier, excitation and reaction implications as supported, opposed or missing links. Record evidence type, method, result, characterization_role, mechanism_discriminating, required_context, applicability and limitations. A direct measurement of an observable can still be indirect evidence of transfer direction.
4. Group repeated data by underlying experiment before assessing independent support. Compare alternative explanations under matched context. Keep comparisons unresolved if reference scales or scopes differ. Produce a hypothesis bundle and abstention reasons. Only a scoped researcher decision supplies a reviewed conclusion.

| Evidence | Context required for interpretation | Limitation to retain |
|---|---|---|
| Optical gap and band edges | component, phase, method, Tauc assumption, reference scale, pH and uncertainty | Gap alone cannot locate both edges. Preserve measured versus inferred positions. |
| Mott–Schottky | electrode, electrolyte, frequency, slope, reference and conversion conditions | Flat-band potential cannot silently become an exact band edge. |
| XPS, VB-XPS and UPS | sample state, energy zero, calibration, shift direction, illumination and controls | Separate chemical-state changes, charging and interface shifts. |
| PL and time-resolved PL | excitation, intensity normalization, comparison sample, time model and fit components | Quenching or lifetime change alone does not determine pathway. |
| Photocurrent and impedance | bias, area, circuit, electrolyte, light cycle and equivalent circuit | Transport differences alone do not identify carrier destinations. |
| Trapping, scavengers, EPR/ESR | probe selectivity, dose, signal assignment, dark/light and blank controls | Reaction perturbation and radical detection have different specificity. Preserve plausible alternatives. |
| Work function, surface potential and light-dependent response | reference, surface, sign convention, contact state, dark/light contrast and timing | Equilibrium alignment alone cannot establish illuminated transfer. |
| Microscopy and interface evidence | phase identity, scale, spatial location and matched sample | Contact supports interface existence, not a unique transport model. |
| Theory, band diagrams and schematics | modeled composition, interface assumptions, source, calculated versus drawn arrows | Preserve proposed directions and model limits. No direct observation by implication. |

Band helpers can supply material candidates and conversion diagnostics. Preserve native reference details and method. Require all scientific prerequisites and an applicable guard before operational conversion. If a band operation is unsupported by the current boundary, retain the original value and proposed relation only.

## 2. Adjudication and label boundaries

DR-006 detailed vocabulary is type_i, type_ii, type_iii, z_scheme, s_scheme, schottky, p_n, other, unknown. ML vocabulary is mediated_recombination, type_i, type_ii, type_iii, pn, schottky. Preserve spelling and namespace. Unresolved ML is null. A reader abstention is distinct from a reviewed unknown. Neither implies a negative label. Never translate Z/S, p_n or a shared spelling into an ML decision automatically.

Apply existing calibrated evidence tiers in researcher review. High confidence requires coherent, strong independent evidence. Medium can be supported by an established interface, coherent paper-specific electronic and transport evidence and no equally supported competitor. Low requires meaningful paper-specific support favoring one explanation and explicit limitations. Do not impose an operando requirement, count techniques as votes or infer a pathway from bands, photocurrent, PL or a diagram alone.

Abstain on metadata-only claims, unresolved ownership, unclear references or equally supported alternatives. Route conflicting carrier directions, missing critical controls, author/reviewer divergence and unresolved cross-paper conclusions to scoped review. Retain independently justified sample conclusions and pair-level disagreement. Approval does not clear disagreement or automatically authorize training.

## 3. Uncertainty dimensions

Each issue records dimension, subject and field, evidence refs, affected operations, state, optional magnitude, unit and method, responsible stage and review reason. Keep the P3-T01 missingness vocabulary. Explicit zero and below-detection qualifiers retain distinct representations.

| Dimension | Examples and treatment |
|---|---|
| Availability / document | NOT_AVAILABLE SI, unverified revision, missing page. Block dependent joins. NOT_REPORTED needs a checked scope. |
| Interpretation / attribution | Competing aliases, conflicting links, unresolved header role. Keep alternatives and positive/negative evidence. |
| Context | Unknown stage or unit denominator. Deny only operations requiring missing information plus existing vetoes. |
| Measurement | Reported range, SD, SE, n, significant figures and baseline. Preserve author meaning. No inferred uncertainty. |
| Extraction | OCR alternatives, parser confidence and locator fidelity. Keep method and calibration status. |
| Graph | Resolution, axis calibration residual, series ambiguity, pixel reading uncertainty and experimental error bars are separate. |
| Scientific interpretation | Evidence strength, model dependence, missing discriminating controls, competing pathway. Record scientific rationale. |
| Review | Reviewer identity, dissent, decision scope, outstanding or superseded status. Preserve disagreement independently of a selected value. |

## 4. Review queue and effective views

**Queue construction.** For every non-resolved material slot or guard veto, look up a stable issue key by authority namespace, source identity, target slot set and scientific question. Reuse an existing issue for unchanged inputs. Create a successor for changed evidence. Link repeated diagnostics without pooling unrelated cases. An existing final hold stays final, outside the pending queue. A new review requires genuinely changed scope, new evidence or explicit authority.

Each packet carries review_ref and revision, exact record/field refs or an unbound literal, original locators, raw assertions, alternatives and rejected evidence, issue family, reason, impacted dependency paths and uses, priority rationale, safe proposed action, reviewer, decision, rationale, provenance, applicable revision, effective scope, prerequisite and supersession refs. Unassigned fields remain explicitly missing. Sort by risk of incorrect scientific use, then breadth of affected dependent operations, then stable key. Separate blocking uncertainty, nonblocking qualifications and optional enrichment. Preserve historical priorities.

**Lifecycle.** Detected → routed → technical replay or scoped researcher review → recorded disposition → effective revision. Technical replay corrects only a demonstrable extraction/locator error against the same source. Scientific meaning, ownership disputes or conflicting original claims require researcher authority. A hold or isolation is a completed decision when adjudicated. Append superseding decisions without erasure. Reject unauthorized, cyclic, conflicting or stale decisions and keep the last valid history available with affected use restricted.

**Materialization.** Read immutable original plus authorized revision. Verify target ownership, field membership, expected before-value, authority, dependencies and applicable source version. Resolve chronology by explicit supersession, never file order. Apply each unique decision/target/field/revision once to a detached copy. Conflicting edits without explicit precedence do not overwrite. Return original, effective fields, supplemental scope, before/after trace, retained restrictions and unresolved fields. Invalidate dependent guards and require [integration §4](scientific_evidence_integration.md#4-operational-request-and-dependency-closure) before use. Replay from base, never from a previously edited projection.

**Historical authority.** Use normal build_overlay() and preserve P2-T02-F-v1 SHA-256 `75ebf5d5072efd3954fe8d4e8ccb2ecc38bc5f1cbc982f6414f2dd93ef39ea57`. Keep 129 Final QC decisions, P/Q within reviewed scope and O historical. Case47 remains removed. Seven partial and 25 isolated outcomes persist. Keep all 18 FINAL Batch07 dispositions outside matrix authority, 11 P1 quantitative blockers, 44 withheld Task30 measurements and three earlier holds. No pending decisions in these finalized populations. Never infer field assignments from reviewed_scope alone. No automatic release.

## 5. Isolate before prediction

M06 applies before reading, indexing, prediction and resolution. A post-hoc seal cannot undo leaked answers. These are proposed access controls for future implementation.

| Plane | Allowed inputs and outputs | Denied access |
|---|---|---|
| A Blind reader and resolver | Staged permitted source revisions, opaque IDs, frozen answer-free modules/config, approved general dictionaries and fresh private scratch. Emit source candidates, predicted relationships, evidence roles, uncertainty and abstentions. | Historical overlay, adjudications, corrected snapshots, paper-specific mappings, answer-bearing layouts, reference annotations, shared caches, reviewer prompts and held-out-tuned configuration. |
| B Historical operational view | Registry and lineage, immutable source, approved overlay, scoped review and guards. Consume a sealed copy if needed. | Writes into A, access to sealed reference answers as an extraction input, scientific release without distinct authority. |
| C Independent reference and scoring | Independent annotators use permitted sources and a predefined protocol without predictions. Freeze reference separately. Only the scorer joins sealed predictions and references via a controlled ID map. | Deriving truth from predictions, leaking answers, examples or matching changes to A during evaluation. |

1. Before launch, group aliases, editions, supplements, shared data and linked exposure units. Document prior QC/tuning exposure. Freeze split, allowed inputs, methods and matching policy independently. Exposed groups cannot silently enter the independent track.
2. Require an isolated local execution context with read-only allowlisted source and code, no access to the repository at large, no network, separate output and caches. Inspect import closure and resources, including model artifacts, templates, logs and prior fitted preprocessors. Exclude modules containing case answers even if a particular branch would not call them. Test denied access with synthetic sentinels. If isolation is unavailable or contamination is suspected, mark the run ineligible for independent scoring. A directory convention alone is insufficient.
3. In A reuse only demonstrably answer-free logic. No operational historical guard is disabled to obtain a result. Predict candidate edges and unresolved states without claiming reviewed corrections. Where an operation requires answer-bearing context, preserve the proposed request as an abstention and leave execution to B. Blind outputs are never authorized research views.
4. Reconcile all requested units and M05 terminal records, including failed, difficult and inaccessible scopes. Serialize in stable order with contract, code/config, input and exposure-manifest identities, assistance mode, prediction IDs, statuses and evidence pointers. Seal content digests and run manifest before transferring a read-only copy to C. Reject a changed seal, missing scope, reused answer cache or split overlap. Keep assisted and independent scores separate. No reference selection or thresholds set here.

## 6. Proposed synthetic fixtures

All examples are invented design oracles. Author expected assertions independently before implementation. Each requires replayable anchors, immutable input, deterministic status and an explicit negative assertion.

| # | Synthetic input | Required outcome and forbidden shortcut |
|---|---|---|
| 1 | Pure oxide control and oxide/MS2 junction | Preserve two sample IDs, one unpaired. No dummy TMD or representative sample. |
| 2 | Same formula, one annealed at 400 °C and one at 600 °C | Distinct preparation branches. Explicit shared wash can apply to both. No specimen merge. |
| 3 | 5 wt% feed and measured 3 wt% final product | Keep both stages. No inferred product fraction or ML feature. |
| 4 | Alias A defined twice for overlapping series | AMBIGUOUS until a supported panel-specific definition isolates one. Keep rejected alternatives. |
| 5 | All tests at pH 7 except named test B at pH 5 | Bind B exception only. An unexplained second pH on B creates a conflict. |
| 6 | Two timepoints and four cycles on one reactor, plus a separately documented independent vessel | No six replicates. Only supported distinct runs may enter an independence check. |
| 7 | Same event quoted as 60% in prose, 80% in table and graph near 60% | Retain three anchors, graph uncertainty and competing values. No majority vote. |
| 8 | Missing Table S2 then two unmatched SI editions | NOT_AVAILABLE then ambiguous association. No absence conclusion or join to nearest filename. |
| 9 | Cumulative H2, mass rate and area rate | Reject incompatible pooling. Permit supported mmol/h to µmol/h for an independent matched rate with full context. |
| 10 | Held ratio hidden behind renamed intermediate and cached derivative | Trace original hold, reject stale cache and deny derivative. Preserve unrelated verified inputs. |
| 11 | Author S-scheme, PL quenching and cartoon only | Preserve proposed mechanism. Abstain on reviewed interpretation and leave ML null. |
| 12 | Blind worker offered a disguised reviewed cache or paper-specific dictionary | Deny before reading. Reject exposed run even if predictions were sealed. |
| 13 | Explicitly repeated table result and equal value from another run | One repeated event plus distinct run. Reject transitive merge through ambiguous caption. |
| 14 | Review corrects one field twice by replay and another record shares a label | Exactly one effective edit, second record untouched. Reject unscoped supersession. |
| 15 | Log-scale bar plot with overlapping series and missing calibration | Preserve M04 unsupported coverage and review. No precise point, inferred series or silent exclusion. |

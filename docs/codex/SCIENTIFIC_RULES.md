# Scientific and access invariants

These are constraints on implementation, **not invitations to infer scientific facts**.

1. Keep scientific relevance independent of full-text availability. Search/screen broadly; retain relevant inaccessible papers as metadata-only. Do not claim that an OA full-text subset represents all discovered literature without assessing coverage/selection bias.
2. Preserve the reported experimental composition, defects, substitutions, methods, samples, conditions, and evidence provenance. No representative-sample shortcut.
3. Keep detailed mechanism claims distinct from curated pair-level ML charge-transfer labels. Preserve disagreement; unresolved ML class is `None`.
4. Do not infer experimental performance or charge-transfer mechanism directly from a formula, computational descriptor or publisher metadata.
5. Keep Materials Project and CMR separate and attributable, including uncertain mappings. Do not prioritize a convenient mapping over a correct material identity.
6. Never infer permission to automate from OA status, a browser-downloadable PDF, an HTTP 200, or a Creative Commons license alone. Separate article license/TDM/local-copy rights, provider access method and practical URL verification; preserve the exact article/version license.
7. Do not bypass paywalls, logins, CAPTCHAs, HTTP 403, publisher access controls or rate limits. No unapproved live acquisition or repeated requests after refusal.
8. A successful retrieval is not evidence that the paper is scientifically relevant or supplies a usable experimental label. Maintain separate screening and extraction/QC decisions.
9. Distinguish observations and source evidence from assumptions, derived inferences, and proposed decisions. If a scientific/policy decision is missing or contradicted, stop for human review.
10. Keep experimental labels and model validation provenance auditable. No data leakage via shared papers, materials, related sample series or preprocessing fitted outside a training fold.

## Calibrated mechanism-label adjudication

### Purpose and separate decisions

A reviewed mechanism label answers: **Is this charge-transfer mechanism reasonably and scientifically supported by the paper-specific evidence bundle under normal peer-reviewed scientific practice?** It does not mean that the mechanism has been proven beyond all plausible alternatives by gold-standard direct observation. Operando measurements, transient spectroscopy and spatial carrier mapping can increase confidence; their absence alone does not force `unknown`.

Keep `author_mechanism_claim`, `reviewed_mechanism_label`, `ChargeTransferClass`, `confidence` and `has_disagreement` distinct. Detailed `MechanismLabel` and ML `ChargeTransferClass` are different concepts and require separate justified decisions:

- Detailed labels: `type_i`, `type_ii`, `type_iii`, `z_scheme`, `s_scheme`, `schottky`, `p_n`, `other`, `unknown`.
- ML classes: `mediated_recombination`, `type_i`, `type_ii`, `type_iii`, `pn`, `schottky`; unresolved ML class is `None` (JSON `null`).
- UNKNOWN (`unknown`) is different from `None`; neither is a positive label. Do not invent enum values or automatically map `z_scheme` or `s_scheme` to `mediated_recombination`. Such an ML assignment requires an explicit, approved scientific decision.

Author claims are inputs, not automatic reviewed labels. A reviewer may agree, lower confidence, select a different supported label or retain `unknown`; explain the paper-specific evidence basis in each case.

### Evidence tiers

**High-confidence positive:** Multiple independent, paper-specific evidence types strongly and coherently support the mechanism. Relevant combinations include measured band alignment, UPS/work function, VB-XPS, Mott-Schottky, KPFM, interface-specific XPS shifts, interface DFT, charge-density difference, Bader charge, PDOS, TRPL, transient absorption, spatial carrier measurements, illumination-dependent transport, ESR/EPR, operando/in-situ measurements and direct interface microscopy. Not every item is required.

**Medium-confidence positive:** A real interface is established; the mechanism is physically coherent; paper-specific electronic/band evidence and supporting charge-separation/transport evidence support it; competing mechanisms are not equally supported. Band edges may be partly calculated or model-derived rather than measured. This is a valid positive literature label, even without direct operando carrier tracking.

**Low-confidence positive:** The mechanism is plausible and paper-specific, with meaningful but limited or primarily indirect support, and is better supported than competing alternatives. Use sparingly. Retain these labels with explicit confidence for downstream filtering and sensitivity analysis.

**UNKNOWN:** Reserve `unknown` for genuinely unresolved cases: evidence cannot distinguish plausible mechanisms; interface identity is uncertain; evidence is internally contradictory; several mechanisms are similarly supported; the mechanism is mainly assertion/schematic without meaningful paper-specific support; only metadata/title/abstract is available; or available full text lacks sufficient mechanism evidence. Imperfect evidence alone is not a reason for UNKNOWN.

### Judge the complete evidence bundle

Do not promote solely from a title, abstract, formula, author schematic, PL alone, photocurrent alone, EIS alone or estimated bands alone. Combinations of indirect measurements with a confirmed interface, coherent band/electronic evidence, consistent transfer direction and supporting transport/separation behavior can justify medium- or low-confidence positive labels. Evaluate their consistency and limitations together, not as a checklist or count of techniques.

Distinguish observations from author interpretations and model-derived quantities. Equilibrium interfacial charge redistribution is not itself a measurement of the light-driven carrier pathway; assess its relevance within the complete bundle.

### Sample-specific labels and cross-paper disagreement

Cross-paper disagreement must not automatically turn individual paper labels into UNKNOWN. Nominally similar ABO3-TMD systems can differ in doping, loading, phase, morphology, defects, interface structure, preparation, illumination, electrolyte, application and experimental conditions.

If each paper supports its own mechanism under these tiers, retain its paper/sample-level label and preserve the cross-paper disagreement separately with provenance. Do not erase valid labels to manufacture agreement. Review acceptance alone does not resolve evidential disagreement or justify clearing `has_disagreement`.

### Provenance and metadata limit

Every positive reviewed recommendation must be traceable to paper-specific evidence. Where available retain DOI/paper_id, source document, page, section, figure/table/panel, evidence text, extraction method and review status. Record missing provenance rather than inventing it. No provenance means not trusted for ML training.

Never promote from title/abstract/metadata alone. Full-text or equivalent paper-specific evidence is required; an inaccessible relevant paper remains metadata-only until sufficient evidence is available.

### Training use and unchanged scientific boundaries

Use confidence as a downstream training/filtering dimension, not a reason to discard all non-high-confidence labels. Subject to review acceptance, provenance and normal dataset QC:

- High confidence: strongest training tier.
- Medium confidence: normally training-eligible.
- Low confidence: retain; optionally exclude from conservative training and include in sensitivity analyses.
- UNKNOWN: not a positive mechanism class.

This policy does not alter scientific scope, enums, data contracts or the PhD roadmap. It does not authorize mechanism inference from metadata, TMD phase inference from formula, or stronger Z/S-scheme claims than the evidence supports. Preserve exact composition, doping, substitution, loading, conditions, disagreements and source provenance. Keep Materials Project and CMR provenance separate, and keep detailed mechanism and ML-class decisions distinct. Individual paper recommendations do not become universal material-pair rules.


# Scientific rules integration delta (do not replace existing guardrails)

Retain the full current SCIENTIFIC_RULES.md, including the calibrated mechanism-label adjudication, confidence tiers, cross-paper disagreement rules, scope, access/TDM restrictions and provenance. The following generalizable requirements are recovered from QC and approved roadmap. Integrate with existing rules, not a second inconsistent authority. Examples are regression inspiration, not new universal scientific decisions.

1. **Document/SI ingestion.** Distinguish Paper ID and Document ID, version, DOI, file hash, main text and SI/supplement. Source coverage and verification status explicit. A citation, missing SI or inaccessible source is not equivalent to direct verification. Keep original files immutable; record lawful access separately.
2. **Multimodal completeness.** Ingest relevant prose, structured tables, captions, embedded/printed labels and graphs; preserve qualitative observations, sample controls, nonoptimal data, time series and test families. Preserve source evidence even if it is not a primary performance target. A table/text-only parser is not proof of full multimodal coverage.
3. **Material/sample identity.** Preserve reported actual phase/composition/doping/vacancies, morphology, synthesis sequence, sample labels and binary/ternary/multi-component structure. Nominal recipe fractions, measured composition and XPS surface ratios differ. No representative-sample selection or blind mapping to ideal parent. Preserve all series and separate comparator/cited-study data.
4. **Experimental context.** Separate catalyst/test/run/pollutant, excitation (visible/UV/full-spectrum/solar/piezo/photo-assisted/PEC), lamp/filter, pH, mass/loading, volume, sacrificial agent/cocatalyst, atmosphere, duration, reactor, electrolyte, bias/reference, temperature, sampling, GC/headspace, cycling and scavenger role when evidenced. Never carry PEC lamp parameters into a catalytic test without source linkage. Unknown is not zero; do not assume sampling procedure was erroneous or identical across runs.
5. **Units and bases.** Preserve original unit strings and separately interpreted dimensions. H2 amount, rate, mass-normalized amount/rate, area-normalized current and gas measurement differ. Do not convert without required mass/time/area/denominator/reference. ppm is not automatically mg/L; electrochemical potential conversions require reference electrode/electrolyte/pH and scale.
6. **Metric semantics.** Distinguish k from R², COD/COD0 and C/C0 ratios from removal %, TOC concentration from TOC reduction, PEC current from H2 gas, adsorption plus degradation from degradation-only, applied-bias efficiency from STH, endpoint/cycling from independent replicates. Preserve fit metadata and source-anomalous units. Never automatically replace author-reported fits with endpoint-derived k.
7. **Derivations.** Named/validated formulas with exact parents, same sample/test/condition and measurement basis, dimensional compatibility, finite values, positive denominators, precision and assumption records. Distinguish author-reported fitted quantity from newly computed derivative. Nominal stoichiometric mass balance requires explicit molecular/limiting-reactant/conversion/retention assumptions; never label it measured. Percentage-point change differs from relative percent loss. No fabricated parents or automatic publication.
8. **Conflicts.** Preserve competing source assertions (text/table/graph/SI, references vs own work, label/caption, units/basis). Record scoped researcher decision/justification if approved; do not silently repair source or overwrite frozen snapshots. A real error in a source does not prove all related values wrong.
9. **Scientific reasoning.** Evaluate source evidence and physical context, including band-edge alignment and redox/reference limitations; separate direct observation, author interpretation, cited data, model-derived quantities and researcher assessment. Evidence bundle can support a qualified mechanism without gold-standard direct proof; avoid excessive UNKNOWN as well as overconfidence.
10. **Mechanism vs ML class.** Retain existing exact enums and confidence policy. Do not infer universal pair labels, or assign mechanism solely from formula, metadata, one indirect test, or cited band values. No automatic Z/S→ML class. Preserve real cross-paper differences and multilayer systems. Keep scientific class curation separate from performance-data extraction.
11. **Missingness/uncertainty.** Explicit unknown/unavailable/not-assessable/ambiguous states and evidence limitations; distinguish true zero from missing. Graph digitization requires image/render hash, axis metric/unit/scale/ticks, series identity, coordinates and uncertainty; no arbitrary fitted-line or unsupported log-scale guessing. Printed numerical label ≠ graph estimate. Do not claim instrument precision from plot reading.
12. **Provenance.** Each observation traceable to paper/document/version/hash, one-based PDF file page, section/table/figure/panel, row/column and source excerpt/region, caption/footnote when possible, extraction method and status. Preserve original assertion alongside normalized/derived value and candidate links; no guessed sample/test/provenance IDs. Do not transfer other papers' cited measurements as own work.
13. **Human adjudication.** Researcher-approved decisions and scoped rationale (Final QC P/Q) govern that case; preserve source and any unresolved limitations. SOURCE_CHECKED, arithmetic valid, validator allowed, reviewed scientifically, ML-eligible and authorized for publication are independent statuses. Historical O status must not override P/Q. No automatic scientific approvals or re-adjudication of previously settled cases.
14. **Deduplication and regression.** Distinguish overlapping source representations from independent assays and repeated measurements; preserve identity, groups and all controls; use versioned additive corrections, source-backed independent oracle and held-out papers. A successful parse/test is not extraction coverage or proof of scientific validity. Track missing/wrong/ambiguous/false-positive and unsupported cases, not just apparent success.

## Regression anchors from existing evidence, not replacement master data
- Paper0024: Table2 reported k and R² remain separate; 0.7120 narrative k vs Figure8c R² conflict retained; TOC narrative 2059 ppm vs table 2053 ppm retained; unusual reported LM-1/CV k not silently recalculated. Three shared times withheld. Cited-study comparison rows not own measurements. See Milestone2 table/figure reports.
- Paper0016: explicit time-linked COD/COD0 ratios 0.8, 0.56, 0.49, 0.39, 0.26; last can conditionally yield 74% only under correct context. Distinct pH series and k statements not conflated. Paper0012: five calibrated approximate graph endpoints; no instrument-precision claim.
- Task29C/30: TOC2593→2053 yields conditional 20.83%; competing 2059 not silently selected. 44 free-text derivation restrictions are not proven invalid values. Required parent/context checks must not be weakened to accept reported fits.
- QC case57: do not infer definite sequential-sampling bias where parallel tests may have been used; preserve unspecified procedure. Case72: fitted lifetime need not be arithmetic average; use documented formula/model, not a guessed one. Case82/129: wt% denominator relative to a component versus total mass must be retained and explicitly converted when justified. Case128: preserve experimental H2 vs theoretical, PEC conditions and bias/reference conflicts. Case130: preserve distinct physical mix/composite, reported caption conflict, test-specific light limitation and researcher-scoped mechanism judgment. Use exact final workbook rows and evidence sheets for values and case-specific decisions, not these abbreviated examples.

## Status gates
Task30 completed with restrictions, not fully automatic extraction. Retain prior scientific rulings and original source data. New Track A scope increases extraction completeness, not permission to add unsupported values. Phase2 must explicitly connect QC-derived rules to code/regression cases and record unresolved/unsupported categories. Phase5 evaluate independent held-out sources. Phase7 publication/ML views require explicit approval and leakage-safe grouping by paper/material/sample/test context.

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

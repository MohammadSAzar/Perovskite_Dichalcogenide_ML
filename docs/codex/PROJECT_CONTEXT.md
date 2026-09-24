# Project context and stable architecture

## Accepted scientific direction
**Design and Synthesis of Perovskite–Dichalcogenide Heterostructures for Photocatalytic Water Splitting via a Machine Learning Approach.** The accepted PhD proposal governs the research direction. ML screening of PSK/TMD systems precedes synthesis/characterization and experimental hydrogen-production assessment of approximately three selected pairs. Do not change this direction autonomously.

PSK = perovskite; TMD = transition metal dichalcogenide. Literature discovery covers PSK–TMD photocatalytic, photo-assisted and photoelectrocatalytic systems across applications, **not only water splitting**. Exclude irrelevant non-photocatalytic systems at screening, not by inventing a catalyst-type label.

## Pipeline order
Corpus discovery/acquisition → Label Dataset (experimental evidence and conditions) → Materials Pipeline (Materials Project / CMR) → Feature Dataset → Mapping (label-to-material provenance and uncertainty) → Integrated Dataset → Feature Engineering → Modeling Dataset → ML Pipeline.

The Corpus/Label pipeline primarily builds trustworthy experimental labels for later computational mapping; a rich metadata corpus is secondary. Do not start MP/CMR mapping before literature labels are scaled and quality-checked.

## Entity and label contracts
- Experimental evidence is sample/condition-specific, with minimal sample-series structure. **No representative sample** or reference-sample selection.
- Pair identity is the material pair (e.g. `LaNiO3 + WS2`); mechanism evidence stays sample-specific, while curated pair-level mechanism labels may aggregate evidence with provenance.
- Detailed `MechanismLabel`: `type_i`, `type_ii`, `type_iii`, `z_scheme`, `s_scheme`, `schottky`, `p_n`, `other`, `unknown`.
- ML `ChargeTransferClass` exactly: `mediated_recombination`, `type_i`, `type_ii`, `type_iii`, `pn`, `schottky`. Unresolved = `None`; there is no ML `unknown` class.
- Do not automatically translate detailed mechanism labels into the ML class. Z/S cases can be curated as `mediated_recombination` **only by an explicitly approved scientific decision**. Contradictory claims must remain visible with their provenance.
- Loading fractions are not used for the initial MP/CMR mapping or first mechanism-ML feature set.

## Materials and modeling
Oxide perovskite scope includes ABO3 with doping, substitution, O-site substitution and vacancies. TMD scope includes MX2 with doping/substitution and multi-species compositions. **Never collapse an actual material to its undoped/idealized parent.** Never silently combine MP and CMR values or provenance. Small-label modeling should prioritize classical/interpretable methods, leakage prevention, and grouping/nested validation appropriate to dependencies among samples, pairs and publications.

## Technical context
Python 3.10.11; laptop-first and low-budget. Package `psk_tmd` contains `common`, `corpus`, `materials`, `ml`. Corpus subpackages include `discovery`, `access`, `acquisition`; existing flat modules are not to be moved without an approved plan. `gold` was renamed `corpus`. Production records should be built programmatically, not by manually editing pilot JSON. Follow the repository's actual dependency manifest and code conventions; inspect rather than guess paths or fields.

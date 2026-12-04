# Derivation checkpoint and required next work

The evidence contract stores parent observation IDs and a derivation reference; it checks reference closure and cycles. It intentionally requires REVIEW_REQUIRED for derived observations. **Arithmetic, dimensions and formula semantics are not implemented yet.** A nonempty formula string does not establish validity.

Milestone3 must add a small named-formula registry, without expression evaluation. Required operands: traceable source value/unit, paper/sample/test/condition/pollutant identities, normalization basis, assumptions, precision policy and approval state. Results retain original assertions and explicit conditional/nominal status. Check missing versus zero, positive denominator, matching context and compatible units. Preserve conflicts in inputs.

Planned formulas:100*(1-C/C0);100*(1-COD/COD0);100*(TOCinitial-TOCfinal)/TOCinitial; relative cycling loss; reviewed nominal stoichiometry with limiting reactant, molar masses and conversion assumptions. Do not substitute these formulas for author-fitted k or label nominal composition measured. Percentage-point loss and relative percentage loss differ.

Reference cases: COD ratio0.26 →74%; TOC2593ppm/2053ppm → conditional reduction, retaining2059ppm narrative alternative; Figure11 researcher estimates require digitization uncertainty and differ from the narrative cycling-loss assertion. These examples specify future tests; no derived scientific observations were published in this task.

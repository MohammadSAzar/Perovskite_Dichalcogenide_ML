# Metric and unit work pending (Milestone3)

No validator changes in this checkpoint. The baseline probes document the existing limitations; do not use the new contract as evidence that these are fixed.

Required next implementation: bounded spelling recognition plus explicit quantity/dimension compatibility for inverse-time k, dimensionless R²/COD ratios/concentration ratios, concentration units including ppm, percentages, photocurrent and nominal weight fraction. Preserve original units. No ppm-to-mg/L conversion without its concentration basis. Weight%, removal% and mole fractions differ. H2 amount, amount-per-mass and rate dimensions remain distinct.

R² is fit metadata, not k. A dimensionless ratio is not already a removal percentage. TOC concentration is not TOC removal. Source conflicts and scoped quantitative blockers must continue to apply after unit recognition succeeds. Paper0016's ambiguous pH linkage must not be settled by a unit test.

Compatibility plan: add optional recognition/assessment functions to the existing validator interface, retain historical raw fields and classify unsupported legacy derivations as unassessable. Do not modify scientific enums or approve ML labels.

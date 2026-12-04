# Focused validator gap assessment

Validator: `scripts/validate_scientific_extraction.py`, unchanged at GitHEAD225ea2a4f28b696af8c81f2847bd6d5e8419d01d. Focused tests: `tests/corpus/extraction/test_scientific_snapshot_validation.py`, unchanged. This assessment uses13 small in-memory probes and read-only validation of the three relevant snapshots; it is not a scientific source adjudication or implementation change.

## V01 — bounded non-hydrogen vocabulary (confirmed, MEDIUM)
`known_units` at line364 and `UNIT_OR_QUANTITY_NOT_ASSESSABLE` at line368 accept `min^-1`, `min−1` and `%`, but omit `dimensionless`, `ppm` and superscript `min⁻¹`. Hydrogen normalization does not normalize unrelated kinetic-unit spellings. Legitimate COD/COD0 and TOC concentrations therefore receive unassessable/blocking flags. Standalone R² gets the same unit warning, although an explicit non-primary flag preserves NOT_A_PRIMARY_TARGET.

Actual affected records: Batch01 XB01-MEASUREMENT-0028–0032 (five COD ratios); Batch06 XB06-MEASUREMENT-0076 (R²) and0077–0085 (nine TOC concentrations, including conflicting2053/2059 assertions). This is15 unit warnings, not15 scientifically invalid values. Missing conditions and conflict flags are separate restrictions. Embedded Table2 `fit_R2` values are metadata and are not individually assessed by the measurement loop.

Smallest proposed change: a bounded, tested quantity/unit compatibility table for kinetic constants, fractions, fit statistics, concentration and percentages. Normalize spelling for recognition only; preserve original units. Treat ppm as reported concentration without automatically equating it to mg/L or inventing a density basis. Do not replace dimensionless ratios with percent strings to bypass the vocabulary.

## V02 — missing non-hydrogen dimension/metric-role checks (confirmed, HIGH)
Explicit dimension matching is hydrogen-specific around line372; the only additional general rate rule at line388 rejects a rate expressed as%. In isolated valid fixtures, `COD_ratio` with%, `TOC_concentration` with%, and `fit_R2` withmin^-1 all return PROVISIONALLY_USABLE without structural errors. These are synthetic negative probes, not claims those errors occur in the accepted snapshots.

The non-primary rule at line415 respects `is_primary_performance=False` and selected characterization names, but does not intrinsically recognize `fit_R2`. A mistakenly primary fit statistic can pass. This affects future safety more than current Table2 mapping, whose R² is correctly embedded as metadata.

Smallest proposed tests: COD/COD0 andC/C0 require dimensionless semantics; TOC_concentration must not silently accept a removal percentage; R² is dimensionless fit metadata/non-primary; percentage removal remains valid; kinetic k is inverse-time. Avoid a universal0–1 rejection for all observed ratios (ratios can exceed1); use bounded warnings and source context. Preserve conflict and missing-evidence blockers.

## V03 — derived-value provenance only presence-checked (confirmed, MEDIUM)
At line390, a derived record without `derivation` is withheld, but any nonempty text passes this gate. The probe string `placeholder with no input IDs or formula` passes with no DERIVATION_NOT_ASSESSABLE finding. This validator cannot establish the source operands, formula, same-assay denominator, or arithmetic correctness of a derived COD/TOC removal. No derived scientific row was created or approved here.

Smallest proposed follow-up: optional structured derivation metadata with input measurement references, operation/formula, units and condition compatibility; assess unsupported legacy derivations as NOT_ASSESSABLE without mutating history. Regression tests should reject invented denominator/zero initial concentration and incompatible tests; verify100*(1-ratio) and100*(1-final/initial) on independent synthetic operands, retaining conflicting input restrictions. Author-reported fitted k is not the same kind of calculation as a newly derived removal percentage.

## Schema and source-coverage limits
The schema already supports `fit_R2`, source observations, characterization and scoped reviews; no broad schema migration is needed for E01/E02. The validator cannot know that an article table or figure annotation was omitted: no source-derived table inventory is supplied to it. A lightweight audit inventory is a future coverage aid, not justification for an inference engine. Referential validity does not establish complete source coverage or resolve a source contradiction.

The existing focused tests emphasize hydrogen spelling/dimensions, scientific blockers, foreign keys and stimulus safeguards. Inspection found no focused COD-ratio/TOC-ppm/R² or operand-linked derived-percentage tests. No tests or code were changed, and the full suite was not run.

## Reproduced probe results

| Quantity | Original unit | Probe condition | Advisory result | Errors |
|---|---|---|---|---|
| apparent_rate_constant | min^-1 | otherwise fully specified synthetic fixture | PROVISIONALLY_USABLE | 0 |
| apparent_rate_constant | min−1 | otherwise fully specified synthetic fixture | PROVISIONALLY_USABLE | 0 |
| apparent_rate_constant | min⁻¹ | otherwise fully specified synthetic fixture | WITHHOLD_PENDING_REVIEW | 0 |
| fit_R2 | dimensionless | {"is_primary_performance": false} | NOT_A_PRIMARY_TARGET | 0 |
| COD_ratio | dimensionless | otherwise fully specified synthetic fixture | WITHHOLD_PENDING_REVIEW | 0 |
| concentration_ratio | dimensionless | otherwise fully specified synthetic fixture | WITHHOLD_PENDING_REVIEW | 0 |
| dye_removal | % | otherwise fully specified synthetic fixture | PROVISIONALLY_USABLE | 0 |
| TOC_concentration | ppm | otherwise fully specified synthetic fixture | WITHHOLD_PENDING_REVIEW | 0 |
| COD_ratio | % | otherwise fully specified synthetic fixture | PROVISIONALLY_USABLE | 0 |
| TOC_concentration | % | otherwise fully specified synthetic fixture | PROVISIONALLY_USABLE | 0 |
| fit_R2 | min^-1 | otherwise fully specified synthetic fixture | PROVISIONALLY_USABLE | 0 |
| COD_removal | % | {"derived": true} | WITHHOLD_PENDING_REVIEW | 0 |
| COD_removal | % | {"derived": true, "derivation": "placeholder with no input IDs or formula"} | PROVISIONALLY_USABLE | 0 |

Probe recommendations are diagnostics, not researcher-approved outcomes. Current three-snapshot structural validation returned zero errors; protected hashes were checked separately. No current QC approval was inferred from historical advisory fields.

## Authoritative workbook integration
Case24 specifically approves dimensionlessCOD ratios and derived reductions, while requiring separately tested validator enhancement; current implementation still has V01–V03 limitations. Case33's pairedTOC formula is appropriate and cached outputs match independent arithmetic. Case34 forbids replacing reportedtablek with endpoint-derived estimates. Unit recognition cannot override these restrictions. Case11's graph-derived values need distinct digitization provenance/uncertainty, not a fabricated author-table status. Historical stored advisory assessments need not match later researcher decisions; do not rewrite them automatically. No new validator change was made or recommended merely to force acceptance.

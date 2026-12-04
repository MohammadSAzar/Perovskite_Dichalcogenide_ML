# Confirmed issues and retained source conflicts

Counting convention: two confirmed extraction omission groups (10 source cells), zero confirmed numeric transcription errors, zero confirmed sample/test mapping errors in the inspected items. Three validator limitation groups are documented separately. No QC interpretation error is confirmed without the adjudication workbook. These counts are scoped, not a certification of complete papers.

## E01 — Table4 solution-colour cells omitted (LOW)
Paper PAP-NC01-0024, PDFp11 Table4: initial/final colours are EBT Dark Pink/Colourless; MB Blue/Colourless; CV Violet/Colourless; industrial effluent Bright Yellow/Light Yellow. All eight cells are absent from the extraction snapshot, including characterization/reviews. Numeric TOC and pH are present: `/measurements/76`–`/measurements/84` and `/conditions/67`–`/conditions/70` in Batch06. This is a localized scientific-extraction omission, not a numeric mapping error or evidence of a parsing failure.

Impact: qualitative corroboration of decolorization versus residual organic carbon is unavailable to later QC. It does not invalidate the recorded TOC concentrations. Proposed future correction: preserve these observations with Table4 provenance during authorized consolidation, without making colour an ML mechanism label. Researcher acceptance is required before integrating a correction; no new chemical interpretation is required to transcribe the cells.

## E02 — Two Figure6 fit-quality annotations omitted (MEDIUM)
Paper PAP-NC01-0016, PDFp8, Figure6c/d insets explicitly print r²=0.9833 (COD) and r²=0.9823 (UV-vis). Neither occurs anywhere in Batch01. The corresponding fitted k=0.025 min^-1 assertions exist at `/measurements/32` (XB01-MEASUREMENT-0033) and `/measurements/33` (XB01-MEASUREMENT-0034). Proposed future placement: separate fit-quality metadata attached to those source-specific fits, not new performance outcomes or replicate counts. The matching fit lines and source context support these proposed links, subject to researcher acceptance. Figure-only annotation extraction was incomplete; no evidence establishes a PDF parser as the cause.

## Confirmed source contradictions already retained — not extraction corrections
- PaperA Table2p10: LM-1/CV k=0.072 min^-1 is stored at `/measurements/51/value`; 72% removal and R²=0.9207 are also retained. Do not substitute a rate inferred from the endpoint. Under a simple first-order interpretation, the rate/endpoint consistency warrants source review; missing adsorption/fitting details prevent an automatic correction.
- Table2 misprints min^-1 beside several R² values. JSON `fit_R2` carries dimensionless semantics; source anomaly is mentioned in existing review. It is not legitimate to train on R² as a kinetic rate.
- PaperA p10 section4.2 calls 0.7120 min^-1 k; p11 Figure8c labels 0.7120 R². Batch06 `/measurements/74` and `/measurements/75` retain both with a shared conflict. No replacement k is justified by the R² annotation alone.
- PaperA Table4p11 gives final industrial-effluent TOC2053ppm; p10 narrative gives2059ppm. Batch06 `/measurements/83` and `/measurements/84` preserve both. Neither is a removal percentage.
- PaperB p8 reports0.016 atpH9 in a pH series and0.012 at0.7g/L in a dosage series; accompanying captions/settings give5mg/L RhB andpH9/0.7g/L. Batch01 `/measurements/15` and `/measurements/19` preserve separate groups and conflict flags. Unknown changed variables are not independent replicates.
- PaperB mass/mole ratio wording conflict is retained in `/pending_reviews/6`; nominal3:1 cannot become a measured mass fraction.
- PaperC CeCoO3 nominal naming versus CeO2/Co3O4 XRD assignments remains unresolved at Batch02 `/pending_reviews/4`. No phase adjudication is performed.

## Hypotheses and unavailable evidence — not confirmed defects
The request suggests QC cases11–12 and21–24 may have overlooked source data. No researcher-adjudicated workbook/log was located in the bounded searched directories or supplied for inspection. Therefore `PRESENT_BUT_MISINTERPRETED_IN_QC` is not assigned as a confirmed finding. PaperA's45 Table2 numeric items and16 Table4 numeric items are present; any later claim they are absent would be a QC interpretation problem, but that case history was not verified.

PaperB's Conclusion0.0061 min^-1 is already stored at Batch01 `/measurements/11` with explicit condition/attribution uncertainty. The main PDF has no numbered tables; TablesS1–S7 are referenced onp9 but unavailable locally. PaperC has no numbered main-text tables and no identifiable TOC result. Do not manufacture a table-omission or TOC finding for it. Its9% cycling-loss statement is present as a scoped unassigned observation, correctly distinct from98% dye conversion.

## Conditional calculations — report-only feasibility, no data repair
Using100*(1-final/initial), PaperA Table4 yields approximately99.54% EBT,99.53% MB,99.06% CV,20.83% effluent (2053ppm). The2059ppm alternative yields20.59%. These are derived audit calculations, not reported removal percentages or new measurements. Assay timing/comparability and effluent dilution remain prerequisites for reuse.

PaperB COD/COD0 values0.8,0.56,0.49,0.39,0.26 at10–50min support conditional derived COD reductions20,44,51,61,74%. They are already dimensionless ratios, not mislabeled percentages. A future derived record must retain source IDs, formula, denominator, time and restrictions; do not replace the ratios.

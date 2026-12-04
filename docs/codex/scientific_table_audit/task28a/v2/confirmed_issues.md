# Confirmed issues and retained source conflicts

Counting convention: two extraction omission groups (10 source cells), one extraction-review interpretation error (E03), zero confirmed numeric extraction transcription errors and zero sample/test mapping errors. Three validator limitation groups remain. One QC citation defect is confirmed (Q01); no incorrect final adjudicated numerical interpretation was found. These counts are scoped, not a certification of complete papers.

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

## QC workbook cross-reference now completed
The supplied workbook is authoritative for researcher decisions, not a replacement for original assertions. Relevant cases are11–12,21–24,32–34, verified by Review ID in REVIEW MATRIX and case worksheets. Table2's15k and15R² cells agree with the workbook and accepted JSON. Table4 concentrations and approved derived reductions also agree. Consequently these are not newly recovered extraction values.

Case34 explicitly rejects substituting an endpoint-derived0.00744min^-1 for effluent k and rejects0.7120 as validated k. The historical extraction already marks0.7120k and0.7120R² as conflicting assertions; retaining that raw record is not current approval. The workbook documents the correction/restriction but does not by itself prove that an earlier QC process actually used0.00744 as an accepted value. No historical numerical QC mistake is asserted without evidence of that state.

Case33 prefers Table4's2053ppm over text2059, preserving both. This is an explicit researcher preference now recorded in the audit; the earlier report's refusal to choose is not the current adjudication. Missing SI does not negate reported outcomes, while missing conditions remain limitations. Pending REVIEW MATRIX rows36–37 overlap parts of cases33–34; do not automatically close those separate rows.

Case11 supplies researcher-authorized approximate Figure11 readings, not original printed numbers: cycles1–5 C/C0≈0,0,.02,.14,.17, hence≈100,100,98,86,83% removal with~1–2percentage-point uncertainty. Their absence from the older extraction is not a confirmed omission of exact source data: it was explicitly pending graphical review. Case12's external oxide comparison remains researcher-supplied evidence; no external reference was accessed here. It does not verify a unique CeCoO3 phase. No TOC result belongs to these two cases.

## E03 — Unsupported composition-conflict inference in historical review (MEDIUM)
PAP-NC01-0024 Batch06 `/pending_reviews/10/issue` (XB06-REVIEW-0011) says0.095M/0.005M recipe does not match20/40/50% series. Sourcep2 section2.1 gives concentrations and50mLwater; p3 Figure1 narrative explicitly labels LM1/2/3 compositions. Concentration strings alone do not establish individual solid masses/final fractions. Case32 accepts author-nominal20/40/50wt%MoS2 and rejects a demonstrated contradiction or invented95:5sample. This is an extraction-review interpretation error, not wrong stored LM sample IDs or numerical table cells. Recommended future consolidation: preserve original review, record its supersession by case32, retain nominal-vs-measured distinction; do not rewrite history.

## Q01 — Narrow workbook citation error (LOW)
`CASES 11-12 - EVIDENCE!C3` says Figure2a, PDFpage3. The original Figure2a is on PDFfilepage4; page3 contains XRD narrative. REVIEW MATRIX!Q13 more broadly citespp3–4. Preserve the researcher decision exactly; propose a citation clarification only after authorization. This is one confirmed QC provenance defect, not a scientific value or phase-decision error.

## Conditional calculations — report-only feasibility, no data repair
Using100*(1-final/initial), PaperA Table4 yields approximately99.54% EBT,99.53% MB,99.06% CV,20.83% effluent (2053ppm). The2059ppm alternative yields20.59%. These are derived audit calculations, not reported removal percentages or new measurements. Assay timing/comparability and effluent dilution remain prerequisites for reuse.

PaperB COD/COD0 values0.8,0.56,0.49,0.39,0.26 at10–50min support conditional derived COD reductions20,44,51,61,74%. They are already dimensionless ratios, not mislabeled percentages. A future derived record must retain source IDs, formula, denominator, time and restrictions; do not replace the ratios.

## Exact authoritative decisions (unmodified cell values)

### Case11 — PAP-NC01-0012 — XB02-REVIEW-0002
`REVIEW MATRIX!P12`: resolved_from_figure_with_source_discrepancy

`REVIEW MATRIX!Q12`:

> Researcher requested Figure 11 values as quantitative source. At 20 min, C/C0 (graph-read estimates) cycles 1–5: ~0.00, ~0.00, ~0.02, ~0.14, ~0.17 => MB removal ~100%, ~100%, ~98%, ~86%, ~83%. Approximate graph digitization (not author-reported numeric table or instrument raw data); estimated precision ~1–2 percentage points. The text separately claims a 9% decrease after five cycles, which conflicts with apparent ~17 percentage-point decrease from the graph; preserve both; use digitized figures with explicit source and digitization uncertainty. DOI 10.1002/aoc.6911, PDF p.11, Fig.11.

### Case12 — PAP-NC01-0012 — XB02-REVIEW-0005
`REVIEW MATRIX!P13`: nominal_CeCoO3_phase_unverified_do_not_auto_map_MP_CMR

`REVIEW MATRIX!Q13`:

> Researcher requested independent powder-pattern comparison. Paper p.3 Fig.2a attributes its listed XRD reflections to CeO2 (JCPDS 00-034-0394) and Co3O4 (JCPDS 01-078-1969), not to a distinct indexed CeCoO3 phase. Comparing 12 author-listed oxide peak positions with independently published oxide references finds 10 within 0.35 degrees 2theta; two differ more. Strong match to oxide phases cannot establish single-phase CeCoO3. Preserve CeCoO3 as authors nominal composition, note CeO2+Co3O4 indicated by XRD, phase identity unverified; NO confirmed CeCoO3 structure/mapping to MP/CMR without independently indexed distinct evidence. No accessible authenticated CeCoO3 ICDD/ICSD experimental reference card was verified. DOI 10.1002/aoc.6911 pp.3–4 Fig.2.

### Case21 — PAP-NC01-0016 — XB01-REVIEW-0007
`REVIEW MATRIX!P22`: resolved_with_evidence

`REVIEW MATRIX!Q22`:

> Researcher accepts the mass-ratio interpretation for the nominal MoS2:SrTiO3-x sample series (1:1, 1:2, 1:3, 2:1, 3:1). Derived theoretical whole-composite wt.% for MoS2/SrTiO3-x respectively: 50.00/50.00, 33.33/66.67, 25.00/75.00, 66.67/33.33, 75.00/25.00. Retain source labels and conflicting mole-ratio wording as provenance; these fractions are nominal derived mass fractions, not analytical composition measurements.

### Case22 — PAP-NC01-0016 — XB01-REVIEW-0008
`REVIEW MATRIX!P23`: resolved_with_evidence

`REVIEW MATRIX!Q23`:

> Researcher accepts author-reported pseudo-first-order RhB degradation rate constant k=0.0061 min^-1 for SrTiO3-x, explicitly located in the Conclusion. Store as kinetic rate constant (inverse minutes), NOT percent removal, H2 evolution rate, or other performance proxy. Preserve conclusion-only provenance; do not impute unreported sample-specific test conditions or equate k with removal efficiency.

### Case23 — PAP-NC01-0016 — XB01-REVIEW-0009
`REVIEW MATRIX!P24`: resolved_with_documented_discrepancy

`REVIEW MATRIX!Q24`:

> Researcher accepts both independently reported pseudo-first-order RhB degradation rate constants at nominal pH 9, catalyst dose 0.7 g/L, RhB 5 mg/L: k=0.016 min^-1 (pH-series, Fig. 5b) and k=0.012 min^-1 (dosage-series, Fig. 6a). Preserve two separate test/measurement IDs and the unexplained within-source difference. Do not average, deduplicate, interpret as independent replicate runs, or infer an unreported experimental variable. Both are kinetic constants, not RhB removal percentages.

### Case24 — PAP-NC01-0016 — XB01-REVIEW-0011
`REVIEW MATRIX!P25`: resolved_with_derived_values

`REVIEW MATRIX!Q25`:

> Researcher accepts source COD/COD0 ratios as dimensionless measurements (0,10,20,30,40,50 min: 1.00,0.80,0.56,0.49,0.39,0.26). Derive COD reduction (%) = (1-COD/COD0)*100: 0,20,44,51,61,74%, respectively, linked one-to-one to original measurements, units and time points. This is COD reduction, not RhB discoloration or complete mineralization. Exact COD-specific test conditions not individually restated remain unknown; do not invent them. Validator enhancement should be separately tested to accept dimensionless concentration ratios and validate derivatives, without retroactive changes to accepted snapshots.

### Case32 — PAP-NC01-0024 — XB06-REVIEW-0011
`REVIEW MATRIX!P33`: resolved_with_evidence

`REVIEW MATRIX!Q33`:

> Researcher adjudication: accept the authors’ explicitly reported nominal MoS2 mass fractions and assign LM-1 = 20 wt.% MoS2 / 80 wt.% LaCoO3; LM-2 = 40/60; LM-3 = 50/50. The source Figure 1/XRD narrative explicitly defines these percentages. Stock concentrations 0.005 M MoS2 and 0.095 M LaCoO3 do not determine final mixed mass fractions absent volumes of each stock; therefore no demonstrated contradiction and no invented 95:5 sample. Treat these as author-reported nominal mass fractions, not measured composition. Link characterization and measurements to the specifically identified LM samples only where the paper identifies them.

### Case33 — PAP-NC01-0024 — XB06-REVIEW-0012
`REVIEW MATRIX!P34`: resolved_with_evidence

`REVIEW MATRIX!Q34`:

> Case 33 researcher review: Tables 2-4 and Fig. 7/8 support quantitative recording of dye removal (MB 96%, CV 95%, EBT 99% at 45 min under sunlight; real effluent 36% at 60 min) and TOC (Table 4: EBT 15.53→0.071 ppm, MB 26.01→0.121 ppm, CV 19.07→0.180 ppm, effluent 2593→2053 ppm). Derive TOC reduction only from matched initial/final values, preserving derivation. The article cites SI S2.4 for experimental conditions; catalyst mass, volumes, initial dye concentrations and irradiance remain unknown if absent. Text says final effluent TOC 2059 ppm vs Table 4 2053 ppm; prefer Table 4 while retaining disagreement. Do not reject performance measurements or phase evidence solely for missing SI.

### Case34 — PAP-NC01-0024 — XB06-REVIEW-0013
`REVIEW MATRIX!P35`: resolved_with_evidence

`REVIEW MATRIX!Q35`:

> Case 34 researcher correction: Table 2 is the authoritative source for explicitly reported pseudo-first-order k (min^-1) for MB/CV/EBT across LaCoO3, MoS2, LM-1, LM-2, LM-3; use Table 2 values verbatim with matching sample, dye, R2 and provenance. Fig. 8c labels 0.7120 as R² for industrial dye effluent, not k. Remove 0.7120 min^-1 as a validated effluent rate constant; do not replace with the estimated k=0.00744 min^-1 from 36% removal/60 min. Keep effluent k unknown pending reliable source-slope extraction. Flag anomalous LM-1 CV k=0.072 min^-1 for separate consistency check rather than silent alteration.

# Figure evidence evaluation

## Printed annotations

|Source|Metric/value|Embedded-text recovery|Review-assisted recovery|
|---|---|---:|---:|
|Paper0024 PDF11 Figure8c|R²=0.7120|0/1|1/1|
|Paper0016 PDF8 Figure6c inset|r²=0.9833|0/1|1/1|
|Paper0016 PDF8 Figure6d inset|r²=0.9823|0/1|1/1|

All three labels are raster-only. Original panel crops were visually checked. Human-confirmed transcriptions retain crop hashes, source figure/panel, printed-label modality and no sample/test ID. Automatic text extraction correctly returns review-required for3/3; no OCR was run. Two previously omitted R² annotations now exist as benchmark candidates, not added corpus measurements. Before, only1/3 had an accepted JSON destination.

The contradictory Paper0024 PDF10 narrative k=0.7120min−1 is a separate text observation with conflict status. Its PDF11 annotation remains fit_R2 with no printed unit. No effluent k is derived or selected. The2059ppm narrative assertion is also retained separately from Table4's2053ppm, with conflict provenance.

## COD text versus geometry

Paper0016 PDF9 explicitly lists COD/COD0=0.8,0.56,0.49,0.39,0.26 at10,20,30,40,50min and refers to Figure6c. Five source-identified numeric tokens are extracted from that paragraph; the ordered time association is human-confirmed and recorded. These are ratios, not percentages, not fitted rate constants and not independent replicates. No removal calculation is performed. Narrative0.025min−1 and the inset fit are not reinterpreted as COD ratios; no new rate assertion is inferred from the plotted line.

## Calibrated Figure11 estimates

Paper0012 PDF11 was freshly rendered at PyMuPDF scale2. Human selections identify numbered cycle panels, zero/one y ticks,0/20min x ticks and endpoint markers. The full-page PNG hash is recomputed from the original PDF before each conversion. Linear calibration supports inverted y coordinates; x=20min remains separate from y=C/C0. No automatic curve/legend detection is claimed.

|Cycle|Estimated C/C0 at20min|Coordinate-only y uncertainty|Earlier researcher estimate|
|---|---:|---:|---:|
|1|0.00|±0.01521|approximately0|
|2|0.00|±0.01521|approximately0|
|3|0.03|±0.01509|approximately0.02|
|4|0.14|±0.01509|approximately0.14|
|5|0.18|±0.01509|approximately0.17|

Five of five selected points have valid supplied linear calibration. All5/5 are within0.02 of the earlier approximate readings; this is agreement within a review tolerance, **not an instrument-accuracy success rate**. No exact graph ground truth exists. Coordinate uncertainty uses±4pixels; calibration-choice uncertainty is not independently measured. Error bars remain not_assessable. All estimates remain REVIEW_REQUIRED. Values rounded to0.00 are estimates at the axis baseline, not proof of exact zero residual concentration. No removal percentages are published.

## Unsupported and limited cases

- Three raster labels unsupported automatically; captured only through verified transcription.
- No arbitrary automatic axis, curve, legend or error-bar recognition.
- Logarithmic/unknown scales explicitly unsupported; synthetic tests demonstrate refusal rather than linear guessing.
- Fitted-line points, uncertain series, absent calibration/units and wrong image hashes yield no numeric observation.
- Figure11 has5review-assisted estimates; no other real plots were digitized.
- Table/figure evidence does not resolve the Paper0016 pH narrative/plot/QC inconsistency.

All10 non-table numeric assertions in the selected Milestone1 benchmark are represented as candidates:3printed annotations,5COD narrative values and2conflicting narrative values. The five Figure11 estimates are additional review cases, outside that exact-numeric benchmark denominator.

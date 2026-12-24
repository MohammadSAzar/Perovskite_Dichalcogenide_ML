# Multimodal evidence acquisition and extraction · v0.1

P3-T02 design for components 1–4 of the [accepted architecture](unified_architecture.md). Acquisition here means reading an authorized local source. No retrieval or scientific adjudication. [Reader contracts](modality_reader_contracts.md) define the proposed ports. [Backend strategy](extraction_backend_strategy.md) distinguishes available primitives from planned automation.

## 1. Information flow and responsibility

```mermaid
flowchart TD
 R[Scope and source revision] --> G{Identity and access gate}
 G -->|permitted| D[Page or part index and region discovery]
 G -->|unavailable or restricted| W[Coverage and review]
 D --> T[Text and equation spans]
 D --> B[Table segments and cell grids]
 D --> F[Captions, panels and printed labels]
 F --> P[Calibrated plots or qualitative features]
 D --> S[SI format dispatch and reference index]
 S --> N[Native fragments or same modality readers]
 T & B & F & P & N --> A[Anchored candidate assertions and proposed edges]
 A --> C[Contract checks and coverage reconciliation]
 C --> W
 C --> H[Scoped handoff to relationship resolution]
 C --> L[Seal blind predictions for independent scoring]
 H --> V[Phase 2 operational guards before use]
```

Discovery assigns regions and proposes relationships. Readers describe what each source displays. The adapter checks whether a candidate can inhabit an existing evidence contract. P3-T03 owns scientific binding and interpretation. P3-T04 owns execution scheduling. A reader cannot assign a resolved experiment, choose a preferred measurement, or apply an approved historical correction.

## 2. Source gate and region inventory

1. Take a requested work, document role, purpose and access decision. Keep source availability independent of screening, permission, review and SI dependency. For an available copy check the registered path and byte digest against its revision. Reject mismatches before parsing. For an inaccessible source retain its request and evidence of the limitation. Never open content on unknown clearance.
2. Enumerate physical pages or native parts first. Record expected, enumerated, attempted and failed units separately. Reconcile parser page indexes with declared page count and explicit references. A jump in printed pagination is a diagnostic only. Keep an unreadable page slot and continue safe siblings. If the container cannot be indexed, mark discovery unassessable. Never fabricate missing pages.
3. For PDF collect native words, blocks, vector rules and image placements separately. Retain raw glyph order, writing direction, rotation and bounding boxes before whitespace normalization. Use text coverage versus raster extent to flag image-only or mixed regions. An empty text layer is insufficient to classify a blank page. Keep OCR candidates separate from native text and suppress duplicate scheduling of overlapping tiles.
4. Compute candidate columns from persistent horizontal gaps between text blocks across vertical bands. Split bands at spanning headings, tables and figures. Order within columns using writing direction and vertical extent. Build precedence edges with anchor evidence. If the graph cycles or alternatives would change a claim, keep competing orders and restrict cross-block joins. Repeated headers and page furniture remain locatable with routing exclusions.
5. For XML walk structural elements with namespace-aware IDs and sibling ordinals. Keep mixed text and tail spans, inline super/subscripts, math, nested sections, cross-reference targets and table structures. The existing top-level section text is a retrieval aid. Retain the native tree path for attribution. Reject unsafe external resolution. A failed parse must not appear as a successful empty document.
6. Classify heading levels using explicit hierarchy first, then heading tokens, numbering and layout. Carry hierarchy only across supported boundaries. Index equations, lists, bibliography, footnotes, captions, panels, tables and supplementary mentions independently. Keep reference-list entries as citation targets. Exclude them from current-study measurement extraction. A literature comparison embedded in results still needs a cited-work role.
7. Propose table and figure regions from caption tokens, alignment, grid lines, whitespace, image bounds and vector clusters. Link caption, callout and object by local identifier, panel, order and geometry. Preserve orphan captions, contradictory labels, overlapping alternatives and continuation hints. Seal a versioned inventory before dispatch. Later discoveries create a successor with explicit prior-region mappings.

A discovery request exists even when no region is found. A region can be discovered but unread. A processed region can have no relevant candidates. These states have separate counters in the [coverage contract](modality_reader_contracts.md#5-coverage-and-denominators).

## 3. Text and scientific expressions

| Step | Proposed transformation | Required output or abstention |
|---|---|---|
| 1 Recover | Reconstruct lines from §2. Keep the original stream and a search copy with reversible offsets for ligatures, hyphens, whitespace and Unicode variants. | Emit source spans for every token. Retain alternative line joins when a minus, bond or formula could change. |
| 2 Route | Use heading roles and passage keywords to prioritize methods, results, discussion, captions and SI. Scan remaining in-scope spans for expressions and references. | Record scanned and skipped intervals. A passage filter cannot certify complete coverage. |
| 3 Tokenize | Protect formulas, element case, brackets, hydration dots, signed charges, oxidation states, Greek letters, subscripts, exponents, degree signs and unit products before punctuation splitting. | Preserve explicit equation labels, symbolic variables and unknown tokens. Do not evaluate equations here. |
| 4 Detect mentions | Combine formula grammar and dictionaries with definition patterns, alias lists and family notation. Tag host, dopant site, substitution, vacancy, component ratio, reference and unpaired control mentions. | Emit surface spans and possible roles. Keep nominal sample names separate from measured compositions. |
| 5 Parse numbers | Recognize signed decimals, powers of ten, limits, ranges, lists, fractions, paired values and uncertainty. Require consumption of the whole claimed numeric span. | Store parsed components separately. Preserve decimal ambiguity, approximation, SD/SE token and significant digits. No midpoint or default error. |
| 6 Scope units | Bind a literal local unit or propose a shared unit with span and grammatical scope. Track per-mass, per-area, time and photon bases. | Keep every competing unit. Split values and labels joined by “respectively” only with aligned explicit lists and unambiguous order. |
| 7 Propose stages | Detect reagent, amount, order, temperature, atmosphere and duration around preparation verbs. Separate adsorption, irradiation, bias, electrode, coupled stimulus, control and test conditions. | Retain step references and alternative branches. No transfer from synthesis conditions to a reaction. |
| 8 Extract assertions | Identify H2 amount/rate, pollutant endpoint, kinetic fit, AQE, cycle and signal mentions. Separate reported measurements, characterization observations, proposed mechanism and author interpretation. | Preserve reporting subject, source role, quotation, negation, hedging and comparator. A negated increase does not establish a decrease. |
| 9 Propose links | Index table, equation, figure, panel and SI callouts, citations and local definitions. Propose directed relations with supporting spans and alternatives. | Pronouns, proximity and repeated aliases cannot alone bind a sample or test. Keep disagreements. |
| 10 Serialize | Produce one anchored assertion per supported mention with shared group refs. Check span replay, required native fields and parent closure. | Keep unmatched expressions and diagnostics. Pass incomplete candidates separately to resolution. |

## 4. Tables and continuations

**Detect.** Prefer explicit XML/HTML grid structure when available. For PDF propose ruled grids from intersections and native table candidates. For borderless regions cluster word baselines and recurring column gaps, then check row alignment against independent header and stub bands. Compare alternative partitions by token containment, consistent column order and unexplained overlaps. Retain alternatives if the resulting value assignments differ.

**Reconstruct.** Keep one physical table segment per locator. Represent each merged cell once as an owner rectangle spanning grid slots. Reject double ownership unless explicitly shared. Build an ordered header path from enclosing column spans and a row path from hierarchical stubs. Keep blanks distinct from span children. Never forward-fill an empty label from the nearest row. Match continuation by explicit label or continuation cue plus compatible header, unit and column signatures. Keep page-local coordinates and repeated headers even when linked. Ambiguous continuity leaves separate segments.

**Interpret.** Preserve text, glyph bounds, row and column keys, caption and anchored footnote symbols. Collect candidate units and multipliers from the cell, each header level, caption and applicable notes. Require a unique supported interpretation for numeric binding. Preserve a documented override and its span. Otherwise retain conflicting units without conversion. Treat an em dash, blank, ND or inequality according to an explicit legend when present. Without a legend preserve the token and unresolved meaning. Do not turn missingness into zero.

**Split and attribute.** Parse multiple quantities into ordered child assertions with disjoint spans or explicit shared evidence. Preserve value/error, fit/statistic, endpoint/time and range relationships. Keep the original cell, exponent, precision and reporting role. A literature-comparison row does not establish an experiment by the current authors. Emit candidate references to samples, tests, figures and SI independently.

**Bounded fallback.** Classify layout origin as native structure, automatically proposed, configured or reviewer-confirmed. Record origin separately from confirmation. Existing PDF extract_table requires confirmation and a supported layout. Never manufacture confirmation from a detection score. Automatic candidates may use a future unconfirmed grid adapter with review status. Try one configured alternate segmentation on failure, then preserve the unresolved cell/region and request a layout review. Do not discard successful independent cells, or run the bounded percent_time grammar on arbitrary percentages.

## 5. Figures, plots and characterization

### 5.1 Captions and printed values

Build a figure group from the callout index, caption range and visual objects. Segment panels using whitespace, panel tags and borders. Retain shared captions and subclause spans, including ranges such as panels a–c. Associate sample/condition mentions as alternatives. Unlabelled panels do not inherit an adjacent label. A prose number referencing a figure is a text assertion even if a plotted series seems consistent.

For printed values preserve label and unit boxes, panel, glyphs or crop identity, method and any human transcription reference. Use the existing annotation reader only for supported grammar. Unreadable raster labels remain untranscribed unless an approved transcription exists. OCR output is a separate hypothesis. Label-to-series association requires a leader line, explicit legend or equivalent anchor. Keep overlay text, plotted points and fitted curves distinct.

### 5.2 Plotted data

1. Within each panel propose plot frames from axes, tick clusters, grid and aligned labels. Separate insets, multiple plots and twin axes. Map crop coordinates back to the exact full-page render before using the existing digitizer. Preserve render matrix, image digest, dimensions and coordinate origin.
2. Associate tick marks with numeric labels, signs, axis titles, unit multipliers and orientation. Keep alternative interpretations of rotated text. Test linear spacing against tick values and logarithmic spacing against logs of strictly positive values. Two points alone cannot distinguish the scales. Require explicit scale evidence or independent discriminating ticks. Broken, transformed, categorical or unresolved dual axes require specialized handling.
3. For each confirmed linear axis use two distinct anchor pairs (p0,v0), (p1,v1). Compute v = v0 + (p−p0)(v1−v0)/(p1−p0). Retain sign for inverted pixel coordinates. Check displayed bounds and additional ticks when available. Require a recorded calibration basis. Reject degenerate or contradictory calibrations and unsupported extrapolation. For a future approved log reader interpolate log(v) and invert, checking independent ticks and positive bounds. The current reader must abstain on log axes.
4. Link legend text to swatches, marker shape, line style and color. Propose series by consistent features across the plot. Preserve overlaps and alternate assignments. A fitted line is not a measured point. Record visible marker centers and error bars separately. For bars retain baseline, orientation, group, tip and stacking status. No height-to-value inference on a truncated or uncertain baseline. Line traces and bars need future adapters.
5. Use digitize_point only for an identified data point with supplied series evidence, calibration and positive finite pixel uncertainty. Record both axes, coordinates, image identity, value and reading error. For a linear axis the coordinate contribution is absolute slope times pixel uncertainty. Keep calibration residual, marker width, raster resolution and experimental error bars separate. Report precision justified by the uncertainty. Never label coordinate error SD or SE. No printed value field on estimates.
6. Abstain on missing series identity, unresolved curve intersections, indistinguishable markers, unsupported scales, unreadable ticks, inadequate resolution or mismatched render. Retain usable panel descriptions and independent labels. Every current digitized candidate requires review.

### 5.3 Characterization

| Region | Capture separately | Withhold from automatic inference |
|---|---|---|
| Spectrum or diffraction pattern | axis, units, trace offsets, peak labels, author indexing and cited assignments | unlabelled phase, absolute intensity from shifted curves, causal interpretation |
| Microscopy or elemental map | panel, scale bar, visual feature, author annotation and preparation context | particle-size distribution from a selected field, quantitative composition from color |
| Band diagram | energy reference, units, pH, drawn level, cited or measured origin | absolute conversion without reference, transport class from alignment |
| Charge-transfer schematic | arrow direction, endpoints, legend and explicit author proposal | verified mechanism, reviewed conclusion or ML class |

Record direct numbers, qualitative image descriptions, printed annotations, author interpretations and mechanism proposals as different assertion roles. Link supporting and contradicting claims without selecting a winner.

## 6. SI and cross-document relationships

Index local main and supplement revisions separately. Capture literal callout, referenced kind, label, panel, version hint and originating anchor. Index targets by work candidate, revision, main/SI role, object kind and label. Resolve explicit internal IDs first. Preserve multiple editions, duplicate S-numbers and ambiguous owner evidence as competing edges. File naming alone supplies an association candidate. Never borrow a missing supplement from another version by default.

Use the [native locator dispatch](modality_reader_contracts.md#2-native-locators) and the same modality readers where possible. If permission, association or compatibility is unresolved, restrict cross-document use. Separately permitted evidence may remain unbound. Retain expected but missing SI requests, broken references and inaccessible sources. Do not fetch anything. Traverse cross-references with a visited revision/anchor set and configured depth bound. A cycle produces a recorded edge, never infinite dispatch.

For repeated observations emit possible-duplicate edges with both source anchors. For incompatible values or contexts emit conflict candidates. Equal numbers alone establish neither identity nor independent replication. Hand off all alternatives to P3-T03 with original evidence intact.

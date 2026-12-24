# Modality reader contracts · v0.1

Proposed local ports under [P3-T01 scientific contracts §§1–2](scientific_data_contracts.md). Use the existing envelope with ref, contract_version, run_ref, stage, owner, sources, parents, field_evidence, missing, restrictions and outcome. No migration. Names below describe proposed adapter data unless explicitly identified as native. A plus means one or more, * means zero or more, ? means optional. Required information missing from a complete record forces an incomplete candidate or diagnostic.

## 1. Ports and invariants

```text
discover(request, config) -> inventory + discovery ledger
read(allowed_revision, region_ref, config) -> fragment* + candidate* + edge* + diagnostic* + one coverage
adapt(candidate, anchors) -> PDF observation | native assertion | quarantine diagnostic
```

All ports are proposed Python 3.10 interfaces. The terminal record commits a bounded attempt. An interruption leaves an incomplete attempt for recovery, never a successful empty result.

| Object and mapping | Required data | Optional and integrity conditions |
|---|---|---|
| Source request · EXTEND work/revision | request_ref, role, requested purpose, availability, access decision ref/status, expected scope | DocumentIdentity? only for an available copy. For reading require verified document_id, source_version, byte digest, verified relative path and authorized purpose. Include association and compatibility evidence for cross-document use. |
| Reader config · NEW | reader ID/version, input contract, supported formats and roles, method, configuration digest, resource limits, mode (blind or assisted) | Layout, crop, dictionary, model, prompt, calibration or reviewer refs? Pin all consumed revisions and render settings. Reject answer-bearing inputs in blind mode. |
| Inventory · EXTEND region | inventory_ref and version, request_ref, source revision, unit ledger, ordered region refs*, discovery status per requested unit/modality | prior inventory?, supersession links*. Region identity scoped to revision. Persist opaque key-to-anchor map across retries. Changed boundaries require a new revision. |
| Region · EXTEND DocumentTextResult | region_ref, locator, kind, routing modality, discovery method, processing status, scope | parent?, reading-order alternatives*, caption/footnote refs*, continuation edges*, geometry?. Parent graph acyclic. Keep overlap links distinct from containment. |
| Fragment · NEW native assertion input | fragment_ref, region_ref, locator, raw expression or protected pointer, method, source role and transform refs* | comparison copy?, offset map?, render digest?. Retain original control characters, symbols and geometry where supported. |
| Candidate · EXTEND assertion | candidate_ref, fragment refs+, assertion kind, evidence origin, extraction method, parse status, review status, conflict refs*, alternatives*, precision and uncertainty states | displayed text?, parsed finite scalar or typed components?, original unit?, metric hint?, qualifier?, basis?, uncertainty payload?, attribution edges*. Original and parsed values have separate field anchors. |
| Edge · EXTEND CandidateLink | edge_ref, from_ref, relation, evidence refs+, status, direction | target_ref? or unresolved literal, alternatives*, scope?. Only existing sample/test/condition targets enter CandidateLink. A mention without a registry ID remains an unbound edge. |
| Coverage / diagnostic · EXTEND run manifest | scope key, attempt ID, method version, terminal outcome, detection state, counts, diagnostic refs* | retry_of?, review refs*, remaining extents?. See §§4–5. |

Use the accepted identity tuple (namespace, entity_kind, stable_id, revision). Candidate identity includes the source partition, physical anchor, assertion role and component ordinal through a persisted key map. Distinct mentions retain separate IDs even when displayed text matches. Retries reuse stable keys only for unchanged anchors. Every transformation records input and output refs, field mapping, method/version, parameters and any lossy step. Replay must recover the original span or report a locator failure.

## 2. Native locators

A locator is a discriminated side record with source_ref, digest, kind, locator_version and exactly one payload below. Character offsets are zero-based, half-open Unicode code point intervals in a named original stream. Include encoding, parser version and a reversible source mapping for transformed text. Spatial boxes use ordered corners, frame, units and orientation. Never use sentinel PDF pages.

| Format / mapping | Required payload and route | Limits |
|---|---|---|
| PDF main or SI · REUSE SourceLocation + EXTEND geometry | Native paper_id, document_id, document_version, pdf_path, pdf_sha256, 1-based pdf_file_page, source_description, nullable section/table_id/figure_id/panel_id/caption_reference and footnote_references list. Side record for block/word range, points or render pixels, rotation and transform. | Distinguish printed page and physical page. Include exact crop or render identity for visual evidence. |
| XML · EXTEND existing section reader | part, namespace-aware element path with sibling indices, node ID when present, text/tail selector and span | Preserve nested elements, MathML and cross-reference attributes. Flattened text alone cannot locate a field. |
| HTML · NEW | local part, parser identity, DOM path, node ID if available, text span or table cell | Inert local parse. Disable script execution and external loads. Mark unavailable dynamic content. |
| DOCX · NEW | package part, paragraph/run or table/row/cell path, text span, relationship ID for media | Preserve merge markup, revisions and footnotes. No inferred pagination or external relationship traversal. |
| XLSX · NEW | workbook revision, sheet name and native ID, A1 cell/range, merged owner and number format | Preserve formula, cached value and displayed text separately when present. No recalculation, macro execution or inferred cache freshness. Unavailable display stays null. |
| CSV · NEW | encoding, dialect, logical record number, physical line range, field index, header path and raw field span | Keep quoting, multiline records, duplicate header positions and locale ambiguity. |
| Image · NEW | image digest, frame index, native dimensions, pixel region and orientation | Store crop-to-original transform. Never attach a synthetic PDF anchor. |
| Other · NEW diagnostics only | source_ref, format evidence and reason | Unsupported format retains the source request. No fabricated region or assertion. |

## 3. Evidence compatibility boundary

| Reader output | P3-T01 destination and mapping | Admission rule |
|---|---|---|
| PDF prose or caption number | REUSE EvidenceObservation reported_numeric / text | Preserve displayed text and explicit figure mention separately from the numerical claim. |
| PDF cell assertion | REUSE reported_numeric / table + EXTEND grid side record | Require table_id. Record segment, physical cell, row/column index and spans, ordered header and stub paths, raw text, label, footnote edges, original units with anchors, numeric parse and child ordinal. |
| PDF printed annotation | REUSE figure_label_numeric / printed_figure_label | Require figure_id and visible wording or confirmed transcription provenance. No series assignment from location alone. |
| PDF plotted point | REUSE graph_digitized_estimate / plotted_point and GraphReading | Require figure_id, original_displayed_value null, graph_reading, precision and uncertainty descriptions, calibration and review status. Keep x and y plus error bounds. |
| Qualitative, symbolic, unresolved or non-PDF | NEW native assertion companion or REUSE unresolved_source_assertion where all native constraints hold | Preserve source role and unresolved candidates. Unsupported conversion to native PDF contract must not discard the assertion. |
| SI object | EXTEND revision and cross-document edge | Route by actual format. Include origin and target revision refs, literal callout and association evidence. |
| Claim or condition mention | EXTEND scoped links → claim, condition or preparation candidate | No assertion becomes a reviewed mechanism, experiment or normalized quantity at this boundary. |

Keep `scientific_evidence/0.1` strict. Supply required nullable keys and lists explicitly. Null numeric_value and original_unit require their native missingness markers. Conflicts and unresolved source assertions require REVIEW_REQUIRED. Preserve exact scientific expressions including ±, inequalities and multipliers in the fragment even when a native observation contains only a numeric child. Use parse states exact, qualified, range, composite, ambiguous, missing or unsupported. Never put the midpoint of a range, threshold of a censored value or unsupported glyph interpretation into an exact scalar slot. Keep human transcription, model confidence and measurement uncertainty distinct.

Validate native objects and then validate_evidence_collection on the complete relevant parent graph. Unknown locators, cycles, duplicate observation IDs or orphan parents quarantine affected candidates. Preserve diagnostics and original fragments. A future adapter may project native non-PDF assertions into supported scientific dictionaries only with complete evidence and field bindings. Until then retain them outside PDF validation and deny unsupported operations.

## 4. Failure and review

Each diagnostic has diagnostic_ref, stage, code, scope_ref, affected fields, anchor refs, attempted method, retry eligibility, preserved outputs, blocked operations and optional alternatives. One review item groups related diagnostics by source revision, scope and question. Attach candidate refs, exact competing spans, missing inputs, context needed and proposed safe fallback. Record reviewer authority and disposition via P3-T01 review/effect records. No repeated queue entries for unchanged retries.

| Family and example codes | Response and escalation |
|---|---|
| SOURCE_UNAVAILABLE, ACCESS_UNCLEARED, IDENTITY_MISMATCH | Stop affected source. Keep request. Researcher resolves access or registration. |
| INDEX_FAILED, PAGE_GAP, ORDER_AMBIGUOUS, REGION_NOT_FOUND | Preserve unit ledger and fragments. Retry only bounded safe alternate parser or review structure. |
| UNSUPPORTED_FORMAT, UNSUPPORTED_LAYOUT, LOCATOR_INVALID | Keep native reference. Request adapter or explicit layout. No guessed coordinates. |
| OCR_UNREADABLE, TOKEN_AMBIGUOUS, UNIT_CONFLICT, HEADER_CONFLICT | Preserve alternatives and local spans. Withhold affected numeric binding. |
| SCALE_UNSUPPORTED, SERIES_UNBOUND, RENDER_MISMATCH | No digitization. Request scale, series or verified render evidence. |
| VERSION_UNRESOLVED, SI_UNBOUND, SOURCE_CONFLICT | Retain separate assertions. Block disputed joins and dependent operations. |
| RESOURCE_LIMIT, PARSER_FAILURE, CONTRACT_FAILURE | Record last safe cursor and rejected payload refs. Retry within approved budget or quarantine. |
| GUARD_MISSING, GUARD_VETO, REFERENCE_EXPOSURE | Deny affected use or isolate contaminated prediction run. No retry through a weaker path. |

## 5. Coverage and denominators

Freeze the scope before measuring it. Track source request → discovery unit → region request → attempt → candidate. An expectation from a figure callout without a matching region stays in discovery. It never creates a fictitious detected region.

| Situation | Accounting record |
|---|---|
| Source unavailable or access denied | Request inaccessible, discovery not assessable. Keep reason separate from physical absence. |
| No matching region after scan / no usable scan | Discovery not_found / not_assessable with unit and modality. Neither proves absence. |
| Region discovered but skipped | Processing not_started. At run close terminal abstained with explicit policy or budget reason. |
| Unsupported layout or modality | Terminal unsupported, preserve locator. |
| Attempt failed | Terminal failed if no usable work. Partial if some independent subregions succeeded, with failed extent recorded. |
| Partial extraction | Terminal partial with emitted, rejected and unprocessed extents. |
| Successful extraction | Terminal complete, detection candidates_present. |
| Exhausted supported scope with no relevant evidence | Terminal complete, detection none_detected and explicit search scope. |
| Ambiguous evidence | Review flag and reason independent of completeness. Abstained if no safe parse, partial for mixed results, complete if all alternatives were captured as requested. |

One terminal per (run, inventory revision, region, requested reader task) at reconciliation. Count distinct physical regions separately from reader tasks. Keep prior attempts but count only the committed terminal per key. A fallback replaces the terminal result, never the history. Unfinished runs report outstanding keys. For a closed run, requested tasks equal complete + partial + abstained + inaccessible + unsupported + failed. Use detection unknown when processing was insufficient.

- **Source availability:** distinct locally verified copies linked to requested slots, counted once per fulfilled slot / all requested slots, stratified by main and SI. Separately report permission and version status. Unknown SI existence stays outside confirmed expected-file denominators with its own count.
- **Discovery:** assessed units / requested units by modality. Separately report explicit referenced objects located / expected referenced objects. Unknown discovery recall requires independent annotation.
- **Processing:** completed tasks / frozen requested tasks. Report partial and all other outcomes separately. Do not mix page, figure and cell counts.
- **Candidates:** unique emitted assertion IDs per region, plus attempted fragments, rejected fragments and child assertions separately. Report native-compatible, companion and quarantined counts as disjoint routing outcomes. Review and conflict flags may overlap.
- **Scientific coverage:** independently matched eligible reference assertions / eligible scorable reference assertions for a frozen task. Precision uses matched predictions / scorable predictions under a predeclared matching policy. Report duplicate, inaccessible, unscorable and abstained units separately. Zero denominator gives NOT_ASSESSED.

Synthetic example only: one expected SI missing and one permitted PDF yield one fulfilled slot of two. Of three requested PDF tasks, one is complete with no detections, one partial with two candidates and one unsupported. Processing completion is 1/3. Scientific recall is unassessed.

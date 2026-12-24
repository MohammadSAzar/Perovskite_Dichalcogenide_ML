# P3-T02 · Multimodal design review

## 1. Position and deliverables

Researcher transfer at main `6a3674de838d8496ed33ae509a59307ce700b7ca`. Phase 3 IN_PROGRESS, P3-T01 ACCEPTED_WITH_LIMITATIONS, 1/4 packages accepted on entry. A01–A08 are approved design decisions. This supersedes older pending wording within that scope. No new engineering or scientific approval follows.

Read directly in this directory: [unified architecture](unified_architecture.md), [scientific contracts](scientific_data_contracts.md), [approved decisions](architecture_decisions.md) and [T01 handoff](p3_t01_handoff.md). These remain unchanged. The new documents specialize the accepted ports without a proposed amendment.

- M = [multimodal_extraction_architecture.md](multimodal_extraction_architecture.md). Discovery and reader workflows with bounded fallback.
- C = [modality_reader_contracts.md](modality_reader_contracts.md). Proposed reader inputs, native locator variants, evidence adapters, failure and coverage ledgers.
- B = [extraction_backend_strategy.md](extraction_backend_strategy.md). Local baseline, enhancement tradeoffs, operational safeguards and synthetic fixture oracles.
- H = this handoff. Capability trace, review decisions and acceptance criteria.

## 2. Focused source map

Paths are relative to the repository. Source inspection established implementation boundaries without executing any reader.

| Under src/psk_tmd/corpus/documents/ | Inspected seam and consequence |
|---|---|
| identity.py | DocumentIdentity, relative path, digest and DOI association checks. Separate registry binding and byte verification required. |
| document.py | DocumentBlock, DocumentPage, DocumentSection, DocumentTextResult. PDF/XML only. Preserve geometry and native positions alongside. |
| pdf_text.py | extract_pdf_text reads PyMuPDF blocks, normalizes whitespace and skips empty text. Original offsets and reading order need independent capture. |
| xml_text.py | ElementTree, get_local_tag, get_element_text, find_top_level_sections, extract_xml_text. Section text does not retain every node anchor. |
| sections.py | SectionedTextBlock, detect_section_heading, assign_pdf_block_sections, classify_xml_section. Extend to hierarchical section candidates. |

| Under src/psk_tmd/corpus/extraction/ | Inspected seam and consequence |
|---|---|
| passages.py | RelevantPassage, split_into_paragraphs, find_matched_terms, select_page_passages, select_section_passages, select_relevant_passages. Keyword recall is unverified. |
| pdf_evidence.py | ExtractionResult observations/regions/reviews, normalized, parse_number, verified_pdf, region_text, discover_tables and extract_table. Discovery requests review. Layout needs confirmation, caption, row and header evidence. Existing _fields modes text, number, stacked_performance and percent_time are bounded. |
| pdf_evidence.py | figure_annotation supports embedded or confirmed printed K/R² with a scale-2 crop. text_figure_assertion requires explicit mention and number. linear_coordinate and digitize_point require supplied calibration and series evidence. Full-page render scale must be positive and at most 8. |
| evidence.py | SourceLocation, CandidateLink, EvidenceObservation, GraphReading, AxisCalibration, preserve_evidence_distinctions and validate_evidence_collection. GraphReading holds a point and two axes. AxisCalibration can describe logarithmic scales but that does not implement their conversion. Incomplete calibration forces review. |
| scientific_rules.py and scientific_validation.py | from_evidence, evaluate_evidence, evaluate, historical, parents and consume. Reuse the operational boundary. Overlay and validator obligations are inherited from T01, without re-auditing scientific decisions. |

Dependency scope: pyproject.toml Python requirement and targeted requirements.txt declarations. No environment inventory, package changes or claim of installed optional backends. Applicable guidance under docs/codex/ includes PROJECT_MEMORY_INDEX.md, CHAT_HANDOFF.md, CURRENT_STATE.md, PROJECT_CONTEXT.md, SCIENTIFIC_RULES.md and WORKFLOW_PROTOCOL.md. Latest researcher authorization governs current progress.

## 3. Proposals for review

| Proposal | Reason and boundary |
|---|---|
| M01 Record a source-unit ledger before region dispatch. | Prevent missed regions and budget skips from appearing as negative scientific findings. |
| M02 Preserve native locators and exact fragments with reversible offsets. | Keep non-PDF and qualitative evidence without changing the strict PDF contract. |
| M03 Record layout origin, assistance and confirmation separately. | Prevent auto-detection from silently becoming researcher confirmation. |
| M04 Limit initial plotted numerical output to verified linear point evidence. | Leave log, line, bar and mixed-axis automation gated by calibration and independent fixtures. |
| M05 Keep one terminal record per scoped task, retaining attempts separately. | Prevent retries, continuations and child assertions from inflating coverage. |
| M06 Seal blind predictions before answer-bearing integration. | Retain operational vetoes without contaminating independent scores. |

Researcher review is requested for this design and its Phase 4 minimum. Persistent storage choices, external dependencies, resource ceilings, review policy changes, benchmark partitions and thresholds require later authorization. No additional scientific adjudication is requested.

## 4. Design acceptance checklist

| Criterion | Assessment | Exact sections |
|---|---|---|
| AC-01 Repository grounding | SUPPORTED | H §2, B §1 |
| AC-02 Structure and discovery | SUPPORTED | M §2, C §1 |
| AC-03 Scientific prose | SUPPORTED | M §3, B §4 |
| AC-04 Complex tables | SUPPORTED | M §4, C §3 |
| AC-05 Figure and graph evidence | SUPPORTED | M §§5.1–5.3, H §2 |
| AC-06 SI and cross-document evidence | SUPPORTED | M §6, C §2 |
| AC-07 Shared ports and provenance | SUPPORTED | C §§1–3 |
| AC-08 Coverage and abstention | SUPPORTED | C §§4–5 |
| AC-09 Hybrid strategy and resource bounds | SUPPORTED | B §§1–2 |
| AC-10 Scientific authority and guards | SUPPORTED | B §3, C §3 |
| AC-11 Independent evaluation isolation | SUPPORTED | B §§3–4 |
| AC-12 Phase 4 capability and fixture boundaries | SUPPORTED | B §§1,4, M §§3–6 |

These ratings address specifications. They do not establish executable coverage, accuracy or acceptance. Key risks are silent misses in discovery, loss of chemical typography, merged-table ambiguities, uncertain plot calibration, source-version mismatch and inadvertent assistance leakage. Retain the corresponding diagnostics even if other regions succeed.

## 5. Continuation boundary

After independent review and researcher authorization, P3-T03 should consume fragment, candidate, edge, missingness and restriction records. Define scientific resolution for identity and scope, experimental context, conflict and duplicate handling, metric and basis compatibility, guarded derivation and reviewed interpretation. Preserve unresolved alternatives and typed reasons. P3-T04 owns detailed orchestration, checkpoint sequencing and implementation ordering. Neither task starts here.

Only design documentation was created. No production code, migrations, tests, validation runs, scientific source access, extraction, Git, network, dependency installation or PPKS refresh.

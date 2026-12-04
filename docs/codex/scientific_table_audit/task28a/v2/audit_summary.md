# Task28A — table extraction coverage and fidelity

Audit date:2026-11-15. Repository:`D:\PhD\Implement\psk-tmd-ml`. Branch:`main`; HEAD:`225ea2a4f28b696af8c81f2847bd6d5e8419d01d`. Initial Git status:`?? docs/codex/refactor_audit/`. Project context/scientific/workflow/refactoring guidance read; CURRENT_STATE is a historical handoff, not current-content authority. Scientific sources are read-only; only the five requested report files are created.

## Reviewed source inventory

| Paper | DOI | Document | PDF pages | Source version | Main tables examined |
|---|---|---|---:|---|---|
| PAP-NC01-0024 | 10.1016/j.susmat.2024.e01225 | DOC-BATCH04-0008 | 15 | Publisher-formatted Elsevier article PDF | 3:Tables2–4, PDFp10–11 |
| PAP-NC01-0016 | 10.1016/j.colsurfa.2024.135993 | DOC-BATCH03-0008 | 11 | Publisher-formatted Elsevier article PDF | 0: no numbered main-text tables |
| PAP-NC01-0012 | 10.1002/aoc.6911 | DOC-BATCH03-0004 | 13 | Publisher-formatted Wiley article PDF | 0: no numbered main-text tables |

PaperA Table2: five sample rows with three pollutant groups (MB,CV,EBT), each with removal%,k,R². All45 numeric cells map correctly, including15 embedded fit_R2 values. Several R² entries have a printed min^-1 unit anomaly; LM-1/CV printedk0.072 is preserved. No k was substituted with a rate derived from percentage removal.

Table3: eight literature-comparison rows and one current-work row grouping four applications. The cited rows are not measurements of the current paper. Current-work96/95/99% dye outcomes,36% effluent, sunlight and45/60min timings are already represented. Its grouped brace/45 placement is ambiguous for the effluent; explicit60min text is retained. No cited300W source is imported into this study.

Table4: four pollutant rows, initial/finalpH, initial/finalTOCppm and initial/finalcolour. All16 numerical cells are present with correct pollutant/sample association; the eight colour cells are absent. There are no substantive footnotes supplying missing reaction conditions. Figure8cp11 directly labels0.7120 asR²; p10 prose calls it k. Both are retained in JSON.

PaperB: PDFp8Figure6insets andp7–10 narrative/Conclusion checked; composition wordingp2–3/7–8 checked. TablesS1–S7 are only referenced onp9 and are unavailable.0.0061min^-1,0.016/0.012min^-1 and five dimensionlessCOD/COD0 values are already present with restrictions. The two printed fitR² values are omitted. Figure-only numerical ratios are not percentages; no curve digitization was used.

PaperC: no main-text table or identifiableTOC result found. Targeted figures2(p4),7(p8),8/9(p9),11/12(p11), and associated narrativep3/8/10–11 were inspected. MB/RhB/MO conversion and k are correctly present;9%cycling loss remains an unassigned scoped observation. NominalCeCoO3 versusCeO2/Co3O4 XRD evidence is explicitly unresolved, not silently repaired.

## Results and failure location (v2 with authoritative workbook)

- **2 confirmed extraction omission groups (10 cells):** Table4 colours (8;LOW) and Figure6R² annotations (2;MEDIUM).
- **0 confirmed numeric transcription errors;0 confirmed sample/test mapping errors** among inspected items.
- **3 confirmed validator limitation groups:** non-hydrogen vocabulary(MEDIUM), quantity/dimension and fit-role enforcement(HIGH), derived-input provenance validation(MEDIUM).
- **1 extraction-review interpretation error (E03)**: unsupported concentration-to-composition contradiction claim superseded by case32.
- **1 QC citation defect (Q01)**: Figure2a page3 vs actualpage4; no confirmed erroneous final adjudicated numeric values. Correct source numbers already in JSON are not extraction omissions.
- Known source contradictions remain SOURCE_DOCUMENT issues. Preserving them is correct extraction, not an instruction to select whichever value seems plausible.
- No parsing failure is established. Fresh offline text plus original rendered pages were checked; original extraction-parser logs were not available to assign a PDF parsing cause.

Counts above are grouped actionable issues, not repeated matrix-cell counts. The matrix also contains correct mappings, source contradictions and availability/coverage findings.


## Protection and verification

All three registered PDFs exist and match immutable paper-record hashes. Accepted Batch01/02/06 hashes match the Batch07 manifest; all protected sources below were verified before reports and rechecked after writing. Registry/screening, nine historical extraction snapshots and validator/tests were not modified. No network, OCR, PDF acquisition, schema edits, dataset repairs, scientific approvals, Git commit or push.

The CSV uses the requested21 columns. Each non-missing JSON pointer is programmatically resolved against the actual accepted snapshot. `MISSING` means confirmed absent source item; `NOT_APPLICABLE` means no corresponding current-study record is warranted or available. Scalar values were checked against source-derived transcriptions; trailing zeros in numeric JSON are not errors. The linked_record_id refers to the actual record; sample_id may be blank for condition/provenance-level findings. The JSON path includes the snapshot-relative filename and an RFC6901-style pointer.

## Limitations

- Target-associated filename search underdata/raw/literature found only the three main PDFs, no verified supplement. PaperA S2.4 methods and PaperB TablesS1–S7 remain unavailable; contents/counts of their rows are not guessed.
- The exact supplied QC workbook was opened read-only as XLSX ZIP/XML, including stored formulas and cached values; no Excel save/recalculation occurred. Cases11–12,21–24,32–34 were verified by Review ID. Earlier lack-of-workbook limitations are resolved. External reference citations in case12 were not fetched or independently reverified.
- No complete scientific re-extraction, full51-paper reconciliation, or proof of ML readiness is intended. H2 amount/rate normalization is not instantiated by these inspected table items and was not changed.

## Execution audit

PowerShell `Get-Location`, `git branch --show-current`, `git rev-parse HEAD`, `git status --short`: exit0; expected main/HEAD and pre-existing untracked directory. Read-only Get-Content/rg discovery commands inspected guidance, validator/tests and target filenames; empty workbook matches are not evidence that no workbook exists elsewhere.

` .\venv\Scripts\python.exe -X utf8 -B "$env:TEMP\task28_inspect.py" `: exit0, registered PDFhash checks and table/text inventory. PyMuPDF emitted a fitz API deprecation warning; later reads usedpymupdf. No install/change was made.

` .\venv\Scripts\python.exe -X utf8 -B "$env:TEMP\task28_probe.py" `: exit0;13 in-memory validator probes. Read-only `validate(...,check_hashes=False)` on three accepted snapshots:zero structural errors; source hashes independently verified. This flag avoids repeating historical validator-code hash checks and does not replace integrity verification. No full pytest suite was run.

` .\venv\Scripts\python.exe -X utf8 -B "$env:TEMP\task28_report.py" `: generates only these five audit deliverables, exclusively; resolves CSV pointers, checks row structure and verifies protected hashes before/after. Final outcome is reported in the completion message. Temporary scripts are not production modules or dataset layers.

## Recommended next action

Decision2: bounded expansion to selected metric families (estimated4–6 papers/6–12 tables or insets), using the now-available adjudication log. See phase_b_recommendation.md. Do not start PhaseB or modify scientific data in this task.

## Protected source hashes (SHA-256)

- `data/interim/corpus/paper_document_registry_v0_1/registry_snapshot.json`: `daa7f7f340061f7b34dff604f18ad5daafb01d978d981d00e2160c17c83e95a7`
- `data/interim/corpus/scientific_extraction_pilot_v0_1/extraction_snapshot.json`: `250b9426c19c7bf55a5b7c74824e130ef5bec1b847947c58fa1dfb8ec1021fe7`
- `data/interim/corpus/scientific_extraction_validation_v0_1/validation_snapshot.json`: `0707766cbb2e469d8497268935e8492ada78729c05aba413abb9211f6763cc54`
- `data/interim/corpus/scientific_extraction_batch01_v0_1/extraction_snapshot.json`: `f55abf67055b0445f4c42268f7625f8d9656cacafd636ee3e008ae63a838375f`
- `data/interim/corpus/scientific_screening_v0_1/screening_snapshot.json`: `d61b47383b19068a7428328b86491d6fd7cb27a37e8028f01592acb26af15b34`
- `data/interim/corpus/bibliographic_enrichment_v0_1/bibliographic_enrichment.json`: `0290e53a36233ccaeeb330a1fcb9171c9179831ade74fddfc0330d1920724599`
- `data/interim/corpus/scientific_extraction_batch02_v0_1/extraction_snapshot.json`: `19846d7f5e918c1f2741745db0e61d517df7505db293d57644acafd40e47ac6b`
- `data/interim/corpus/scientific_extraction_batch03_v0_1/extraction_snapshot.json`: `b1baee942e8cbf859a5a2b9ce417b4c83645a075475e567df0caa2f1717a473b`
- `data/interim/corpus/scientific_extraction_batch04_v0_1/extraction_snapshot.json`: `517a843415b238fcd3dae6d4caee79dae8b58e08611d6a10e4c6ddda57e0d8cf`
- `data/interim/corpus/scientific_extraction_batch05_v0_1/extraction_snapshot.json`: `28a30769f02ee49e23f9b21d21dc8b129cd9ba7f5fe3594462afd5a3d87cdb02`
- `data/interim/corpus/scientific_extraction_batch06_v0_1/extraction_snapshot.json`: `b68135a660cfd50e70edfe9080cab8eff4ff421866dd9a332b71bce7299e0097`
- `data/interim/corpus/document_identity_pilot_v0_1/document_identities.json`: `fe509895517da72f9177400a7f2a6747109e71122cd97034300f3f4c02736c38`
- `data/interim/corpus/document_identity_batch02_v0_1/document_identities.json`: `06a382b428bafdea86731bba8ea29c1009251a723b19f9d37d37b7da62f9f8ad`
- `data/interim/corpus/document_identity_batch03_v0_1/document_identities.json`: `6741405f73762bec88d4d4836b244f1efca86b4148b76c498d83208813443890`
- `data/interim/corpus/document_identity_batch04_v0_1/document_identities.json`: `2e8b2978080e304eeb63197d2cbf36b0a328aea69b8f57222c2ba5f738b38526`
- `data/interim/corpus/document_identity_corrections_v0_1/doi_corrections.json`: `481895c28a7d692e4461d6213312b55bb35d45022a1eaa2090564be8356dac39`
- `scripts/validate_scientific_extraction.py`: `cb13846677b33401ee5a0a13065bb32f8328b80ff044a3638801da1ebe8990cc`
- `tests/corpus/extraction/test_scientific_snapshot_validation.py`: `cff5c9fe7664eca38a1b630f94c3c722f27b728e4d969025f3d353a9ae4d7c9c`
- `data/interim/corpus/stage20h_v0_1/stage20h_pair_labels.json`: `9b7ee12528b84829efc61e96ef1602937b957e2cac958d187625d3c396d1d77f`
- `data/interim/corpus/stage20h_v0_1/stage20h_papers.json`: `86f6c0d5b447473733fd320602e4fe07c7432333661af03e8720a0b4366d5ac8`
- `data/interim/corpus/stage20h_v0_1/stage20h_provenance_index.json`: `a983e19730f67ddada60a76fecc2e23834767a5db2ddcaf1dd1a2504d56d005b`
- `data/interim/corpus/stage20h_v0_1/stage20h_samples.json`: `6b251a5900791b018b04e4c7da51ce79316862073232f9a4bc8c43bba20ae0ce`
- `data/interim/corpus/stage20h_v0_1/stage20h_summary.json`: `40fc118642c2f99d041cdebac28269f62843189d068066af8fa01fc6606e79a2`
- `data/raw/literature/21-Papers (Manual Downloads)/10.1016.j.jcis.2025.137919.pdf`: `de703fef02d22049302beb14a467f6ea81895c52df16ea7112654db4071be9eb`
- `data/raw/literature/21-Papers (Manual Downloads)/10.1016.j.jece.2025.120064.pdf`: `de68e975e4fb7d49d36d780501671d8c67cc85d259f5fcbdffc6d02f285d8cc5`
- `data/raw/literature/21-Papers (Manual Downloads)/10.1016.j.molstruc.2024.137530.pdf`: `a3a1b884fa704f636c9643bdc7153ee545f20662104b29d777e33a402d97a7fc`
- `data/interim/corpus/scientific_extraction_batch07_v0_1/extraction_snapshot.json`: `85b7049df07abc23beb6283509cc744468903cffb12c7c2bdc5059036407b4c4`
- `data/raw/literature/21-Papers (Manual Downloads)/10.1016.j.susmat.2024.e01225.pdf`: `654ae1efc888a7438b670a9e25468725acf37ef6162e03508e078329d124d64d`
- `data/raw/literature/21-Papers (Manual Downloads)/10.1016.j.colsurfa.2024.135993.pdf`: `ca48a83da7b13398aec159c8a096109e7634980085c67d82e2adfdab1753d919`
- `data/raw/literature/21-Papers (Manual Downloads)/10.1002.aoc.6911.pdf`: `bf6c1436e4071d670b112692b5aad9e2170b34ba74b1175dbec4934142580a53`

## Workbook integration and final counts
Authoritative workbook:`data/review/corpus/scientific_qc_review_v0_1/PSK_TMD_Scientific_QC_Review_Matrix_First34_Adjudicated.xlsx`;70,471bytes;SHA256`f8ac96e9d1ea1b397ead0a3c97474767219e9da768d910fd4f68e081b694edf1`. Successful ZIPread/CRC and worksheet cell extraction. REVIEW MATRIX is historical issue/status plus researcherP/Q; columnO unresolved-in-extraction wording does not override adjudication.

|Paper|Adjudicated case IDs|REVIEW MATRIX rows|
|---|---|---|
|PAP-NC01-0024|32,33,34|33,34,35|
|PAP-NC01-0016|21,22,23,24|22,23,24,25|
|PAP-NC01-0012|11,12|12,13|

Workbook calculations: 28 formula/cached-value checks passed using independent arithmetic (5cycle conversions,6COD conversions,4TOC reductions,12oxide-angle differences,1thresholdcount). No live recalculation or source-value substitution. Fifteen Table2 k and15R² workbook cells match JSON. Approved graph estimates are not exact author data; accepted nominal mass ratios are not measured compositions.

Updated matrix:142rows,28columns (original21 plus7QC provenance fields). Cases and exactP/Q decisions are preserved in confirmed_issues.md. Classification PRESENT_BUT_MISINTERPRETED_IN_QC is not forced: the latest workbook shows correct values/rejected alternatives, not a verified earlier erroneous calculation state.

Version1 reports remain unchanged. New reports are in task28a/v2. Initial resume Gitstatus included untracked data/review/, docs/codex/refactor_audit/ and docs/codex/scientific_table_audit/. New work is only v2 reports plus temporary read-only helpers.

Execution: ZIP/XML read and case/cell cross-reference commands exit0; temporary task28_resume.py validates arithmetic,caseIDs,CSVpointers and all hashes, then exclusively creates five reports. A prior first-pass helper encoding-name typo was a temporary pre-generation check failure; the original report generation and subsequent independent verification exited0. No scientific source was affected.

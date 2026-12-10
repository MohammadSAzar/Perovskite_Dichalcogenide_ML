# Phase1 Repository Baseline receipt — P1-K01

Recorded2026-12-10 from researcher-transferred receipts and accepted P1-T03 conversation report. No repository mapping, Git, hash, validator or test rerun. DR-024 / HIST-015.

PPKS technical/operational acceptance ACCEPTED. Phase0 CLOSED (8/8 gates); outstanding Phase0 tasks 0. Phase1 authorization GRANTED. Repository Baseline COMPLETED: P1-T01 ACCEPTED, P1-T02 ACCEPTED, P1-T03 ACCEPTED_WITH_FINDINGS. Phase1 progress 3/24 (12.5%) under the current execution decomposition; overall exit gate remains open.

Latest researcher-verified checkpoint: main, b440f29089a1beb5d481fe037d8da2d466248470; commit message `Record PPKS v1.0 operational acceptance and Phase 0 closure authorization`; push `2d6f241..b440f29 main -> main`; post-P1-T03 status `## main...origin/main`. These are transferred receipts, not live Codex checks.

Phase0 mirror/storage: PPKS_PROJECT_MIRROR_b440f29_r3.zip reviewer14/14 byte-identical, CRC passed. Task90:52/52 files,9/9 directories,6 root directories,zero loose root/missing/unexpected/hash/size anomalies. Task91 synchronization COMPLETED9/9,100%. Dedicated storage D:\PhD\Implement\Docs&Data\PPKS\. No new storage or mirror operation.

T01 verified path/main/HEAD/clean relative to local remote-tracking reference. T02 five checks passed, no conflict or further commands. T03 independent PASSED_WITH_FINDINGS, eight criteria and eleven categories addressed; eight mapping findings plus three reviewer qualifications, zero blockers.

## Accepted mapping path references (not reinspected)

- Registry: `data/interim/corpus/paper_document_registry_v0_1/registry_snapshot.json`.
- Bibliography: `data/interim/corpus/bibliographic_enrichment_v0_1/bibliographic_enrichment.json`.
- DOI corrections: `data/interim/corpus/document_identity_corrections_v0_1/doi_corrections.json`.
- Screening: `data/interim/corpus/scientific_screening_v0_1/screening_snapshot.json`.
- Access: `data/interim/corpus/access/pilot_v0_1/`.
- Identity checkpoint: `data/interim/corpus/checkpoints/corpus_identity_checkpoint_v0_1.zip`.
- `data/interim/corpus/document_identity_pilot_v0_1/document_identities.json`.
- `data/interim/corpus/document_identity_batch02_v0_1/document_identities.json`.
- `data/interim/corpus/document_identity_batch03_v0_1/document_identities.json`.
- `data/interim/corpus/document_identity_batch04_v0_1/document_identities.json`.
- `data/interim/corpus/scientific_extraction_pilot_v0_1/extraction_snapshot.json`.
- `data/interim/corpus/scientific_extraction_batch01_v0_1/extraction_snapshot.json`.
- `data/interim/corpus/scientific_extraction_batch02_v0_1/extraction_snapshot.json`.
- `data/interim/corpus/scientific_extraction_batch03_v0_1/extraction_snapshot.json`.
- `data/interim/corpus/scientific_extraction_batch04_v0_1/extraction_snapshot.json`.
- `data/interim/corpus/scientific_extraction_batch05_v0_1/extraction_snapshot.json`.
- `data/interim/corpus/scientific_extraction_batch06_v0_1/extraction_snapshot.json`.
- `data/interim/corpus/scientific_extraction_batch07_v0_1/extraction_snapshot.json`.
- `data/interim/corpus/scientific_extraction_validation_v0_1/validation_snapshot.json`.
- `data/raw/literature/22-Papers (Stage20H)/`, `21-Papers (Manual Downloads)/`, `8-Papers (Absents)/` (latter two under the same literature root):22+21+8 PDF files; NOT verified unique paper identities. Root legacy PDFs: `2019.Mao.pdf`, `2020.Jiang.pdf`, `2022.Rashki.pdf`, `2023.Qin.pdf`.
- `data/interim/corpus/stage20h_v0_1/`: stage20h_papers.json, stage20h_samples.json, stage20h_pair_labels.json, stage20h_provenance_index.json, stage20h_summary.json; frozen.
- `data/review/corpus/scientific_qc_review_v0_1/PSK_TMD_Scientific_QC_Review_Matrix_Final.xlsx` observed; same directory First34 filename `PSK_TMD_Scientific_QC_Review_Matrix_First34_Adjudicated.xlsx` not found in scoped listing and historically unavailable. No substitution.
- `data/processed/corpus/pilot/`: papers.json, samples.json, sample_series.json, synthesis_records.json, photocatalytic_tests.json, extraction_records.json, mechanism_assessments.json, mechanism_evidence.json, disagreement_records.json.
- `src/psk_tmd/common/models.py`, `identifiers.py`; `docs/label_dataset_schema_v0.1.md`, `docs/label_dataset_schema_v0.2.md`, `docs/identifier_philosophy.md`, `docs/data_layout.md`.
- `src/psk_tmd/corpus/extraction/evidence.py`; `docs/codex/scientific_extraction_reliability/v0_1/evidence.schema.json` and `source_manifest.json` (historical protected_sha256); benchmark_cases.json and tests/corpus/extraction/fixtures/ are separate reference expectations.
- External DOCUMENTED_ONLY backup: `D:\PhD\Backups\psk-tmd-ml_task27_24paper_checkpoint.zip`; not inspected.
- Root `.gitignore`: data/raw/, data/interim/, *.log, tmp/, temp/; no data/review/ rule observed. Rule expectations are not tracking verification.

## Findings preserved with qualifications

MAP-01 dated PPKS status lag, now reconciled in active state via transferred receipts; history preserved.
MAP-02 PDF file counts versus identities/aliases unresolved.
MAP-03 SI not separately identified in scoped listings, not globally absent.
MAP-04 Final present; First34 unavailable, no replacement.
MAP-05 src/psk_tmd/schemas absent; models observed under common/models.py.
MAP-06 ignore rules do not prove Git tracking/privacy status.
MAP-07 external backups/storage and mirror r3 not directly inspected by mapping task; later reviewer receipts remain separately attributed.
MAP-08 short/truncated displayed documentation cannot establish incomplete source documents; original observation is qualified, no defect conclusion retained.

P1-T03-RB-001: guidance read, full semantic review not independently demonstrated.
P1-T03-RB-002: short/truncated display does not establish source incompleteness.
P1-T03-RB-003: final researcher Git status passed; ignored-file integrity not independently established.

Two resolved probes: nonexistent src/psk_tmd/schemas listing; Windows rg wildcard path syntax error123. Corrected explicit-file search located models. Execution history only, not scientific/software failures.

All mapping entries are reused observations from P1-T03 except explicitly documentary external references. PDFs/workbooks/snapshots were not revalidated; no checksum or scientific content claims. Scientific counts,129 decisions,18 Batch07 issues,44 restrictions,First34 warning,DR-P01–P05 and publication/ML gates remain unchanged. No P1-T04 or Phase2 commencement. This knowledge delta awaits external structural validation and review.

# Milestone2 handoff

Milestone2 complete within its bounded, review-assisted scope. Stop here. Milestone3 validator work and Milestone4 integrated evaluation were not started. No corpus publication, new Label Dataset, MP/CMR mapping, scientific adjudication, commit or push.

## Actual commands and results

From repository root:

```powershell
.\venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/corpus/extraction/test_evidence.py tests/corpus/extraction/test_scientific_snapshot_validation.py tests/corpus/documents/test_pdf_text.py
```
Baseline exit0:128passed in1.86s; verifies the31protected inputs and existing benchmark.

```powershell
.\venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/corpus/extraction/test_pdf_evidence.py tests/corpus/extraction/test_evidence.py
```
First run exit1:1failed,58passed(test-harness key `correct_source_units` versus actual singular key). Corrected without changing oracle or extraction behavior. Rerun exit0:59passed in7.59s.

```powershell
.\venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/corpus/documents tests/corpus/extraction
```
Broader offline suite exit0:309passed in8.47s. No unrelated full-repository/network suite run.

A subsequent targeted COD narrative check exposed a sentence-final decimal boundary issue:0.26 followed by a period was withheld. The matcher was corrected to distinguish punctuation from a longer numeric token; an independent positive/negative regression was added. Final focused command:

```powershell
.\venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/corpus/extraction/test_pdf_evidence.py tests/corpus/extraction/test_evidence.py tests/corpus/extraction/test_scientific_snapshot_validation.py
```
Exit0:166passed in10.24s. This includes unchanged validator regressions. The broader run precedes that final punctuation fix; the final focused run covers all changed functionality. No tests skipped.

```powershell
.\venv\Scripts\python.exe -B tests/corpus/extraction/milestone2_reference.py --output docs/codex/scientific_extraction_reliability/milestone2_v0_1/benchmark_milestone2_results.json
```
Exit0. Output created exclusively, then independently reloaded.109unique v0.1 evidence observations validate;45protected hashes match. The evaluation metadata contains81table comparisons,3annotation attempts with assisted alternatives,5calibrated points,5COD narrative assertions and2conflicting narrative assertions. Sixteen cited-study table candidates are explicitly excluded from current-study benchmark coverage. No candidate Sample/Test IDs assigned.

Result SHA256:`d2413fd8f613e5ca8d3a92b4d8aca36168348c48077e55d9ed0c38a2e0047cef`;649340bytes. Do not overwrite this report. To reproduce without creating a file, omit `--output`; for a new report choose a new versioned path.

## Source integrity

- Paper0024 PDF:`654ae1efc888a7438b670a9e25468725acf37ef6162e03508e078329d124d64d`
- Paper0016 PDF:`ca48a83da7b13398aec159c8a096109e7634980085c67d82e2adfdab1753d919`
- Paper0012 PDF:`bf6c1436e4071d670b112692b5aad9e2170b34ba74b1175dbec4934142580a53`
- QC workbook:`f8ac96e9d1ea1b397ead0a3c97474767219e9da768d910fd4f68e081b694edf1`

All nine accepted extraction snapshots, original PDFs, registry/screening and recorded source files retain Milestone1 manifest hashes. The45checks also protect the Milestone1 contract, test and reference files. Existing mechanism/ML labels and researcher decisions remain unchanged; validator implementation/tests are byte-identical. No inference of scientific approval from passing tests.

## Boundaries for later use

Use the production entrypoints documented in milestone2_implementation.md. Supply independently confirmed regions/calibration for each new source/version; do not reuse these paper-specific coordinates indiscriminately. Auto-detection, raster recognition, arbitrary merged tables and logarithmic digitization remain unsupported or review-required. The old snapshot remains authoritative as a historical input; these benchmark candidates are not corrections or another master.

Before any later corpus supplementation, obtain scientific review for the scoped conflicts and explicit authorization for data publication. No infrastructure result here resolves case23 or approves training labels. Future validator semantics/derived calculations remain a separate milestone.

Git branch `main`, HEAD `225ea2a4f28b696af8c81f2847bd6d5e8419d01d`; no tracked files changed. New untracked files are the implementation, tests/evaluation helper, two fixture JSONs and this report directory. Prior untracked work remains unchanged. `git diff --check` exited0.

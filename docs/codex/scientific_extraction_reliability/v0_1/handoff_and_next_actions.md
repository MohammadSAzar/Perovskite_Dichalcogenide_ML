# Continuation handoff — end of Milestone1

Completed: architecture inspection, protected-source manifest, workbook verification, additive Pydantic evidence contract/JSON Schema,91-item source benchmark plus5review cases, focused tests. No accepted snapshot, PDF, QC decision, screening, registry, validator or existing test was changed.

Next bounded unit (Milestone2): preserve PDF cell geometry and explicit header bands in an opt-in parser using existing PyMuPDF; first evaluate Table2's grouped/stacked cells and Table4's ruled columns. Return review-required on uncertain structure rather than shift values. Add figure-label evidence and manual calibrated linear-axis reading, preserving scale/units/panel/series/uncertainty. Do not use exact numeric oracles for Figure11 graph estimates. Use the immutable fixture as an oracle, not a runtime lookup keyed by DOI.

Then Milestone3: bounded metric/unit compatibility and structured derivation validator. Then Milestone4: measured before/after results and broader offline regression once. Existing tests should remain green, and current source/QC hashes must be checked after each unit. New unit recognition alone must not erase review restrictions.

Commands to resume from repository root:

```powershell
.\venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider tests/corpus/extraction/test_evidence.py tests/corpus/extraction/test_scientific_snapshot_validation.py tests/corpus/documents/test_pdf_text.py
git status --short
```

Do not rerun the temporary preparation helper: it deliberately uses exclusive directory/file creation. The committed-source candidate benchmark and manifest in this directory are the continuation inputs. The helper is not a production dependency.

No schema-policy approval gate was found for the additive contract. The pH association requires scientific review before treating it as resolved; independent parser/validator engineering may proceed while it stays quarantined. Historical omissions should be integrated only through a separately authorized controlled supplemental/consolidation operation. Do not publish per-cell correction overlays.

Readiness: not yet demonstrated for subsequent automated extraction. Schema Harmonization and QCcase35 have not been certified by this partial program. Existing researcher decisions remain authoritative. Targeted metric-family audit remains preferable to a blanket re-extraction; no PhaseB audit executed here.

Git branchmain/HEAD225ea2a4f28b696af8c81f2847bd6d5e8419d01d unchanged. No commit or push.

## Actual verification at handoff

- Baseline focused command in baseline_and_architecture.md: exit0,112passed.
- Initial contract plus baseline tests: exit0,125passed.
- Final resume command above: exit0, `128 passed in 1.75s` (16new contract/benchmark tests plus112existing tests; no skips). The local-source test checked31hashes and81JSON pointers.
- `git diff --check`: exit0. No tracked modifications. New untracked paths are this documentation directory, evidence.py and test_evidence.py; the three initial untracked directories remain.
- Workbook direct ZIP/XML read and targeted original-PDF text checks: exit0. COD ratios were rechecked on Paper0016p9; phase narrative on Paper0012p3. Original page renders were inspected for the tables/figures listed in the baseline report.
- One console-only inventory command exited1 on Windows cp1256 encoding of a Unicode minus. It did not write any file. Subsequent bounded diagnostics used escaped Unicode and exited0.
- Broader suite not run: Milestone4 is pending, and this isolated additive contract does not modify existing behavior. No extractor/validator improvement score is claimed.

Protected workbook SHA256:`f8ac96e9d1ea1b397ead0a3c97474767219e9da768d910fd4f68e081b694edf1`. All nine accepted scientific snapshots, three inspected PDFs, registry/screening and other recorded inputs retain the source_manifest.json hashes. Existing validator/test hashes also match. No researcher approval or ChargeTransferClass changed.

# Phase 1 reconciliation acceptance and local PPKS maintenance

Recorded 2026-12-18 for DR-025, DR-026, HIST-016 and HIST-017. This date records documentation only. Evidence comes from researcher-transferred accepted receipts in the P1-T23 authorization. No fresh Git, file integrity, validation or external synchronization checks are claimed.

## Acceptance boundary

Phase 0 CLOSED. Phase 1 remains OPEN with P1-T01–T22 accepted, 22/24 (91.7%). Stages 1–7 closed. Researcher correction places Stage 7 at CLOSED_WITH_LIMITATIONS, superseding the earlier T22 IN_PROGRESS wording. T21 and T22 ACCEPTED_WITH_LIMITATIONS. Stage 8 IN_PROGRESS. T23 documentation authorized, acceptance pending. T24 NOT_STARTED. Phase 2 NOT_STARTED and requires explicit authorization after formal Phase 1 closure.

| T22 scope | Researcher disposition |
|---|---|
| D01 | ACCEPTED |
| D02–D07 | ACCEPTED_WITH_LIMITATIONS |
| D08 | PENDING_CLOSURE |
| G01–G02 | PASSED |
| G03–G11 | PASSED_WITH_LIMITATIONS |
| G12 | PENDING_CLOSURE |

No failed gates. DR-P01 substantive reconciliation accepted within this scope. DR-P02 through DR-P05 retain their original pending scopes.

## Corpus, sources and recovery

- 51 canonical works comprise 22 frozen Stage20H and 29 new works (21 manual downloads and eight researcher additions). Preserve bibliographic discrepancies. Same-work aliases add no works.
- PPR-0001 → PAP-NC01-0005, PPR-0002 → PAP-NC01-0004, PPR-0003 → PAP-NC01-0006, PPR-0004 → PAP-NC01-0009.
- Corrected DOI for PAP-NC01-0018 is `10.1016/j.jallcom.2026.189635`. For PAP-NC01-0003 it is `10.1016/j.jcis.2025.137919`, researcher-corroborated without direct document verification. Preserve prior assertions.
- New corpus has 29 registered documents, 24 INCLUDE and five EXCLUDE (PAP-NC01 suffixes 0001, 0007, 0010, 0022, 0023). Frozen classifications remain separate. Version equivalence NOT_VERIFIED and current access clearance NOT_ASSESSED for all 51. Historical access links cover 17 papers.
- SI existence explicitly recorded for 21 works, dependencies for 22, local filename associations for seven. Paper-level projections recover 13 existence and 19 dependency assignments, leaving eight and three respectively unrecovered. Missing links do not establish absence. Content verification NOT_PERFORMED, version compatibility NOT_VERIFIED.
- T10–T13 historical evidence covers 78 instances (51 principal PDFs, 16 historical, seven SI, four legacy), 474943704 bytes. Historical hash matches 38, current baselines only 40, historical mismatches zero. Separately, 29 immutable protected manifest entries matched. The evolving validator is dynamic software.
- Final QC authority is `data/review/corpus/scientific_qc_review_v0_1/PSK_TMD_Scientific_QC_Review_Matrix_Final.xlsx`, 390879 bytes, SHA-256 `187141de937b07254bff0c7cee8609b00604fd4b6f23ca959434355aae5448e1`. First34 unavailable, monitoring only, expected warning, no substitution. Scoped backup recovery covered 22/23 requested distinct assets, excluding First34. Final QC workbook recovery coverage remains incomplete.

## Scientific boundaries

Stage20H preserves 22 papers (21 historical full-text, one metadata-only), 36 samples or explicitly reviewed families and 28 pairs. Preserve controls, unpaired records, author claims, disagreement, confidence, uncertainty and provenance at their recorded scope. Five mapping blockers resolved and 12 nonblocking caveats retained within original scope.

Non-unknown reviewed detailed mechanism labels total eight. Four sample-level ML labels are non-null (two `type_i`, one `type_ii`, one `schottky`), 32 are null. No automatic conversion, new ML eligibility or universal pair inference.

Nine historical snapshots cover all 24 included new works with 201 sample records, 748 test records, 477 measurements, 148 historical review issues and 167 provenance records. These counts establish neither statistical independence nor comprehensive extraction or ML-ready rows.

Final QC P/Q govern researcher decisions and rationales within reviewed scope. Column O remains historical. Of 129 active decisions across 21 papers, 106 are EXACT_LINK, four AMBIGUOUS_LINK (45, 46, 48, 62) and 19 UNRESOLVED_LINK (93–98 and 105–117). Exact linkage grants no automatic release. Keep Case47 removed. Preserve Case78 dependency on 46, Case63 dependency on 62, Case88 and the later Case130 disposition, and Case111 finalization qualification. Keep 18 Batch07 issues outside Final QC authority. Production QC integration NOT_DEMONSTRATED.

Maintain 44 additional restrictions (38 author-reported kinetic fits and six author-reported AQE calculations). Distinguish machine derivations. Separately withhold XP16-MEASUREMENTS-0018, XP17-MEASUREMENTS-0033 and XP17-MEASUREMENTS-0035. Do not sum potentially overlapping populations or automatically release values. Automatic dataset publication NOT_READY.

## Reporting artifacts and independent assurance

- `data/interim/corpus/consolidated_inventory_v0_1/corpus_inventory.json`
- `data/interim/corpus/consolidated_inventory_v0_1/findings_register.json`
- `scripts/build_consolidated_inventory.py`
- `tests/test_consolidated_inventory.py`

Both JSONs fall under the existing data/interim Git-ignore policy. T24 requires researcher approval of selective inclusion. T23 changes no tracking policy.

| Proposed priority | Accepted reporting assignments |
|---|---|
| P0 | FND-011, FND-012, FND-013, FND-014 |
| P1 | FND-002, FND-004, FND-005, FND-006, FND-015, FND-016, FND-017, FND-018 |
| P2 | FND-001, FND-003, FND-007, FND-008, FND-010, FND-019 |
| P3 | FND-009 |

19 findings (4/8/6/1), 12 GAP, 20 SCH, 17 CI and 11 representability assessments (2 SUPPORTED_WITH_CONDITIONS, 8 PARTIALLY_SUPPORTED, 1 NOT_REPRESENTABLE). Scoped P0 restrictions cover scientific identity and attribution (FND-011/GAP-01), authoritative QC lifecycle (FND-012/GAP-02), derivations and quantitative reuse (FND-013/GAP-09), and mechanism-to-ML conversion (FND-014/GAP-10). No project-wide blocker established.

- T20 researcher execution recorded 18 focused passes in 2.20s, generation and validation zero issues, full regression 1316 passed, one skipped, one expected First34 warning, zero failed in 24.56s.
- T21 researcher independent validation RESULT PASS, 125 executed, 125 passed, zero failed. Builder imported NO, artifacts regenerated NO, historical receipts freshly reverified NO, scientific release authorized NO.
- T21-01 withdrawn as FALSE_POSITIVE caused by ChatGPT's incorrect 4/7/7/1 expectation. T21-02, T21-03 and T21-04 ACCEPTABLE_LIMITATION. Same-builder checks have limits, broad paper references indicate applicability without proving individual defects, and transferred history remains qualified. T21-05 DEFERRED_REQUIREMENT for broader independent regression assurance. Current independent acceptance validation completed.

## Accepted local maintenance outside the roadmap count

Researcher approved and accepted LATEST_ONLY at `D:\PhD\Implement\Docs&Data\PPKS\`. Normal approval process authorized execution, exit code 0. Files 69 → 22, ZIPs eight → three, nested directories four → zero. All six top-level directories preserved. Retained CRC 3/3 PASS, mirror 15/15 identical, canonical correspondence 14/14 identical, manifest coverage 21/21 PASS and recovery exceptions 6/6 PASS. Bootstrap and handoff identities MATCH. Zero unexpected or missing files, staging remnants or obsolete permanent versions. Maintenance changed no repository, Git, scientific data or Project Files. Counts describe this installation only.

| Directory | Approved contents |
|---|---|
| 00_INDEX | instruction.md, PPKS_STORAGE_GUIDE.md, PPKS_STORAGE_MANIFEST.json |
| 01_BOOTSTRAP | PPKS_bootstrap_v1_0.zip |
| 02_GIT_CHECKPOINTS | PPKS_GIT_CHECKPOINT_CURRENT.zip |
| 03_MIRROR_PACKAGES | PPKS_PROJECT_MIRROR_CURRENT.zip |
| 04_CURRENT_MIRROR | One flat set determined by approved package membership |
| 05_HISTORY | LEGACY_HANDOFF.docx |

| Accepted installed identity | Bytes where supplied | SHA-256 |
|---|---:|---|
| Checkpoint `6f631ba217e73ca0691642327a98f8c721e439e6` | 7953778 | `fec57155199d5d9710d554f9b71db3b3e3ac98e740242b4e7b3ed34a79e256bb` |
| Mirror `6f631ba_r1` | 54677 | `e5770fb6739283b8f2d0ebfd5c05c835e90c8e89180c17221f878851edd7a5cf` |
| Storage manifest schema 2 | Unreported | `4fd8a4757cd4074760d7456d75ef7c15d2e55ecd4b57ee965890bcf3e81cd6b2` |

The persisted manifest preserved shared AGENTS.md once (2764 bytes), README.md from 2d6f241 (1156) and b440f29 (1408), and mirror receipts from 2d6f241 (5692), b440f29_r2 (6947) and b440f29_r3 (10133). Correct total **28100 bytes**. The earlier 18278 was a reporting arithmetic error. All six decoded contents matched original bytes and SHA-256. No integrity failure or complete obsolete archive or mirror embedding. Git-history recoverability was not independently verified. Project synchronization remains researcher-reported without fresh external verification.

DR-026 supersedes previous complete local archive retention including b440f29_r3. Preserve dated receipt wording. Git remains canonical. Keep only the latest verified stable CURRENT checkpoint, transfer archive and flat mirror, with original bootstrap, legacy document and six existing manifest exceptions protected across updates. Record commits, revisions, sizes and digests in metadata. Verify replacements before retiring old local versions. Temporary rollback material may exist during authorized replacement only. Do not accumulate old manifests, mirror directories or complete archives. Destructive operations require explicit authorization and normal approval. This policy excludes raw scientific data, QC workbooks, scientific backups and Git history. Preserve historical decisions and acceptance evidence.

## Remaining authorization

After T23 validation, review and acceptance, separately authorized T24 must address JSON inclusion, researcher-controlled checkpoint creation and publication, final evidence, verified replacement packages, stable archive and flat mirror replacement, manifest update preserving the six exceptions, separate researcher synchronization of individual Project Files, D08/G12 assessment and formal closure acceptance. No such refresh occurred here.

After formal closure and explicit Phase 2 authorization, prioritize traceable QC integration, identity, attribution and lifecycle safeguards, separate Batch07 handling and all quantitative restrictions. Follow the approved roadmap toward generalizable extraction improvements, independent benchmarking and eligibility-governed corpus extraction. First34 recovery, all SI acquisition, universal version verification and complete historical backup remediation are not general entry prerequisites. Scoped restrictions remain binding.

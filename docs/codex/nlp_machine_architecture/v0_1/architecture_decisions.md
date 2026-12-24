# Architecture decisions · v0.1

P3-T01 proposals for researcher review. These local design references do not allocate canonical decision IDs or change the [roadmap](../../APPROVED_ROADMAP.md). The researcher’s explicit Phase 3 authorization supersedes dated NOT_STARTED wording for this design task only.

## 1. Decisions proposed together

| Ref | Proposal | Alternative considered and tradeoff | Review condition |
|---|---|---|---|
| A01 | Keep pure Python 3.10 modules behind the ports in [architecture §2](unified_architecture.md). Use existing native models first. | A service graph or new database adds deployment cost and failure modes. Local partitions need explicit reference and restart checks. | Demonstrate a bounded paper partition with no online dependency. |
| A02 | Preserve identities and reversible assertions alongside typed views. Use native PDF evidence where valid and native non-PDF locators elsewhere. | A universal PDF-shaped record would invent pages. Flattening into the historical label schema loses repeated conditions and controls. Side records require joins. | Reject loss of qualifiers in a round trip. Keep original IDs and source revisions. |
| A03 | Record attempts and coverage separately from observations. Use replaceable readers with common output and diagnostics. | A single extractor simplifies invocation but ties all modalities to one failure policy. Resource accounting costs a small per-region record. | Distinguish zero evidence, inaccessible evidence and failed processing. |
| A04 | Keep candidate identity edges until unique supported scope is available. Represent multi-component membership and family evidence explicitly. | Nearest-name, pair-only or representative-sample joins increase apparent coverage and contaminate labels. Abstention reduces automatic coverage. | Exercise unpaired controls, duplicate labels, unresolved tests and contradictory evidence. |
| A05 | Use Phase 2 as the single operational validation path. Bind the full dependency set and invalidate stale guards. | Calling formula, unit or source validators independently can bypass holds. Rechecking dependency closure costs time. Cache only exact input and policy matches. | A veto on a consumed condition must survive alternate IDs and derived projections without blocking unrelated work. |
| A06 | Apply scoped overlay decisions as detached views over immutable records. Keep corrections, restrictions and release permissions separate. | Rewriting snapshots loses original assertions and reviewer chronology. Multiple view revisions require explicit identifiers. | Repeated materialization is idempotent and preserves the prior decision and source. |
| A07 | Run blind prediction and review-assisted integration separately. Freeze predictions before reference access. | Measuring an effective corrected view as raw prediction leaks adjudications. Independent groups may be fewer after exposure screening. | Reject contaminated splits. Report assisted and unassisted metrics separately. |
| A08 | Use bounded, resumable local reads with explicit evidence and failure records. | Reprocessing the entire corpus is simpler but expensive on a laptop. Caches risk staleness and leakage. | Invalidate downstream partitions on dependency change and isolate evaluation caches. |

## 2. Binding inherited decisions

The [Phase 2 receipt](../../history/PHASE2_ACCEPTANCE_RECEIPT.md) and DR-028/029 govern historical scope. The overlay's normal build verifies P2-T02-F-v1 with SHA-256 `75ebf5d5072efd3954fe8d4e8ccb2ecc38bc5f1cbc982f6414f2dd93ef39ea57`. No adapter may manufacture an approval or substitute an unverified proposal.

- Preserve 129 active decisions across 21 papers. Case47 stays removed. Keep 106 exact, four ambiguous and 19 unresolved links, seven partial and 25 isolated outcomes. Linkage and outcome measure different things. P/Q authority remains scoped. Preserve dependencies, later dispositions, conflicts and rationale.
- Preserve all 18 FINAL Batch07 dispositions outside Final matrix authority, including 11 P1 quantitative blockers. All 44 Task30 restrictions (38 author fits and six author AQE calculations) and the three earlier holds remain withheld. No pending adjudication within those three populations. Never combine overlapping restrictions into a new unresolved population.
- Keep historical controls, reporting uncertainty, source access, version and SI limitations. First34 remains unavailable and monitoring-only. No substitution. Historical recovery and independent evaluation remain limited.
- The general reader and resolver must never import historical case mappings as prediction rules. Historical QC identity and veto checks belong at operational consumption. If an input projects a known dependency under another ID, restore the original reference or deny consumption.
- No new eligibility, release, publication, training or forced MP/CMR mapping. Preserve DR-P04 and DR-P05. Retaining loading data does not approve loading features. The calibration and disagreement rules in [scientific guidance](../../SCIENTIFIC_RULES.md) govern.

## 3. Questions reserved for researcher approval

1. **Before implementing persistent contracts**, approve native locator extensions, partition format, lifecycle/version policy and allocation authority for new IDs. Default during design is local references only and no migration.
2. **Before adopting optional readers**, evaluate local capability first. OCR, NLP and LLM backends require explicit resource, privacy, licensing, dependency and reproducibility decisions. No vendor, download, external transfer or cost commitment is assumed.
3. **Before benchmark execution**, approve independent reference creation, exposure exclusions, split rules, metrics and acceptance thresholds. If uncontaminated data are insufficient, report the limitation and obtain direction. Do not silently relax independence.
4. **Before any research release**, obtain the distinct applicable decisions on source permission, quantitative reuse, scientific selection, feature eligibility, mapping and publication. A successful operation supplies no authority.

No essential conflict requires reopening the accepted corpus decisions. The narrower label-dataset purpose in the legacy documentation is retained for that projection. The governing roadmap requires broader evidence capture upstream. The proposal keeps both scopes without amending either contract.

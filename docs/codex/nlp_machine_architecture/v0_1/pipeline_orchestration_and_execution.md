# Execution design v0.1 | P3-T04

## 1. Stage graph and contracts

NEW local Python 3.10.11 coordinator per profile. No shared live controller between security domains. See [authority matrix](pipeline_validation_and_isolation.md) for D development, B blind, H historical, R review, E evaluation and P projection. X below means D/B/H. D may simulate other paths using synthetic capabilities only. Each arrow crosses a committed artifact boundary. Inter-profile transfers require a separately admitted immutable input.

~~~text
00 → 01 → 02 → 03 → 04 → 05 → 06 → 07 → 08 → 09 → 10 → 11 → 12
12 → 13 mechanism
12 + 13 → 14 review queue → R15 decision → H16 effective
12 + 13 + [16 for H] → 17 request → 18 guard → P19 projection
B12 + B13 → 20 reconciliation → B21 seal → E22 scoring
all admitted tasks → 20 in their own profile
~~~

00 gates every process including readers of prior outputs. Terminal reconciliation for B covers prediction work through 13. Seal and score have separate publication receipts. H may enter at 16 with a registered historical bundle and existing decisions, or with an explicitly empty applicable decision set for new evidence. R15 accepts a closed queue snapshot. It never waits inside H. New decisions start a new H revision. D can exercise 17–18 without historical input on declared synthetic fixtures. B never dispatches 14–19.

Each row specifies input predecessors, output, minimum check and local failure. The last column names the configuration slice and smallest safe restart partition. Every row inherits the exact implementation, contract and config digest rule in §2. A change to that slice, implementation, required check, authority or consumed upstream partition invalidates the corresponding task under §3. Only 15 records adjudication. No stage grants release.

|ID / profile|Inputs → outputs|Check and failure|Config / partition|
|---|---|---|---|
|00 all|signed-off purpose, mode, permitted inputs → run header|verify permissions and budget before access or reject launch|profile / run|
|01 X|00 registry → work, version, SI slots|check identity assertions or mark unbound|registry / slot|
|02 X|01 rights and local reference → verified revision|permission before read, match bytes or inaccessible/quarantine|access / copy|
|03 X|02 readable revision → unit ledger then regions|reconcile page or native units, preserve failed discovery|layout / document then unit|
|04 X|03 requests → reader fragments|supported modality and bounded layout or unsupported|reader / region-task|
|05 X|04 fragments → anchored records|replay offsets and units, retain native companion or quarantine|adapter / fragment|
|06 X|05 anchors → mentions, quantities, candidate edges|require source support or reject candidate|grammar / passage or cell|
|07 X|06 work index → materials, controls, aliases|unique scoped support or alternatives|matcher / alias neighborhood|
|08 X|07 + 06 procedures → step lineage|check order and exceptions or isolate cyclic steps|preparation / procedure|
|09 X|07–08 + 06 → tests, runs, conditions|check explicit applicability or keep missing fields|context / series|
|10 X|06–09 → measurement slots|verify owner and basis or abstain on attribution|metric / assay|
|11 X|10 + 05 anchors → event groups|check revision and event identity or keep separate|equivalence / event neighborhood|
|12 X|11 + prior alternatives → conflicts and uncertainty|retain all competing assertions or reject incomplete group|conflict / group|
|13 X|06–12 evidence → mechanism bundles|check subject and contrary evidence or unresolved, ML null|interpretation / subject|
|14 H,D|12–13 + failures → scoped queue|require affected keys and alternative anchors or quarantine|routing / issue|
|15 R|14 + scoped receipt → decision revision|check reviewer, scope and predecessor or deny|authority / field set|
|16 H|12–13 or historical import + approved decisions → effective evidence|verified overlay, scope and view checks or original evidence only|review / record-field|
|17 H,D|16 or D fixture + purpose → operation request|bind ordered parents and units or restricted request|operation / request|
|18 H,D|17 + dependency index → guarded result or veto|require closure and applicable guards or withhold|rules / request|
|19 P|18 + explicit authorization → bounded view|recheck current dependencies and purpose or deny export|projection / selection|
|20 all|own task ledger → run report|reconcile expected keys or mark incomplete|metrics / run|
|21 B|12–13 + 20 → sealed predictions|require full ledger including failures or refuse seal|seal / prediction set|
|22 E|21 + independent reference → score report|verify seal and preregistration or reject|matching / split|

Never prune failed units before 20. Propagate blocked inputs as explicit outcomes to requested descendants. An unavailable source creates a slot outcome without fictitious regions. Cross-document stages require all declared input slots accounted for, including missing ones.

## 2. State, identity and publication

EXTEND [common envelope](scientific_data_contracts.md#1-common-envelope-and-identity). Preserve historical IDs. Allocate run_ref once per launch lineage, reuse on resume of unchanged plan. Use separate execution attempt IDs. Hash canonical UTF-8 sorted-key JSON with finite values, schema-defined list ordering and preserved original display strings. Store byte digests separately from semantic keys. Use SHA-256. Keep timestamps, machine paths and elapsed time outside semantic payloads.

- Source key = registry document ref + declared version + exact bytes digest. Region key = source key + inventory revision + native locator + kind + local disambiguator. Record keys use persistent namespace/kind/ID/revision. Map candidate occurrence to anchor, reader and local occurrence. Allocate resolved IDs through durable crosswalks, never formula or row position alone.
- Task instance = run + stage + partition + plan revision. Reuse key = domain + permitted scope + stage + partition content + ordered parent field/revision digests + relevant resolved config + implementation/backend/model hashes + contract + applicable rules, review, policy and permission revisions. Record explicit absent inputs and search-set digests. A new alternative can change a formerly unique match.
- NEW mode-private conceptual root /runs/{run_ref}/ contains header.json, plan.json, attempts/, commits/, diagnostics/ and report.json. Under objects/{digest}/ use JSON headers and partitioned JSONL for source references, inventories, fragments, candidates, candidate links, resolved links, conflicts, dependencies, reviews, requests, results, effective views and coverage. Keep exact binary fragments separately by digest where permitted. Never copy full sources by default. Per-domain cache indexes point only to committed objects. B seals and E references reside in separately controlled roots.
- Each commit lists task and reuse keys, producer versions, upstream commits and field masks, input and output digests, schemas, record counts, status, coverage and reasons. Rebuild local reverse indexes from commits. JSON fits current conventions and permits inspection. Stream large ledgers. Consider a rebuildable SQLite index only if measured lookup costs justify it. No graph service or mutable database authority.

Single local writer with exclusive run lock. Write unique temporary files on the destination volume, flush, fsync, close, reopen and check digests, schema, references and coverage. Publish immutable objects first and the unique commit manifest last by atomic rename on a supported local filesystem. Never replace a prior commit. On collision verify identical content or stop. Readers require a complete validated commit chain. Ignore orphan objects and partial writes. On Windows sharing violations bound retry, leave incomplete work identifiable. Recheck after power loss rather than assuming rename guarantees durability.

## 3. Execution, restart and invalidation

~~~text
admit profile before loading reader or historical plugins
freeze source requests, options and permitted capabilities
for partition in stable topological order, streaming discovery:
    persist unit plan before scanning and region requests before dispatch
    reconcile parent statuses and verify current authorities
    if unchanged valid commit in this domain: reference it with current coverage key
    else if blocked: commit scoped reason and preserved evidence references
    else:
        journal attempt start, reserve resources and invoke bounded worker
        verify result, record attempt and retry only eligible transient failures
        publish selected outcome and dependency manifest
    on interruption stop scheduling, flush journal and leave outstanding keys
reconcile expected keys, reconcile report, then seal only if eligible
~~~

NEW task lifecycle NOT_STARTED → RUNNING → COMPLETED, PARTIAL, FAILED, ABSTAINED, UNSUPPORTED or INACCESSIBLE. RUNNING → INTERRUPTED on lost worker or cancellation. Resume interrupted work from last valid partition after confirming no live owner. INVALIDATED retires cache eligibility and SUPERSEDED links to a successor without editing history. Use append-only events. A completed reader with no detections retains none_detected. Unknown detection stays unknown.

Apply [M05](modality_reader_contracts.md#5-coverage-and-denominators) per run, inventory revision, region and requested reader task. Map COMPLETED to complete and other terminal names to lowercase. Keep every attempt and fallback separately. Select exactly one terminal per key at reconciliation. Before close show outstanding keys, on deliberate early close record explicit budget abstentions for skipped requests. Never count interrupted work as success. A changed closed plan creates a successor run.

Recovery procedure: lock, replay commits in dependency order, compare fingerprints with current inputs, quarantine corrupt or incompatible commits, then walk reverse dependencies by consumed field and alternative set. Mark descendants invalid until revalidated. Recompute the earliest invalid partitions, rebind only verified identical outputs with matching authority and lineage. Never reuse a previous guard on content equality alone.

|Change|Earliest invalidation and retained work|
|---|---|
|Interrupted write or reader crash|Retry incomplete partition within budget. Retain committed siblings. Unsupported tasks wait for capability change.|
|Source bytes, permissions or association|Recheck affected slot and document, revoke access on permission loss. Revisit linked SI groups. Preserve independent documents.|
|Layout, reader, backend or config|Rebuild affected inventories or reader tasks and downstream candidates. Log-only changes affect reports only.|
|Resolver, alias or attribution|Reopen affected search buckets including previously unmatched peers. Preserve fragments and unrelated tests.|
|Review supersession, rule update or stale guard|Rebuild affected effective fields, dependent requests, derived descendants and projections. If scope unknown invalidate whole affected domain. Never revise a sealed blind prediction.|

## 4. Budgets and diagnostics

Provisional default one local document and one region worker at a time. No automatic retries or optional model loading by default. Before admission require configured limits for pages, decompressed bytes, crop pixels, per-task and run time, process-tree memory, concurrent workers, open files, temporary and persistent bytes, minimum free space, retries, OCR area and model count/weights. Derive a workstation profile from researcher-run synthetic trials recording cold and warm time, largest crop, peak process-tree working set, free disk and output growth. Reserve OS headroom. Unknown hard-limit support disables expensive backends.

Preflight dimensions before rendering. Stream crops, release buffers, reuse only mode-private approved models. Supervise deadlines with monotonic time and worker containment where available. On pressure stop admission, checkpoint, cancel then terminate stuck workers within configured grace, record unprocessed extent. Retry only transient errors within both budgets. No automatic deletion of scientific history. Stop on storage ceiling pending authorized maintenance.

NEW event fields run, document, stage, partition, attempt, backend/version, resource samples, start/end, outcome, reason, retry class and commit ref. Redact source text and secrets. Aggregate by stage, modality, document and run. Report wall time separately from summed worker time, sampled peak memory with sampling interval, disk high-water and final bytes, retried tasks/requested tasks and backend failures/attempts. Unmeasured is unknown.

Use M05 denominators for fulfilled slots, assessed units, located references, terminal mix and unique candidates per region. Report resolved/eligible requested links, conflicts/assessed event groups, abstained and unsupported/requested tasks, vetoed/submitted operations and distinct reviews/100 requested regions alongside raw counts, unresolved items and recorded human minutes. Split source-level reviews separately. Zero denominator = NOT_ASSESSED.

For each unique emitted assertion classify the most involved production step: manual supply, human assistance including coordinates, automatic with manual confirmation including layout, fully automatic, or unknown. Divide each by all emitted assertions including unknown. Separately report autonomous complete tasks/all requested tasks to expose nonproduction. Track researcher adjudication as an independent flag and decided/queued issues. Never infer scientific recall from these rates.

"""Read-only Final QC integration. Run with python -m psk_tmd.corpus.extraction.qc_overlay."""
import csv
import hashlib
import io
import json
from collections import Counter, defaultdict
from copy import deepcopy
from pathlib import Path

from . import qc_rules_v1 as rules
from . import qc_effects_v1 as effects
from . import batch07_qc, quantitative_qc

# Trust boundary: only separately reviewed, pinned decisions may be installed.
# Each entry is (researcher receipt ID, exact canonical request JSON).
# No caller-provided approval flag or free-form field patch is accepted.
AUTHORIZED_RECEIPTS = ()
FINAL_PACKAGE = "P2-T02-F-v1"
# Explicit researcher authorization, P2-T02-F "Apply Approved Decisions and
# Finalize", section 1. This is not a SCOPED_QUANTITATIVE_USE receipt.
FINAL_RECEIPT = "Researcher instruction: P2-T02-F — Apply Approved Decisions and Finalize, section 1"
FINAL_APPROVAL = (
    "75ebf5d5072efd3954fe8d4e8ccb2ecc38bc5f1cbc982f6414f2dd93ef39ea57",
    FINAL_RECEIPT,
)


def canonical_request(request):
    return json.dumps(request, sort_keys=True, ensure_ascii=False, allow_nan=False,
                      separators=(",",":"))

VERSION = "scientific_qc_overlay_v0_2"
PENDING = ("PARTIAL", "ISOLATED", "FOLLOW_UP")
BOOK = Path("data/review/corpus/scientific_qc_review_v0_1/PSK_TMD_Scientific_QC_Review_Matrix_Final.xlsx")
SHA = "187141de937b07254bff0c7cee8609b00604fd4b6f23ca959434355aae5448e1"
BASE = Path("data/interim/corpus")
INVENTORY = BASE / "consolidated_inventory_v0_1/corpus_inventory.json"
IMPACT = Path("docs/codex/scientific_extraction_reliability/task30_closure_v0_1/final_validator_impact.csv")
TAGS = ("pilot", "validation", *(f"batch{i:02}" for i in range(1, 8)))
COLUMNS = {
    "A": "Paper ID", "B": "Review ID", "C": "Snapshot", "I": "Source issue (verbatim)",
    "K": "Affected record IDs", "M": "Provenance IDs", "N": "Source page hints",
    "O": "Current review status", "P": "Researcher decision",
    "Q": "Decision justification (editable)", "R": "Source recommended action",
}
KEYS = dict(samples="sample_id", tests="test_id", measurements="measurement_id",
            conditions="condition_id", provenance="provenance_id", synthesis_records="synthesis_id",
            sample_components="sample_component_id", material_components="component_id",
            mechanism_claims="claim_id", characterization_evidence="characterization_id")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def workbook(path, *, include_evidence=False):
    import openpyxl

    raw = path.read_bytes()
    require(len(raw) == 390879 and hashlib.sha256(raw).hexdigest() == SHA, "Final workbook identity")
    book = openpyxl.load_workbook(io.BytesIO(raw), read_only=True, data_only=False)
    try:
        require(len(book.sheetnames) == 110, "Final workbook sheet count")
        sheet = book["REVIEW MATRIX"]
        it = sheet.iter_rows(max_col=18, values_only=True)
        header = next(it)
        columns = {k: ord(k)-65 for k in COLUMNS}
        require(all(header[j] == COLUMNS[k] for k, j in columns.items()), "Review matrix headers")
        matrix = {}
        for row, values in enumerate(it, 2):
            if not any(values[:3]):
                require(not any(values[15:17]), "Detached decision")
                continue
            data = {k: values[j] for k, j in columns.items()}
            rid = data["B"]
            require(rid and rid not in matrix and all(isinstance(data[k], str) and data[k].strip()
                                                      for k in "ACPQ"), f"Invalid matrix row {row}")
            matrix[rid] = (row, data)
        removed = book["REMOVED CASE 47 - AUDIT"]
        require(tuple(removed.cell(5, i).value for i in (1, 2, 3)) ==
                ("PAP-NC01-0005", "XB01-REVIEW-0006", "scientific_extraction_batch01_v0_1"),
                "Case47 audit identity")
        require(len(matrix) == 129 and "XB01-REVIEW-0006" not in matrix, "Active matrix scope")
        return (matrix, effects.project_tables(book)) if include_evidence else matrix
    finally:
        book.close()


def snapshots(root, *, aqe_stimuli=None):
    records, issues, owners = {}, {}, {}
    counts = Counter()
    for tag in TAGS:
        folder = f"scientific_extraction_{tag}_v0_1"
        stem = "validation" if tag == "validation" else "extraction"
        path = BASE / folder / (stem + "_snapshot.json")
        raw = json.loads((root / path).read_bytes())
        nested = tag == "validation"
        d = raw["complex_paper_extraction"] if nested else raw
        if tag == "batch03" and aqe_stimuli is not None:
            for stimulus in d["test_stimuli"]:
                if "bandpass_nm" in (stimulus.get("wavelength") or {}):
                    test_id = stimulus["test_id"]
                    require(test_id not in aqe_stimuli, f"Duplicate bandpass {test_id}")
                    aqe_stimuli[test_id] = stimulus
        prefix = "#" + ("/complex_paper_extraction" if nested else "")
        for paper in d["papers"]:
            pid = paper["paper_id"]
            require(pid not in owners, f"Duplicate snapshot paper {pid}")
            owners[pid] = (tag, paper["document_id"])
        tables = {**KEYS, "pending_reviews": "review_id"}
        if tag in ("pilot", "batch04", "batch06"):
            tables["test_additives"] = "additive_id"
        for table, field in tables.items():
            for i, record in enumerate(d.get(table, [])):
                key = record[field]
                pid = record.get("paper_id")
                if not pid and table == "sample_components":
                    pid = records[record["sample_id"]]["paper"]
                if table == "test_additives":
                    test = records[record["test_id"]]
                    require(test["snapshot"] == folder and pid in (None, test["paper"]), key)
                    pid = test["paper"]
                require(key and key not in records and key not in issues, f"Duplicate ID {key}")
                require(pid in owners and owners[pid][0] == tag, f"Source owner {key}")
                ptr = f"{prefix}/{table}/{i}"
                item = dict(paper=pid, snapshot=folder, source=path.as_posix()+ptr,
                            pointer=tag+ptr, table=table, original=record)
                (issues if table == "pending_reviews" else records)[key] = item
                counts[table] += 1
    require(len(owners) == 24 and [counts[k] for k in
            ("samples","tests","measurements","pending_reviews","provenance")] ==
            [201,748,477,148,167], "Unexpected snapshot populations")
    return records, issues, owners


def restrictions(root, records, inventory):
    expected = {}
    with (root / IMPACT).open(encoding="utf-8-sig", newline="") as stream:
        for i, row in enumerate(csv.DictReader(stream), 2):
            key = row["measurement_id"]
            if key in rules.EARLIER:
                require(row["paper_id"] == rules.EARLIER[key], key)
                kind = "earlier_withheld"
            elif (row["current"], row["final_task29c"]) == ("CONDITIONALLY_USABLE", "WITHHOLD_PENDING_REVIEW"):
                metric = row["quantity_type"]
                if metric == "apparent_quantum_efficiency":
                    kind = "author_AQE"
                else:
                    require(metric.endswith("rate_constant"), key)
                    kind = "author_kinetic_fit"
            else:
                continue
            require(key not in expected and row["final_task29c"] == "WITHHOLD_PENDING_REVIEW", key)
            expected[key] = dict(origin=kind, paper=row["paper_id"], status="WITHHELD",
                                 rules=row["final_rules"], evidence=f"{IMPACT.as_posix()}#record={i}")
    seen = set()
    for paper in inventory:
        for item in paper["restrictions"]:
            key = item["measurement_id"]
            x = expected[key]
            require(key not in seen and x["paper"] == paper["paper_id"] == records[key]["paper"]
                    and records[key]["pointer"] == item["source"] and records[key]["table"] == "measurements"
                    and item["status"] == x["status"] and item["origin"] == x["origin"], key)
            seen.add(key)
    require(seen == set(expected) and Counter(x["origin"] for x in expected.values()) ==
            Counter(author_kinetic_fit=38, author_AQE=6, earlier_withheld=3), "Restriction population")
    return expected


def split_ids(value):
    return list(dict.fromkeys(t.strip() for t in (value or "").split(";") if t.strip()))


def scoped(records, paper, snapshot, key):
    item = records.get(key)
    require(item is not None, f"Missing target {key}")
    require((item["paper"], item["snapshot"]) == (paper, snapshot), f"Foreign target {key}")
    return item["original"]


def stage(decision, records, evidence=()):
    case = decision["case"]
    cells = decision["cells"]

    def linked(key):
        return scoped(records, cells["A"], cells["C"], key)

    if (decision["linkage"] != "EXACT_LINK" or case in rules.DEPENDENCIES
            or case in rules.AMBIGUOUS or case in rules.UNRESOLVED):
        return "ISOLATED", rules.pending_reason(case), []
    targets = {key: linked(key) for key in split_ids(cells["K"])}
    require(targets and set(targets) == set(decision["snapshot_targets"]), "K and review targets disagree")
    for key in split_ids(cells["M"]):
        linked(key)
        require(records[key]["table"] == "provenance", f"Invalid provenance {key}")
    edits = rules.plan(case, targets, linked) if case in rules.SCOPES else []
    legacy_count = len(edits)
    edits.extend(effects.record_edits(case, targets, linked))
    scope = effects.scope_effect(case, cells["A"], evidence)
    require(edits or scope, f"No implemented decision effect for {case}")
    require(len({(k,f) for k,f,v in edits}) == len(edits), "Duplicate edits")
    changes = []
    for i, (key, field, value) in enumerate(edits):
        source = linked(key)
        if field in source:
            require((case, key, field) in {(30,"XB05-CONDITION-0044","duration"),
                                           (34,"XB06-MEASUREMENT-0075","value")}, "Protected field")
        source_field = "time" if field == "harmonized_time" else field
        changes.append(dict(target=key, field=field, source=records[key]["source"],
                            namespace="effective" if i < legacy_count else "qc_fields",
                            existed=field in source, source_field=source_field,
                            before=source.get(source_field), after=value))
    decision["scope_effect"] = scope
    if case in effects.RESIDUAL:
        return "PARTIAL", effects.RESIDUAL[case], changes
    if case in effects.CONSTRAINTS:
        return "RESTRICTED", effects.CONSTRAINTS[case], changes
    if case in (2,4,25,37,39,86,100):
        return "RESTRICTED", "Scoped reuse constraint only", changes
    if case in (6,13,15,17,22,23):
        return "CONFIRMED", "Qualified interpretation retained without pooling", changes
    if case in (41,43):
        return "CONFIRMED", "Preserve author metrics with reviewed assay context", changes
    return "APPLIED", "Reviewed context or explicit fields only. No release.", changes


class Overlay:
    """Immutable-source projection. Each call materializes a detached view from history."""

    def __init__(self, records, decisions, holds, removed, outside, evidence=None,
                 *, proposals=(), assessments=None):
        self._records = records
        self._holds = holds
        self._changes = defaultdict(list)
        self._decisions = decisions
        self._removed = removed
        self._outside = outside
        self._assessments = assessments or {}
        self._final = {}
        self._final_receipt = None
        self._proposals = {p["issue"]:p for p in proposals}
        self._listed = defaultdict(list)
        for p in proposals:
            for key in p["target_effects"]:
                self._listed[key].append(p["issue"])
        slots = defaultdict(set)
        for case, d in decisions.items():
            d["scope_effect"] = {}
            if case in rules.UNBOUND:
                d["unbound_disposition"] = dict(scope="DECISION_ONLY", target="UNRESOLVED",
                                                constraint=rules.UNBOUND[case])
            try:
                require(case == d["case"] and case != 47, "Invalid active case")
                if case == 130:
                    require(decisions.get(88, {}).get("outcome") == "APPLIED"
                            and decisions[88]["cells"]["A"] == d["cells"]["A"],
                            "Case88 identity separation unavailable")
                if case in (91, 92):
                    require(decisions.get(90, {}).get("outcome") == "APPLIED"
                            and decisions[90]["cells"]["A"] == d["cells"]["A"],
                            "Case90 source verification unavailable")
                status, reason, changes = stage(d, records, (evidence or {}).get(case, ()))
            except (ValueError, KeyError) as error:
                status, reason, changes = "ISOLATED", str(error), []
            d.update(outcome=status, reason=reason, changes=changes)
            for x in changes:
                slots[x["target"], x["field"]].add(case)
        conflicts = {c for cases in slots.values() if len(cases)>1 for c in cases}
        for case, d in decisions.items():
            if case in conflicts:
                d.update(outcome="ISOLATED", reason="Competing field edits", changes=[], scope_effect={})
            for change in d["changes"]:
                self._changes[change["target"]].append((case, change))

    def reviewed_scope(self, paper_id, case):
        """One reviewed system, series or evidence set. K is context, not a row join."""
        d = self._decisions[case]
        require(d["cells"]["A"] == paper_id, "Foreign paper")
        require(d["outcome"] != "ISOLATED", d["reason"])
        return deepcopy(dict(version=VERSION, paper=paper_id, case=case, review=d["cells"]["B"],
            authority=d["authority"], decision=d["cells"]["P"], rationale=d["cells"]["Q"],
            context_ids=d["snapshot_targets"], source=d["source"], outcome=d["outcome"],
            reason=d["reason"], effects=d["scope_effect"], changes=d["changes"],
            quantitative_use="NO_RELEASE_GRANTED", ml_release=False))

    def _proposal_evidence(self):
        """Original proposal wording is part of the signed-off package identity."""
        return deepcopy(dict(
            batch07=[self._proposals[k] for k in sorted(self._proposals)],
            task30=[v for k,v in sorted(self._assessments.items()) if k not in rules.EARLIER],
            earlier=[v for k,v in sorted(self._assessments.items()) if k in rules.EARLIER]))

    def _current_review(self, key, evidence):
        row = deepcopy(evidence)
        if key in self._final:
            row.update(status="FINAL", disposition_approved=True,
                       final_decision=deepcopy(self._final[key]),
                       approval=deepcopy(self._final_receipt))
            if key in self._proposals:
                row["historical_question"] = row.pop("remaining_question")
                row["approved_context"] = row.pop("proposed_context")
            else:
                row["historical_question"] = row.pop("review_question")
        return row

    def review_batch(self):
        """Expose current decisions separately from historical technical assessments."""
        batch = self._proposal_evidence()
        for group, rows in batch.items():
            identity = "issue" if group=="batch07" else "measurement_id"
            batch[group] = [self._current_review(row[identity],row) for row in rows]
        return batch

    def decision_package(self):
        """One deterministic approval payload including full historical review evidence."""
        batch = self._proposal_evidence()
        if tuple(map(len,(batch["batch07"],batch["task30"],batch["earlier"]))) != (18,44,3):
            raise ValueError("Incomplete final package")
        recommendations = {}
        for issue in batch["batch07"]:
            key = issue["issue"]
            status, action = batch07_qc.FINAL[int(key[-4:])]
            issue["doi"] = batch07_qc.DOIS[issue["paper"]]
            recommendations[key] = dict(disposition=status, effect=action,
                paper=issue["paper"], population="batch07", targets=sorted(issue["target_effects"]),
                quantitative_use="WITHHELD" if issue["blocks_quantitative_use"] else "NO_RELEASE_GRANTED")
        for group in ("task30","earlier"):
            for row in batch[group]:
                key = row["measurement_id"]
                status, action = quantitative_qc.final_recommendation(row)
                recommendations[key] = dict(disposition=status, effect=action, paper=row["paper"],
                    population=group, targets=[key], quantitative_use="WITHHELD")
        targets = {k for r in recommendations.values() for k in r["targets"]}
        payload = dict(package=FINAL_PACKAGE, overlay=VERSION, recommendations=recommendations,
                       evidence=batch, originals={k:self._records[k]["original"] for k in sorted(targets)},
                       quantitative_release=False, ml_release=False, publication=False)
        digest = hashlib.sha256(canonical_request(payload).encode("utf-8")).hexdigest()
        return dict(sha256=digest, payload=deepcopy(payload))

    def apply_final(self):
        """Return a detached approved overlay. Never edit the proposal or historical data."""
        package = self.decision_package()
        if FINAL_APPROVAL != (package["sha256"], FINAL_RECEIPT):
            raise PermissionError("Missing or stale P2-T02-F researcher receipt")
        result = deepcopy(self)
        result._final = package["payload"]["recommendations"]
        # Reconstruct the perimeter from the bound targets, including overlaps.
        result._listed = defaultdict(list)
        for key, decision in result._final.items():
            decision.update(status="FINAL", disposition_approved=True)
            for target in decision["targets"]:
                require(result._records[target]["paper"]==decision["paper"], "Foreign final target")
                if decision["population"]=="batch07":
                    result._listed[target].append(key)
        result._final_receipt = dict(package=FINAL_PACKAGE, sha256=package["sha256"],
                                     receipt=FINAL_APPROVAL[1])
        return result

    def final_dispositions(self):
        return deepcopy(dict(receipt=self._final_receipt, decisions=self._final,
                             pending=sorted((self._proposals.keys() | self._assessments.keys())
                                            - self._final.keys())))

    def request(self, paper_id, subject, action, purpose):
        """Construct an exact review request, never a grant. No arbitrary edits."""
        require(isinstance(purpose,str) and purpose.strip(), "Missing use scope")
        if action == "ADOPT_BATCH07_CONTEXT":
            require(subject not in self._final, "Batch07 disposition already final")
            evidence = self._proposals.get(subject)
            require(evidence and evidence["paper"]==paper_id, "Unknown or foreign proposal")
            targets = sorted(evidence["target_effects"])
        elif action == "SCOPED_QUANTITATIVE_USE":
            evidence = self._assessments.get(subject)
            require(evidence and evidence["paper"]==paper_id, "Unknown or foreign restriction")
            targets = [subject]
        else:
            raise ValueError("Unsupported scientific action")
        return deepcopy(dict(version=VERSION, authority_version="P2-T02-v1", paper=paper_id,
            action=action, purpose=purpose, subject=subject, evidence=evidence,
            originals={k:self._records[k]["original"] for k in targets}))

    def authorized_view(self, paper_id, subject, action, purpose, receipt):
        """Apply one separately pinned authorization in a detached, purpose-only view."""
        req = self.request(paper_id,subject,action,purpose)
        if not receipt or (receipt,canonical_request(req)) not in AUTHORIZED_RECEIPTS:
            raise PermissionError("No matching researcher authorization")
        if action == "ADOPT_BATCH07_CONTEXT":
            req["evidence"]["status"] = "RESEARCHER_APPROVED_CONTEXT"
            # Context adoption does not lift any quantitative holds.
        else:
            view = self.effective(paper_id,subject)
            require(not view["batch07_blockers"] and not any(
                t["field"] in ("rate_status","H2_reuse","QC_hold") for t in view["trace"]),
                "Separate QC hold")
            req["scoped_use"] = dict(measurement=subject,purpose=purpose,receipt=receipt)
        return dict(receipt=receipt, applied=req, ml_release=False, publication=False)

    def contains_record(self, record_id):
        return record_id in self._records

    def validate_operation(self, operation, primary, *inputs, target_unit=None):
        """Resolve reviewed dependencies before permitting any technical operation."""
        from .scientific_validation import consume
        return consume(operation, primary, *inputs, overlay=self, target_unit=target_unit)

    def effective(self, paper_id, record_id):
        """Return historical and curated fields together. Never use as release authority.

        qc_fields contains opt-in reviewed values, never a model constructor payload.
        review_contexts links to reviewed_scope(), not individual row assignments.
        Restrictions on a test or a shared condition remain scoped to that context.
        Paper warnings do not assign an isolated decision to a particular record.
        """
        item = self._records[record_id]
        require(item["paper"] == paper_id, "Foreign paper")
        view = deepcopy(item["original"])
        trace = []
        supplemental = {}
        withheld = record_id in self._holds
        for case, edit in self._changes.get(record_id, ()):
            destination = supplemental if edit["namespace"] == "qc_fields" else view
            destination[edit["field"]] = deepcopy(edit["after"])
            decision = self._decisions[case]
            trace.append(dict(case=case, review=decision["cells"]["B"], authority=decision["authority"],
                              decision=decision["cells"]["P"], rationale=decision["cells"]["Q"],
                              **deepcopy(edit)))
            withheld |= edit["field"] in ("rate_status", "H2_reuse", "QC_hold")
        contexts = [n for n,d in self._decisions.items() if d["cells"]["A"] == paper_id
                    and d["scope_effect"] and record_id in d["snapshot_targets"]]
        pending = [case for case, d in self._decisions.items()
                   if d["cells"]["A"] == paper_id and d["outcome"] in PENDING]
        batch = [x["issue"] for x in self._outside if x["paper"] == paper_id]
        listed = self._listed.get(record_id, ())
        blockers = [rid for rid in listed if self._proposals[rid]["blocks_quantitative_use"]]
        withheld |= bool(blockers)
        provisional = {rid:dict(fields=self._proposals[rid]["fields"],
                                target=self._proposals[rid]["target_effects"][record_id],
                                issue_context=self._proposals[rid]["proposed_context"],
                                status="PROVISIONAL") for rid in listed}
        final = {}
        for key in [*listed,record_id]:
            if key not in self._final:
                continue
            final[key] = dict(self._final[key], authority=self._final_receipt)
            if key in provisional:
                context = provisional.pop(key)
                context.pop("status")
                final[key]["reviewed_context"] = context
            else:
                final[key]["reviewed_context"] = self._assessments[key]["context"]
        isolated = []
        for key, decision in final.items():
            withheld |= decision["quantitative_use"] == "WITHHELD"
            if decision["disposition"] == "ISOLATE_UNRESOLVED_EVIDENCE":
                isolated.append(key)
                continue
            context = decision["reviewed_context"]
            if decision["population"] == "batch07":
                # Only target-specific fields enter the record. Shared issue
                # evidence (e.g. unassigned rates) stays in reviewed_context.
                supplemental.setdefault("batch07", {})[key] = deepcopy(context["target"])
            elif decision["population"] == "earlier":
                supplemental["qualified_endpoint"] = deepcopy(context["clarification"])
        return dict(version=VERSION, source=item["source"], original=deepcopy(item["original"]),
                    effective=view, qc_fields=supplemental, review_contexts=contexts,
                    trace=trace, restriction=deepcopy(self._holds.get(record_id)),
                    paper_follow_up=pending, paper_batch07_issues=batch,
                    batch07_blockers=blockers, provisional_batch07=deepcopy(provisional),
                    final_qc_dispositions=deepcopy(final),
                    isolated_assertions=isolated,
                    technical_assessment=(self._current_review(record_id,self._assessments[record_id])
                                          if record_id in self._assessments else None),
                    quantitative_use="WITHHELD" if withheld else "NO_RELEASE_GRANTED",
                    outside_final_matrix=item["snapshot"] == "scientific_extraction_batch07_v0_1",
                    ml_release=False)

    def require_assertion_use(self, paper_id, record_id, subject):
        """Veto selection of an isolated assertion without blocking unrelated fields."""
        view = self.effective(paper_id, record_id)
        require(subject in view["final_qc_dispositions"], "Outside approved record scope")
        if subject in view["isolated_assertions"]:
            raise PermissionError(f"Isolated assertion {subject}")
        self.require_no_hold(paper_id, record_id)

    def require_no_hold(self, paper_id, *record_ids):
        """Check exact inputs to an operation, including any test/sample it consumes.

        This is a veto only. Absence of a hold grants no reuse authority.
        """
        require(record_ids, "No inputs")
        for key in record_ids:
            if self.effective(paper_id,key)["quantitative_use"]=="WITHHELD":
                raise PermissionError(f"Withheld input {key}")

    def report(self):
        decisions = list(self._decisions.values())
        return deepcopy(dict(version=VERSION, workbook=BOOK.as_posix(), sha256=SHA, size=390879,
            sheet="REVIEW MATRIX", columns=COLUMNS, active=decisions, removed=self._removed,
            batch07=self._outside, restrictions=self._holds,
            final_dispositions=self.final_dispositions(),
            batch07_priorities=dict(Counter(p["priority"] for p in self._proposals.values())),
            task30_assessments=dict(Counter((a["origin"]+"/"+a["unit_check"])
                for k,a in self._assessments.items() if k not in rules.EARLIER)),
            outcomes=dict(Counter(d["outcome"] for d in decisions)),
            active_count=len(decisions), removed_count=len(self._removed),
            outside_count=len(self._outside), active_papers=len({d["cells"]["A"] for d in decisions}),
            restriction_counts=dict(Counter(x["origin"] for x in self._holds.values())),
            linkage=dict(Counter(d["linkage"] for d in decisions)),
            follow_up_definition="Union of partial effects, isolated decisions and outstanding follow-up. Excludes fully enforced restrictions.",
            follow_up=[d["case"] for d in decisions if d["outcome"] in PENDING],
            follow_up_by_outcome={s:[d["case"] for d in decisions if d["outcome"]==s] for s in PENDING},
            evidence_rows={d["case"]:len(d["scope_effect"]["assertions"]) for d in decisions
                           if "assertions" in d["scope_effect"]},
            scoped_effects=sum(bool(d["scope_effect"]) for d in decisions),
            affected_records=len(self._changes), edits=sum(map(len,self._changes.values())),
            authority="P/Q within reviewed scope. No dataset, quantitative or ML release."))


def build_overlay(root=Path(".")):
    """Always verify the receipt before exposing a current-corpus overlay."""
    return _build_proposal(root).apply_final()


def _build_proposal(root=Path(".")):
    root = Path(root)
    matrix, evidence = workbook(root / BOOK, include_evidence=True)
    inventory = json.loads((root / INVENTORY).read_bytes())["papers"]
    stimuli = {}
    records, issues, owners = snapshots(root,aqe_stimuli=stimuli)
    holds = restrictions(root, records, inventory)
    decisions, removed, outside, seen = {}, [], [], set()
    for p in inventory:
        pid = p["paper_id"]
        for group in ("qc", "removed", "batch07"):
            for ref in p[group]:
                rid = ref["issue"]
                item = issues[rid]
                original = item["original"]
                require(rid not in seen and item["paper"] == pid and ref["source"] == item["pointer"]
                        and owners[pid][1] == p["document_id"], f"Review ownership {rid}")
                seen.add(rid)
                batch = item["snapshot"] == "scientific_extraction_batch07_v0_1"
                require(batch == (group == "batch07"), f"Batch07 misclassification {rid}")
                if batch:
                    outside.append(dict(issue=rid, paper=pid, source=item["source"],
                        targets=original.get("affected_record_ids"), status=original.get("status"),
                        outcome="OUTSIDE_AUTHORITY"))
                    continue
                case = ref["case"]
                if group == "removed":
                    require((case, rid, pid, ref["status"]) ==
                            (47,"XB01-REVIEW-0006","PAP-NC01-0005","REMOVED"), "Removed case")
                    removed.append(dict(ref, paper=pid, source_record=item["source"]))
                    continue
                row, cells = matrix[rid]
                require(case != 47 and case not in decisions and row == ref["matrix_row"]
                        and row == case + int(case < 47) and cells["A"] == pid
                        and cells["C"] == item["snapshot"], f"Matrix identity {rid}")
                link = ("AMBIGUOUS_LINK" if case in rules.AMBIGUOUS else
                        "UNRESOLVED_LINK" if case in rules.UNRESOLVED else "EXACT_LINK")
                require(ref["linkage"] == link, f"Attribution mismatch {case}")
                targets = original.get("affected_record_ids") or original.get("test_ids") or []
                require(ref["targets"] == (targets or "UNRESOLVED")
                        and ref["provenance"] == original.get("provenance_ids", []),
                        f"Stale inventory pointer {rid}")
                decisions[case] = dict(case=case, row=row, authority=f"'REVIEW MATRIX'!P{row}:Q{row}",
                    cells=cells, linkage=link, source=item["source"], semantics=rules.semantics(case),
                    snapshot_targets=targets,
                    snapshot_provenance=original.get("provenance_ids", []),
                    qualification=rules.QUALIFICATIONS.get(case, ref.get("qualification")),
                    competing_doi=ref.get("competing_rationale_doi"),
                    related_case=rules.RELATED.get(case), evidence_range=rules.SUPPORT.get(case))
    require(seen == set(issues) and len(removed) == 1 and len(outside) == 18
            and set(decisions) == set(range(1,131)) - {47}
            and len({d["cells"]["A"] for d in decisions.values()}) == 21, "Decision coverage")
    def resolver(pid, folder):
        return lambda key: scoped(records,pid,folder,key)

    proposals = []
    for ref in outside:
        item = issues[ref["issue"]]
        proposals.append(batch07_qc.proposal(item["original"],item["source"],
                         resolver(item["paper"],item["snapshot"])))
    require({p["issue"] for p in proposals} == {f"XB07-REVIEW-{i:04}" for i in range(1,19)},
            "Batch07 review identities")
    assessments = {key:quantitative_qc.historical(key,hold,
                   resolver(hold["paper"],records[key]["snapshot"]),stimuli)
                   for key,hold in holds.items()}
    for key,assessment in assessments.items():
        assessment["source"] = records[key]["source"]
        assessment["historical_status"] = records[key]["original"].get("status")
        assessment["historical_basis"] = records[key]["original"].get("measurement_basis")
        assessment["source_time"] = records[key]["original"].get("time")
        assessment["reported_text"] = records[key]["original"].get("reported_text")
    return Overlay(records, dict(sorted(decisions.items())), holds, removed, outside, evidence,
                   proposals=proposals,assessments=assessments)


if __name__ == "__main__":
    report = build_overlay().report()
    print(json.dumps({key: report[key] for key in
                      ("version","active_count","active_papers","removed_count","outside_count",
                       "restriction_counts","outcomes","linkage","affected_records","edits","follow_up",
                       "follow_up_by_outcome","evidence_rows","scoped_effects")},
                     sort_keys=True))

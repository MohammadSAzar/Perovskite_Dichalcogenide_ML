"""Development adapter for bounded, explicitly keyed experimental XML and native assertions."""
import re
import shlex

from ...band_material_assignment import normalize_formula_text
from ....common.identifiers import EntityPrefix
from ..pdf_evidence import parse_number
from .context import bind, conditions, lineage, names
from .contracts import digest
from .store import encode


def identity(*parts):
    return digest(encode(parts))


# Values are transcribed from single native text nodes. No scientific defaults.
FIELDS = {
    "sample": "formula role aliases panel terminal",
    "step": "method after temperature_C reagent amount unit",
    "composition": "sample stage value unit denominator",
    "test": "sample condition assay aliases panel",
    "setting": "tests field value except",
    "run": "test vessel independent replicate",
    "reading": "event sample test run minute cycle metric unit basis signal value panel origin",
    "figure": "event sample test run minute cycle metric unit basis signal value panel origin uncertainty",
    "reference": "label reading",
    "erratum": "reading before after",
    "claim": "sample test text",
    "evidence": "claim sample test relation method text",
    "hold": "target reason",
    "operation": "action inputs target formula assumption",
}


def parse(record):
    facts, anchors, problems = {}, {}, []
    for unit in record["units"]:
        for region in unit["regions"]:
            for node in region.get("nodes", []):
                match = re.fullmatch(r"/experiment\[1\]/(\w+)\[\d+\]", node["path"])
                if not match or node["selector"] != "text":
                    continue
                kind, key = match[1], node["node_id"]
                anchor = dict(node, region=region["id"], revision=record["revision"])
                try:
                    if (kind not in FIELDS or not key or key in anchors
                            or not re.fullmatch(r"[A-Za-z][\w.-]*", key)):
                        raise ValueError("unknown_or_duplicate_identity")
                    tokens = shlex.split(node["text"])
                    fields = dict(t.split("=", 1) for t in tokens)
                    if (not fields or len(fields) != len(tokens)
                            or fields.keys() - set(FIELDS[kind].split())):
                        raise ValueError("unsupported_fields")
                except ValueError as exc:
                    problems.append(dict(anchor=anchor, reason=str(exc)))
                    continue
                anchors[key] = anchor
                facts.setdefault(kind, {})[key] = dict(fields, anchor=anchor)
    if len(anchors) > 256:
        return {}, {}, [dict(reason="incomplete_search", anchor=record["revision"])]
    return facts, anchors, problems


def resolve(record):
    facts, anchors, problems = parse(record)
    rev = record["revision"]
    work = dict(revision=rev, document=record["identity"], facts=facts,
                anchors=anchors, problems=problems, samples={}, contexts={}, links={},
                withheld=record["withheld"], holds=[], references=[], observations={})
    for key, sample in facts.get("sample", {}).items():
        errors = []
        try:
            steps = lineage(facts.get("step", {}), sample.get("terminal"))
        except ValueError as exc:
            steps = []
            errors.append(str(exc))
        composition = [k for k, c in facts.get("composition", {}).items() if c.get("sample") == key]
        work["samples"][key] = dict(sample, id=EntityPrefix.SAMPLE.value + "-" + identity(rev, key),
                                    formula_clue=normalize_formula_text(sample.get("formula", "")),
                                    pair_id=None, lineage=steps, composition=composition, errors=errors)
    for key in facts.get("test", {}):
        work["contexts"][key] = conditions(facts, key)
    for kind in ("reading", "figure"):
        for key, item in facts.get(kind, {}).items():
            link = bind(work, key, item)
            for role in ("sample", "test"):
                edge = link[role]
                edge.update(edge_ref=identity(rev, key, role), from_ref=key, revision=rev,
                            rule_version="explicit/1", confidence=None,
                            review_required=edge["status"] != "RESOLVED",
                            rationale="unique_scoped_definition" if edge["target"] else "no_unique_owner",
                            dependency_refs=link["dependencies"], supporting_refs=[item["anchor"]])
            work["links"][key] = link
            work["observations"][key] = dict(item, modality=kind,
                                             numeric=parse_number(item.get("value")))
    for hold in facts.get("hold", {}).values():
        if hold.get("target") not in anchors:
            problems.append(dict(anchor=hold["anchor"], reason="unknown_hold_target"))
        else:
            work["holds"].append(hold["target"])
    return work


def acquired(records):
    """Retain every route including quarantines. No guess from a nearby sample."""
    result = []
    for record in records:
        for assertion in record["assertions"]:
            c = assertion["candidate"]
            guard = assertion["operation_guard"]
            obs = c.get("observation", {})
            result.append(dict(id=c["id"], revision=record["revision"], anchor=assertion["region_ref"],
                               kind=c.get("candidate_kind") or c.get("kind") or "text",
                               route=c.get("route", "slice"), binding=assertion["binding"],
                               labels=c.get("labels"), alternatives=obs.get("candidate_links", []),
                               relationships=c.get("relationship_candidates", []),
                               status=guard["technical_compatibility"], guard_ref=identity(guard)))
    return result


def attach(work, main, records):
    """Only explicit restatements with a unique, anchored supplemental cell."""
    for ref, request in work["facts"].get("reference", {}).items():
        label, target = request.get("label"), request.get("reading")
        tasks = [t for t in main["tasks"] if t["reader"] == "reference"
                 and t["reference"]["label"] == label]
        edge = tasks[0]["edge"] if len(tasks) == 1 else {}
        entry = dict(id=ref, target=target, edge=edge, status="UNRESOLVED")
        work["references"].append(entry)
        if edge.get("status") != "PROVISIONAL" or target not in work["links"]:
            continue
        row = work["observations"][target]
        link = work["links"][target]
        if link["errors"] or row["modality"] != "reading":
            continue
        test = work["facts"]["test"][link["test"]["target"]]
        # A literal restatement plus matched caption ownership is required.
        # This edge never promotes the figure to an operational operand.
        captions = [(r, a["candidate"]) for r in records if r.get("revision") == edge["target"]
                    for a in r["assertions"] if a["candidate"].get("kind") == "caption"
                    and a["candidate"]["panel"].startswith(label + " (")]
        if captions:
            if len(captions) != 1:
                continue
            source, caption = captions[0]
            expected = [f"Sample {link['sample']['target']}", f"test {link['test']['target']}",
                        f"condition {test['condition']}"]
            numbers = caption.get("numbers", [])
            if (caption["mentions"] != expected or len(numbers) != 1
                    or numbers[0]["unit"] != row["unit"]
                    or caption["displayed"] != " ".join([caption["panel"], *expected,
                                                         row["metric"], numbers[0]["displayed"]])):
                continue
            entry.update(status="EXPLICIT_RESTATEMENT", candidate=caption["id"])
            work["anchors"][ref] = dict(request["anchor"], candidate=caption["id"],
                                        supplement=source["revision"], span_in_caption=numbers[0]["span"])
            work["links"][ref] = dict(link, id=ref, anchor=work["anchors"][ref],
                                      dependencies=[*link["dependencies"], ref])
            work["observations"][ref] = dict(row, modality="printed_caption",
                                             anchor=work["anchors"][ref], value=numbers[0]["displayed"],
                                             numeric=numbers[0]["value"])
            if source["withheld"]:
                work["holds"].append(ref)
            continue
        cells = [(r, a["candidate"]) for r in records if r.get("revision") == edge["target"]
                 for a in r["assertions"] if a["candidate"].get("kind") == "csv_cell"
                 and a["candidate"]["labels"].get("Reference") == label]
        if len(cells) != 1:
            continue
        source, cell = cells[0]
        labels = cell["labels"]
        if (labels.get("Sample") != link["sample"]["target"]
                or labels.get("Test") != link["test"]["target"]
                or labels.get("Condition") != test["condition"]
                or cell["header"] != f"{row['metric']} ({row['unit']})"
                or cell["numeric_value"] is None):
            continue
        entry.update(status="EXPLICIT_RESTATEMENT", candidate=cell["id"])
        work["anchors"][ref] = dict(request["anchor"], source=cell["row_ref"],
                                    candidate=cell["id"], supplement=source["revision"])
        work["links"][ref] = dict(link, id=ref, anchor=work["anchors"][ref],
                                  dependencies=[*link["dependencies"], ref])
        work["observations"][ref] = dict(row, modality="supplement_table",
                                         anchor=work["anchors"][ref], value=cell["displayed"],
                                         numeric=cell["numeric_value"])
        if source["withheld"]:
            work["holds"].append(ref)

"""Revision-bound review. Only synthetic, source-replayable value corrections here."""
from copy import deepcopy

from .. import scientific_rules
from ..mechanism import find_mechanism_claim
from ..pdf_evidence import parse_number
from .resolution import identity


def assemble_claims(work):
    facts = work["facts"]
    bundles = {}
    for key, claim in facts.get("claim", {}).items():
        sample, test = claim.get("sample"), claim.get("test")
        bound = (sample in work["samples"] and not work["samples"][sample]["errors"]
                 and facts.get("test", {}).get(test, {}).get("sample") == sample
                 and not work["contexts"][test]["errors"] and not work["problems"])
        statement = claim.get("text", "")
        clue = find_mechanism_claim(statement)
        groups = {k: [] for k in ("support", "oppose", "alternative", "unresolved")}
        for evidence in facts.get("evidence", {}).values():
            if evidence.get("claim") != key:
                continue
            relation = evidence.get("relation")
            if (not bound or relation not in groups or evidence.get("sample") != sample
                    or evidence.get("test") != test):
                relation = "unresolved"
            groups[relation].append(evidence)
        held = work["withheld"] or bool(set(work["holds"]).intersection(
            [key, sample, test, *work["contexts"].get(test, {}).get("sources", []),
             *(k for k, e in facts.get("evidence", {}).items() if e.get("claim") == key)]))
        row = dict(paper_id=work["document"]["paper_id"], claim_id=key, sample_id=sample,
                   quantitative_use="WITHHELD" if held else "NO_RELEASE_GRANTED",
                   scope="sample", attribution="explicit" if bound else "unresolved",
                   provenance_ids=[claim["anchor"]["region"]], author_mechanism_claim=statement,
                   supporting_observations=groups["support"], contradictions=groups["oppose"],
                   reviewed_mechanism_label=None, ChargeTransferClass=None,
                   confidence=None, has_disagreement=None, final_training_eligibility=False)
        bundles[key] = dict(claim=claim, evidence=groups, subject_verified=bound,
                            author_label_candidate=clue[1].value if clue else None,
                            researcher_decision=None, ml_class=None, ml_eligible=False,
                            mechanism_guard=scientific_rules.evaluate("mechanism", row))
    return bundles


def queue(work):
    items = {}

    def add(reason, targets, field, alternatives, priority="blocking"):
        refs = sorted(set(targets))
        uid = identity(work["revision"], reason, refs, field, alternatives)
        items[uid] = dict(id=uid, revision=work["revision"], targets=refs, field=field,
                          anchors=[work["anchors"][k] for k in refs], reason=reason,
                          alternatives=alternatives, priority=priority,
                          affected_operations=[k for k, op in work["operations"].items()
                                               if set(refs).intersection(op["closure"])],
                          proposed_action="retain evidence and restrict affected use",
                          decision=None, predecessor=None)

    for problem in work["problems"]:
        add(problem["reason"], [], "source", [problem["anchor"]])
    for key, link in work["links"].items():
        if link["errors"]:
            add("unresolved_scope", [key], "attribution", [link])
    for event in work["events"].values():
        if event["relation"] in {"CONFLICTING", "INCOMPATIBLE", "UNRESOLVED"}:
            add(event["relation"], event["members"], "value", event["assertions"])
    for edge in work["references"]:
        if edge["status"] == "UNRESOLVED":
            add("unresolved_reference", [edge["id"]], "association", [edge])
    for key, bundle in work["claims"].items():
        add("interpretation_unreviewed", [key], "mechanism", bundle["evidence"], "scientific")
    for key, op in work["operations"].items():
        if op["guard"]["technical_compatibility"] == "RESTRICTED":
            add("restricted_operation", [key], "operation", op["guard"]["reasons"])
    for key, correction in work["facts"].get("erratum", {}).items():
        target = correction.get("reading")
        if (target in work["observations"] and work["observations"][target]["modality"] == "reading"
                and not work["links"][target]["errors"] and work["observations"][target]["numeric"] is not None):
            add("source_correction", [target], "value", [key, correction])
        else:
            add("unresolved_correction", [key], "value", [correction])
    return items


def replay(work, receipts):
    """D-only simulation. Rebuild from immutable originals, never from a cached effective row."""
    effective = deepcopy(work["observations"])
    history, latest = {}, {}
    for receipt in receipts:
        if set(receipt) != {"review", "revision", "reviewer", "reason", "target", "field",
                            "before", "after", "predecessor", "purpose"}:
            raise ValueError("invalid receipt shape")
        token = identity(receipt)
        if token in history:
            continue
        item = work["reviews"].get(receipt["review"])
        target = receipt["target"]
        if (not item or item["reason"] != "source_correction" or item["targets"] != [target]
                or receipt["field"] != "value" or receipt["purpose"] != "synthetic_replay"
                or receipt["revision"] != work["revision"] or not receipt["reviewer"]
                or not receipt["reason"] or latest.get(target) != receipt["predecessor"]):
            raise ValueError("stale or widened scope")
        source = item["alternatives"][1]
        if (receipt["before"] != effective[target]["value"] or source.get("before") != receipt["before"]
                or source.get("after") != receipt["after"] or parse_number(receipt["after"]) is None):
            raise ValueError("unsupported correction")
        effective[target].update(value=receipt["after"], numeric=parse_number(receipt["after"]))
        history[token] = deepcopy(receipt)
        latest[target] = token
    return dict(observations=effective, history=history, latest=latest,
                revision=identity(work["revision"], history), quantitative_use="NO_RELEASE_GRANTED")

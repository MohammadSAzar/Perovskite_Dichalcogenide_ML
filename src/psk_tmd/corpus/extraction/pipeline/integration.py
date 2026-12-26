"""Event-first resolution over immutable discovery records, development only."""
from .operations import guarded_requests
from .resolution import acquired, attach, identity, resolve
from .review import assemble_claims, queue, replay


def reconcile(work):
    events = {}
    for key, link in work["links"].items():
        if link["errors"]:
            continue
        row = work["observations"][key]
        # An explicit event name alone cannot bridge owners, runs or clocks.
        scope = [work["revision"], link["sample"]["target"], link["test"]["target"],
                 link["run"], link["minute"], link["cycle"], row["event"], row["metric"],
                 row["signal"]]
        event_id = link["event_key"] = identity(scope)
        event = events.setdefault(event_id, dict(scope=scope, members=[], assertions=[]))
        event["members"].append(key)
        event["assertions"].append(dict(id=key, displayed=row.get("value"), value=row["numeric"],
                                        unit=row["unit"], basis=row["basis"], modality=row["modality"],
                                        origin=row.get("origin"), uncertainty=row.get("uncertainty"),
                                        anchor=link["anchor"]))
    for event in events.values():
        members = event["assertions"]
        exact = [m for m in members if m["origin"] == "direct"]
        if len({(m["unit"], m["basis"]) for m in members}) > 1:
            relation = "INCOMPATIBLE"
        elif len({m["value"] for m in exact if m["value"] is not None}) > 1:
            relation = "CONFLICTING"
        elif any(m["value"] is None or not m["origin"] for m in members):
            relation = "UNRESOLVED"
        elif len(exact) != len(members):
            relation = "COMPLEMENTARY"
        elif len(members) == 1:
            relation = "SINGLE"
        elif len({m["modality"] for m in members}) > 1:
            relation = "CORROBORATING"
        else:
            relation = "REPEATED"
        event.update(relation=relation, independent_event_count=None)
    return events


def integrate(records, receipts=()):
    from copy import deepcopy

    pending = list(receipts)
    ledger = dict(version="resolution/0.1", candidates=acquired(records), works={},
                  unresolved=[], characterization=[], scientific_recall="NOT_ASSESSED")
    for record in records:
        for assertion in record["assertions"]:
            c = assertion["candidate"]
            if c.get("kind") == "characterization":
                ledger["characterization"].append(dict(id=c["id"], anchor=assertion["region_ref"],
                                                        subject=None, ml_class=None))
            if assertion["binding"]["status"] != "RESOLVED":
                ledger["unresolved"].append(dict(id=identity(record["revision"], c["id"]),
                    target=c["id"], anchor=assertion["region_ref"], reason=assertion["binding"],
                    alternatives=c.get("relationship_candidates", []), decision=None))
        if (record.get("role") != "main" or not record["name"].endswith(".xml")
                or not record.get("discovery_commit")):
            continue
        work = resolve(record)
        if not work["facts"] and not work["problems"]:
            continue
        attach(work, record, records)
        work["events"] = reconcile(work)
        work["claims"] = assemble_claims(work)
        work["operations"] = guarded_requests(work)
        work["reviews"] = queue(work)
        scoped = [r for r in pending if r.get("revision") == work["revision"]]
        pending = [r for r in pending if r not in scoped]
        view = work["effective"] = replay(work, scoped)
        if scoped:
            revised = deepcopy(work)
            revised["observations"] = view["observations"]
            for target, token in view["latest"].items():
                item = work["reviews"][view["history"][token]["review"]]
                revised["links"][target]["dependencies"].append(item["alternatives"][0])
                item["decision"] = token
            revised["events"] = view["events"] = reconcile(revised)
            revised["operations"] = view["operations"] = guarded_requests(revised)
            view["reviews"] = queue(revised)
            for item in view["reviews"].values():
                if item["id"] in work["reviews"]:
                    item["decision"] = work["reviews"][item["id"]]["decision"]
        else:
            view["operations"] = work["operations"]
            view["events"] = work["events"]
            view["reviews"] = work["reviews"]
        view["revision"] = identity(view["revision"], view["events"], view["operations"])
        work["dependents"] = {}
        for request, outcome in view["operations"].items():
            for dep in outcome["closure"]:
                work["dependents"].setdefault(dep, []).append(request)
        ledger["works"][work["revision"]] = work
    if pending:
        raise ValueError("unmatched review revision")
    return ledger

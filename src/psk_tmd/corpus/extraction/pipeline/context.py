"""Explicit applicability in one revision. Never inherit from proximity."""
from ..pdf_evidence import parse_number


def names(value):
    return value.split(",") if value else []


def lineage(steps, terminal):
    order, visiting = [], set()

    def visit(key):
        if key in visiting or key not in steps:
            raise ValueError("cyclic_or_missing_step")
        if key in order:
            return
        visiting.add(key)
        for parent in names(steps[key].get("after")):
            visit(parent)
        visiting.remove(key)
        order.append(key)

    if terminal:
        visit(terminal)
    return order


def conditions(facts, test):
    """Expand only enumerated targets. Exceptions name the superseded source."""
    selected = {k: v for k, v in facts.get("setting", {}).items()
                if test in names(v.get("tests"))}
    fields, errors, replaced = {}, [], set()
    for key, setting in selected.items():
        parent = setting.get("except")
        if parent:
            if (parent not in selected or selected[parent].get("except")
                    or setting.get("field") != selected[parent].get("field")):
                errors.append("invalid_exception")
            else:
                replaced.add(parent)
    for key, setting in selected.items():
        if key in replaced:
            continue
        field, value = setting.get("field"), setting.get("value")
        if not field or not value:
            errors.append("missing_setting")
            continue
        if field in {"pH", "reaction_min", "irradiation_min", "temperature_C", "liquid_mL",
                     "initial_mg_L", "dark_min", "catalyst_mg", "irradiance_mW_cm2", "area_cm2"}:
            value = parse_number(value)
        elif field == "additives" and value == "none":
            value = []
        elif field not in {"regime", "objective", "product", "analyte", "spectrum"}:
            errors.append("unsupported_setting")
            continue
        if value is None or (field in fields and fields[field] != value):
            errors.append("conflicting_setting:" + field)
            fields[field] = None
        else:
            fields[field] = value
    return dict(fields=fields, sources=list(selected), replaced=sorted(replaced), errors=errors)


def match(facts, kind, literal, panel):
    candidates = []
    for key, entity in facts.get(kind, {}).items():
        if literal and (key == literal or literal in names(entity.get("aliases"))):
            rejected = bool(entity.get("panel") and panel and entity["panel"] != panel)
            candidates.append(dict(target=key, anchor=entity["anchor"], rejected=rejected,
                                   scoped=not entity.get("panel") or panel == entity["panel"]))
    viable = [c for c in candidates if not c["rejected"]]
    resolved = len(viable) == 1 and viable[0]["scoped"]
    return dict(relation=kind, literal=literal, alternatives=candidates,
                status="RESOLVED" if resolved else "AMBIGUOUS" if viable else "NOT_ASSESSABLE",
                target=viable[0]["target"] if resolved else None)


def bind(work, key, report):
    facts = work["facts"]
    errors = []
    sample = match(facts, "sample", report.get("sample"), report.get("panel"))
    test = match(facts, "test", report.get("test"), report.get("panel"))
    sid, tid, rid = sample["target"], test["target"], report.get("run")
    specimen = work["samples"].get(sid, {})
    experiment = facts.get("test", {}).get(tid, {})
    run = facts.get("run", {}).get(rid, {})
    settings = work["contexts"].get(tid, {})
    if not sid or not tid or experiment.get("sample") != sid or run.get("test") != tid:
        errors.append("unverified_owner")
    if not specimen.get("formula") or specimen.get("role") not in {"control", "composite"}:
        errors.append("unverified_material")
    errors.extend(specimen.get("errors", []))
    errors.extend(settings.get("errors", []))
    clock = parse_number(report.get("minute"))
    cycle = parse_number(report.get("cycle"))
    if (clock is None or clock < 0 or ("cycle" in report and
            (cycle is None or cycle < 1 or not cycle.is_integer()))):
        errors.append("unverified_time_or_cycle")
    if not all(report.get(k) for k in ("metric", "basis", "unit", "signal", "event")):
        errors.append("missing_metric_context")
    if not experiment.get("assay") or not experiment.get("condition") or not settings.get("fields"):
        errors.append("incomplete_test")
    independent = (run.get("independent") == "yes" and bool(run.get("vessel"))
                   and sum(x.get("vessel") == run["vessel"]
                           for x in facts.get("run", {}).values()) == 1)
    deps = [x for x in [key, sid, tid, rid, *settings.get("sources", []),
                        *specimen.get("lineage", []), *specimen.get("composition", [])] if x]
    return dict(id=key, anchor=report["anchor"], sample=sample, test=test, run=rid,
                minute=clock, cycle=cycle, errors=errors, dependencies=deps,
                independence="EXPLICIT" if independent else "NOT_ASSESSED",
                independence_key=[work["revision"], rid] if run else None,
                status="UNRESOLVED" if errors else "RESOLVED")

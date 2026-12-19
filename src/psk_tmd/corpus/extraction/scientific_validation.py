"""Operation boundary for explicit observations and reviewed extraction records.

Historical IDs are resolved against the overlay, never against a caller's
replacement registry. The original structural validator remains a raw audit.
"""
from copy import deepcopy
import re

from .scientific_rules import _evaluate, IDENTITY

LINKS = ("sample_id", "test_id", "condition_id")
RECORDS = ("measurement_id", "claim_id", *LINKS, "component_id", "sample_component_id")


def parents(row):
    d = row.get("derivation")
    return (d.get("parent_ids") if isinstance(d, dict) else None) or row.get("parent_observation_ids") or []


def historical(row):
    """Reserved extraction namespaces, including projected evidence IDs."""
    keys = [row.get(k) for k in (*RECORDS, "observation_id", "paper_id")]
    keys.extend(parents(row))
    keys.extend(row.get("provenance_ids") or [])
    return bool(row.get("historical") or any(
        re.match(r"^(?:PAP-NC01-|X[PBV]\d+-|XVAL-)", str(key)) for key in keys))


def consume(operation, primary, *inputs, overlay=None, target_unit=None):
    raw = deepcopy([primary, *inputs])
    if operation == "preserve":
        return _evaluate(operation, *raw)
    rows = deepcopy(raw)
    problems, views = [], {}
    contains = getattr(overlay, "contains_record", lambda key: False)

    for i, row in enumerate(rows):
        paper = row.get("paper_id")
        def veto(code, field):
            problems.append(dict(code=code, field=field, input_index=i,
                scope={k:row.get(k) for k in IDENTITY},
                references=row.get("provenance_ids") or row.get("source")))

        if row.get("observation_id") and row["observation_id"] != row.get("measurement_id"):
            veto("projection_identity", "observation_id")
        if row.get("quantitative_use") in ("WITHHELD","RESTRICTED","BLOCKED") or row.get("restriction"):
            veto("existing_restriction","quantitative_use")
        if row.get("isolated_assertions"):
            veto("isolated_assertion","isolated_assertions")
        if (isinstance(row.get("derivation"),dict) or parents(row)) and (operation!="derive" or i):
            veto("unvalidated_calculation","derivation")
        if row.get("attribution_status") in ("unresolved","ambiguous","conflicting"):
            veto("ambiguous_dependency","attribution_status")
        if operation=="mechanism" and row.get("scope") not in ("sample","paper","pair","family"):
            veto("unresolved_mechanism_scope","scope")
        if not (historical(row) or any(contains(row.get(k)) for k in RECORDS)
                or any(contains(key) for key in parents(row))):
            continue
        if overlay is None:
            veto("overlay_required","historical")
            continue

        def resolve(field, key):
            try:
                view = overlay.effective(paper,key)
            except (KeyError,ValueError,TypeError):
                veto("unverified_overlay_link",field)
                return {}
            views[key] = view
            if view["quantitative_use"]=="WITHHELD" or view.get("isolated_assertions"):
                veto("overlay_restriction",field)
            data = view["effective"]
            if data.get(field)!=key or data.get("paper_id",paper)!=paper:
                veto("overlay_identity",field)
            if data.get("identity_status") in ("ambiguous","unresolved","conflicting") or (
                    data.get("sample_attribution_status") not in (None,"explicit")):
                veto("ambiguous_dependency",field)
            if (data.get("conflicts") or data.get("blocking_missing_fields") or data.get("conflict_group")
                    or data.get("status")=="conflicting_source_assertion"
                    or data.get("attribution_status") in ("unresolved","ambiguous","conflicting")):
                veto("dependency_conflict",field)
            return data

        root = {"mechanism":"claim_id","normalize":"sample_id"}.get(operation,"measurement_id")
        key = row.get(root)
        # A proposed calculation may be new, but every historical operand must resolve.
        proposal = operation=="derive" and not i and not contains(key) and not historical({root:key})
        if not proposal:
            data = resolve(root,key)
            if not data:
                continue
            if root=="measurement_id" and not all(data.get(k) for k in ("test_id","sample_id")):
                veto("unresolved_measurement_scope",root)
            for k in (*IDENTITY,"claim_id","document_id","document_version"):
                if k in data and row.get(k) is not None and row[k]!=data[k]:
                    veto("overlay_identity",k)
            if root=="measurement_id":
                for k in ("value","quantity_type","original_unit","derived","derivation","value_origin",
                          "measurement_basis","provenance_ids","parent_observation_ids","conflicts"):
                    row.pop(k,None)
            if root=="claim_id":
                for k in ("reviewed_mechanism_label","ChargeTransferClass","final_training_eligibility",
                          "author_mechanism_claim","confidence","has_disagreement"):
                    row.pop(k,None)
            row.update(deepcopy(data))
            if "numeric_value" in row:
                row["numeric_value"] = data.get("value")
                row["metric_type"] = data.get("quantity_type")
            if root=="claim_id" and (not data.get("sample_id") and row.get("sample_id")):
                veto("scope_expansion","sample_id")
            if root=="measurement_id" and any(k in raw[i] and k not in data for k in
                    ("independence_evidence","physical_run_id","independent_replicate")):
                veto("unverified_independence","physical_run_id")
            if root=="sample_id" and not all(k in data for k in ("composition_kind","composition_basis","value")):
                veto("unbound_composition","composition_source")
            if parents(row) and (operation!="derive" or i):
                veto("unvalidated_calculation","derivation")
        if row.get("test_id"):
            test = resolve("test_id",row["test_id"])
            if not test.get("sample_attribution_status") and "sample_attribution_status" in test:
                veto("ambiguous_dependency","test_id")
            for field in ("sample_id","condition_id"):
                if not test.get(field) or row.get(field) not in (None,test[field]):
                    veto("unresolved_test_dependency",field)
                else:
                    row[field] = test[field]
        for field in ("sample_id","condition_id","component_id","sample_component_id"):
            if row.get(field):
                linked = resolve(field,row[field])
                if field=="condition_id":
                    context = row.get("conditions") or {}
                    if not isinstance(context,dict) or any(
                            k in linked and linked[k]!=v for k,v in context.items()):
                        veto("condition_conflict",field)
                if linked.get("material_id") and linked["material_id"]!=row.get("material_id"):
                    veto("material_conflict",field)
        for parent in parents(row):
            resolve("measurement_id",parent)

    if not problems and operation=="derive" and len(rows)==1 and parents(rows[0]) and overlay is not None:
        operands = [views.get(k,{}).get("effective") for k in parents(rows[0])]
        if all(operands):
            return consume(operation, primary, *operands, overlay=overlay, target_unit=target_unit)
    # Supply vetoes before conversion, normalization or arithmetic can run.
    result = _evaluate(operation, *rows, target_unit=target_unit, vetoes=problems)
    result["submitted_evidence"] = raw
    result["qc_dependencies"] = views
    return result

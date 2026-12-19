"""Advisory origin-aware checks. Historical author reports never become machine operands by fiat."""
from copy import deepcopy
from math import isfinite

from .derived_validation import validate_derivation


def number(x):
    return type(x) in (float,int) and isfinite(x)


def classify(record):
    if record.get("status") == "conflicting_source_assertion" or record.get("conflicts"):
        return "UNRESOLVED"
    description = record.get("derivation")
    if isinstance(description,dict) and description.get("formula_id"):
        return "MACHINE_CALCULATION"
    origin = (record.get("value_origin") or "").lower()
    if origin.startswith(("figure_extracted","digitized","graphical_estimate","figure_estimate")):
        return "GRAPHICAL_ESTIMATE"
    if isinstance(description,str) and description:
        text = description.lower()
        if (text.startswith(("author fitted","author pseudo-first-order fit","author uv-vis fit",
                                 "authorlinearfitting","source fitted")) and
                record.get("quantity_type","").endswith("rate_constant")):
            return "AUTHOR_FIT"
        if text.startswith("author") and ("calculated" in text or "incidentphotons" in text):
            return "AUTHOR_CALCULATION"
        return "UNRESOLVED"
    if not record.get("derived") and origin in {
            "source_text","explicit_text_or_table","printed_figure_annotation",
            "explicit_text_or_printed_figure_label","direct_reported"}:
        return "DIRECT_REPORT"
    return "UNRESOLVED"


def assess(record, context, parents=()):
    """Assess one assertion. Context supplies explicit model and reaction metadata.

    A time dimension by itself never establishes fit order or comparability.
    Only machine derivations use the historical formula validator.
    """
    origin = classify(record)
    unit = record.get("original_unit")
    value = record.get("value")
    metric = record.get("quantity_type","")
    missing, conflicts = [], []
    result = dict(origin=origin, metric=metric, value=value, original_unit=unit,
                  source_verification=context.get("source_verification","NOT_VERIFIED"),
                  numeric="FINITE" if number(value) else "INVALID",
                  unit_check="NOT_ASSESSED", reproduction="NOT_DEMONSTRATED",
                  researcher_approved=False, quantitative_use="NO_RELEASE_GRANTED",
                  missing=missing, conflicts=conflicts, context=deepcopy(context))
    if origin=="MACHINE_CALCULATION":
        result["arithmetic"] = validate_derivation(record,parents)
        result["reproduction"] = result["arithmetic"]["status"]
    if origin in ("AUTHOR_FIT","AUTHOR_CALCULATION"):
        for name in ("test_id","paper_id","sample_id","provenance_ids"):
            if not record.get(name):
                missing.append(name)
        for key in ("reaction","conditions"):
            if not context.get(key):
                missing.append(key)
        if record.get("conflict_group") or context.get("conflicting_assertions"):
            conflicts.append("competing assertions")
    if origin=="AUTHOR_FIT":
        order = context.get("order")
        model = context.get("model")
        units = {1:{"s^-1","min^-1","h^-1","s−1","min−1","h−1"},
                 2:{"L mol^-1 min^-1","L mol^-1 s^-1"}}
        if type(order) is not int or order not in units or not model:
            missing.append("model/order")
            result["unit_check"] = "ORDER_UNRESOLVED"
        else:
            result["unit_check"] = "COMPATIBLE" if unit in units[order] else "INCOMPATIBLE"
            if ((model in ("pseudo-first-order","first-order") and order!=1)
                    or (model=="second-order" and order!=2)):
                conflicts.append("model/order")
        if number(value) and value < 0:
            conflicts.append("check rate sign convention")
        for field in ("analyte","fit_interval","fit_statistics","time_series"):
            if not context.get(field):
                missing.append(field)
        result["fit_inputs"] = ("REVIEW_REQUIRED" if context.get("time_series") and
                                context.get("fit_interval") else "INSUFFICIENT")
    elif origin=="AUTHOR_CALCULATION" and metric=="apparent_quantum_efficiency":
        result["unit_check"] = "COMPATIBLE" if unit=="%" else "INCOMPATIBLE"
        if number(value) and not 0 <= value <= 100:
            conflicts.append("check reported percentage and reaction basis")
        for k in ("product","photon_basis","wavelength_nm","photon_flux","irradiation_time",
                  "product_amount","electrons_per_product"):
            v = context.get(k)
            if k in ("product","photon_basis"):
                if not v:
                    missing.append(k)
            elif not number(v) or v<=0:
                missing.append(k)
        if context.get("photon_basis") not in (None,"incident"):
            conflicts.append("not incident photon basis")
        if context.get("product")=="H2" and context.get("electrons_per_product") not in (2,None):
            conflicts.append("H2 electron count")
        result["photon_balance"] = ("INSUFFICIENT" if missing or conflicts or
                                    result["unit_check"]!="COMPATIBLE" or not number(value)
                                    else "REVIEW_REQUIRED")
    if origin=="UNRESOLVED":
        conflicts.append("origin or assertion unresolved")
    result["context_status"] = ("INCOMPLETE" if missing or context.get("missing_conditions")
                                else "NOT_INDEPENDENTLY_VERIFIED")
    return result


def comparable_fits(left,right):
    """Conservative comparison in original units and an explicitly matched assay."""
    def eligible(x):
        c = x["context"]
        return (x["origin"]=="AUTHOR_FIT" and x["unit_check"]=="COMPATIBLE"
                and x["numeric"]=="FINITE" and not x["conflicts"] and not x["missing"]
                and not c.get("missing_conditions") and c.get("basis"))
    return bool(eligible(left) and eligible(right)
                and left["metric"]==right["metric"] and left["original_unit"]==right["original_unit"]
                and all(left["context"][k]==right["context"][k] for k in
                        ("reaction","analyte","model","order","basis","fit_interval","conditions")))


EARLY = {
    "XP16-MEASUREMENTS-0018": (
        "apparent_first_order_rate_constant",.0024,"min1 (printed)",
        "10.1016/j.jphotochem.2022.114169 pp8-9",
        dict(printed=".0024 min1",results=".024 min−1",conflict="decimal and unit",
             related_decision="Case96 remains unbound",pooling=False),
        "Confirm target and unit before using the preferred Results assertion."),
    "XP17-MEASUREMENTS-0033": (
        "Cr(VI)_removal_reduction",99.8,"%", "10.1016/j.jallcom.2023.170669 pp10,13",
        dict(author_term="degradation",analyte="Cr(VI)",minutes=12,
             reduction_product="NOT_ESTABLISHED",conversion_to_CrIII="NOT_VERIFIED"),
        "Is analyte disappearance the intended endpoint? Reduction needs species evidence."),
    "XP17-MEASUREMENTS-0035": (
        "removal_efficiency_after_four_cycles",91,"%", "10.1016/j.jallcom.2023.170669 p7 Fig.6c text",
        dict(metric="RhB degradation efficiency",cycle=4,retention="NOT_ESTABLISHED"),
        "Approve endpoint-only use if appropriate. Retention needs a matched reference."),
}


def final_recommendation(row):
    """Preservation of an assertion is independent of permission to reuse it."""
    key = row["measurement_id"]
    if key in EARLY:
        return {
            "XP16-MEASUREMENTS-0018": ("ISOLATE_UNRESOLVED_EVIDENCE",
                "Printed min1 and decimal conflict. No unit repair or Case96 target inference."),
            "XP17-MEASUREMENTS-0033": ("RETAIN_RESTRICTION",
                "Preserve author Cr(VI) response. No Cr(III) yield or reduction assignment."),
            "XP17-MEASUREMENTS-0035": ("ACCEPT_WITH_QUALIFICATION",
                "RhB degradation efficiency after four cycles only. No retention calculation."),
        }[key]
    if row["origin"]=="AUTHOR_CALCULATION":
        return "RETAIN_RESTRICTION", "Incident-photon AQE only. No independent photon balance."
    if row["origin"]!="AUTHOR_FIT":
        raise ValueError(f"Unknown restricted evidence {key}")
    if row["unit_check"]=="ORDER_UNRESOLVED":
        return "RETAIN_RESTRICTION", "Author fit only. Do not infer order from inverse time."
    return "RETAIN_RESTRICTION", "Preserve reported model and unit. No independent refit or pooling."


def historical(key, hold, linked, stimuli):
    """Join through original owner-checked keys. Preserve unresolved historical qualifications."""
    m = linked(key)
    test = linked(m["test_id"])
    sample = linked(m["sample_id"])
    condition = linked(test["condition_id"])
    provenance = [linked(k) for k in m["provenance_ids"]]
    if (m["measurement_id"]!=key or m["paper_id"]!=hold["paper"] or
            test["sample_id"]!=sample["sample_id"] or not provenance):
        raise ValueError(f"Restricted evidence attribution {key}")
    historical_review = m.get("quantitative_reuse_assessment") or {}
    ctx = dict(reaction=test["application"],conditions=condition,
               missing_conditions=historical_review.get("nonblocking_missing_fields",[]),
               source_verification="HISTORICAL_PROVENANCE", source_quality=historical_review.get("source_quality"),
               basis=m.get("measurement_basis"), conflicting_assertions=m.get("conflict_group"))
    question = "Retain as author evidence only pending contextual and quantitative review."
    if key in EARLY:
        metric,value,unit,source,detail,question = EARLY[key]
        if (m["quantity_type"],m["value"],m["original_unit"])!=(metric,value,unit):
            raise ValueError(f"Earlier assertion changed {key}")
        ctx.update(source_verification="LOCAL_TEXT_CHECK_ONLY",locator=source,clarification=detail)
    elif hold["origin"]=="author_AQE":
        light = stimuli[m["test_id"]]
        if (light["paper_id"]!=m["paper_id"] or m["quantity_type"]!="apparent_quantum_efficiency"
                or "2*evolvedH2molecules/incidentphotons" not in m["derivation"]):
            raise ValueError(f"AQE attribution {key}")
        ctx.update(product="H2",photon_basis="incident",electrons_per_product=2,
                   wavelength_nm=light["wavelength"]["bandpass_nm"],stimulus=light,
                   photon_flux=None,irradiation_time=None,product_amount=None,
                   power_meter="CEL-NP2000",review_context=43)
    else:
        text = m["derivation"].lower()
        first = "pseudo-first-order" in text or "first_order" in m["quantity_type"]
        analyte = {"coupled H2 evolution and TC removal":"TC", "MB photodegradation":"MB",
                   "RhB photodegradation":"RhB", "ARS photodegradation":"ARS",
                   "oxidant-assisted MB conversion":"MB", "oxidant-assisted MO conversion":"MO",
                   "oxidant-assisted RhB conversion":"RhB"}.get(test["application"])
        ctx.update(analyte=analyte, signal="COD" if m["quantity_type"].startswith("COD_")
                   else "UV-vis" if m["quantity_type"].startswith("UV_vis_") else "NOT_SPECIFIED",
                   model="pseudo-first-order" if "pseudo-first-order" in text else
                         "first-order" if first else None,
                   order=1 if first else None,fit_interval=m.get("fit_interval"),
                   fit_statistics=m.get("fit_statistics"),time_series=m.get("time_series"))
        if m["quantity_type"]=="COD_apparent_rate_constant":
            # Linked ratio series, not an assertion that all points entered the fit.
            points = []
            for i in range(28,33):
                p = linked(f"XB01-MEASUREMENT-{i:04}")
                if (p["test_id"],p["sample_id"],p["quantity_type"],p["original_unit"]) != (
                        m["test_id"],m["sample_id"],"COD_ratio","dimensionless"):
                    raise ValueError("COD series mismatch")
                points.append((p["measurement_id"],p["time"],p["value"]))
            ctx.update(candidate_series=points, fit_selection="UNKNOWN", review_context=24)
    result = assess(m,ctx)
    if key in EARLY:
        result["unit_check"] = "AMBIGUOUS_PRINT" if key.startswith("XP16") else "PERCENT_ONLY"
        result["context_status"] = "REVIEW_REQUIRED"
    elif result["origin"]=="AUTHOR_FIT":
        question = ("Confirm model/order, fit interval and matched series before comparison."
                    if not ctx["model"] else "Verify fit interval, raw series and assay comparability.")
    else:
        question = "Require incident photon flux, matched H2 amount and exposure before reproduction."
    expected = {"author_kinetic_fit":"AUTHOR_FIT","author_AQE":"AUTHOR_CALCULATION"}
    if hold["origin"] in expected and expected[hold["origin"]]!=result["origin"]:
        raise ValueError(f"Unrecognized historical origin {key}")
    result.update(measurement_id=key, paper=m["paper_id"],test=m["test_id"],sample=m["sample_id"],
                  historical_hold=hold, provenance=provenance,original_derivation=m.get("derivation"),
                  quantitative_use="WITHHELD",proposed_change="NONE",review_question=question)
    return result

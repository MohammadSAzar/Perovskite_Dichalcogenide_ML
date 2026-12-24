"""Source-independent operation guards. Compatibility never grants scientific release.

evaluate(operation, primary, *inputs) takes evidence dictionaries with explicit
context. For derive, primary is the proposed output. For compare/aggregate,
all arguments are peers. No automatic entity selection, pooling or refitting.
Use from_evidence for EvidenceObservation and pass overlay for historical inputs.
"""
from copy import deepcopy
from decimal import Decimal

from . import quantitative_qc as quantitative
from .derived_validation import validate_derivation
from .evidence import EvidenceObservation, validate_evidence_collection


MISSING = {"UNKNOWN", "NOT_REPORTED", "NOT_ASSESSED", "NOT_AVAILABLE", "NOT_APPLICABLE",
           "AMBIGUOUS", "CONFLICTING", "UNRESOLVED", "WITHHELD"}
IDENTITY = ("paper_id", "material_id", "sample_id", "test_id", "condition_id",
            "assay_id", "measurement_id")
LIGHT = {"photocatalytic", "photoelectrochemical"}
ELECTRIC = {"electrocatalytic", "photoelectrochemical"}
PERCENT = {"removal_percentage", "dye_removal", "degradation", "conversion", "reduction",
           "product_yield", "cycling_endpoint", "activity_retention", "relative_loss_percent",
           "COD_removal", "COD_reduction_percent", "TOC_removal", "TOC_reduction_percent"}
PHOTON = {"apparent_quantum_efficiency":"incident", "internal_quantum_efficiency":"absorbed",
          "external_quantum_efficiency":"incident"}
# Unit factors within a single dimension, in the indicated basis only.
HYDROGEN = {
    ("H2_amount","absolute"): {"mol":1000000,"mmol":1000,"µmol":1},
    ("H2_amount","mass"): {"mmol/g":1000,"µmol/g":1},
    ("H2_evolution_rate","absolute"): {"mmol/h":1000,"µmol/h":1},
    ("H2_evolution_rate","mass"): {"mmol/g/h":1000,"µmol/g/h":1},
    ("H2_evolution_rate","area"): {"mmol/cm2/h":1000,"µmol/cm2/h":1},
}
OBJECTIVES = {
    "removal_percentage":"removal","dye_removal":"removal","concentration_ratio":"removal",
    "C/C0":"removal","degradation":"degradation","conversion":"conversion",
    "reduction":"reduction","product_yield":"product_yield",
    "COD_ratio":"COD_reduction","COD/COD0":"COD_reduction","COD_removal":"COD_reduction",
    "COD_reduction_percent":"COD_reduction","TOC_concentration":"TOC_reduction",
    "TOC_removal":"TOC_reduction","TOC_reduction_percent":"TOC_reduction",
    "solar_to_hydrogen_efficiency":"water_splitting",
}


def known(x):
    if isinstance(x,str):
        return bool(x.strip()) and x.strip().upper() not in MISSING
    return x is not None and x != [] and x != {}


def positive(x):
    return quantitative.number(x) and x > 0


def from_evidence(observation: EvidenceObservation, context):
    """Only explicit source-supported links can bind sample/test/condition.
    Keep the complete source including displayed text, graph and page.
    """
    raw = observation.model_dump(mode="json")
    row = dict(raw, paper_id=raw["source"]["paper_id"], measurement_id=raw["observation_id"],
               value=raw["numeric_value"], quantity_type=raw["metric_type"],
               document_id=raw["source"]["document_id"], document_version=raw["source"]["document_version"])
    if context.keys() & row.keys():
        raise ValueError("Context cannot overwrite source evidence")
    row.update(deepcopy(context))
    for entity in ("sample","test","condition"):
        links = [x for x in raw["candidate_links"] if x["entity_type"]==entity]
        ids = {x["entity_id"] for x in links}
        field = entity+"_id"
        if (len(ids)!=1 or any(x["status"]!="source_supported" for x in links)
                or (field in row and row[field] not in ids)):
            row[field] = None
        else:
            row[field] = links[0]["entity_id"]
    return row


def evaluate_evidence(operation, observations, contexts, **options):
    """Validate the evidence graph before binding explicit per-observation context."""
    observations = list(observations)
    validate_evidence_collection(observations)
    return evaluate(operation, *(from_evidence(o,contexts[o.observation_id]) for o in observations),
                    **options)


def origin(r):
    kind = r.get("evidence_kind")
    if kind=="unresolved_source_assertion" or r.get("conflicts"):
        return "UNRESOLVED"
    if kind=="graph_digitized_estimate":
        return "GRAPHICAL_ESTIMATE"
    inferred = quantitative.classify(r)
    if inferred!="UNRESOLVED":
        return inferred
    if kind in ("reported_numeric","figure_label_numeric") and not r.get("derived") and not r.get("derivation"):
        return "DIRECT_REPORT"
    return "UNRESOLVED"


def conditions(c, fail):
    """Units are explicit in field names. Rated power is never irradiance."""
    regime = c.get("regime")
    modes = c.get("modes",[]) if regime=="coupled" else [regime]
    if (not isinstance(modes,list) or not all(isinstance(m,str) for m in modes)
            or not set(modes) <= LIGHT | ELECTRIC | {"piezocatalytic","PFC"}
            or len(set(modes)) < (2 if regime=="coupled" else 1)):
        fail("regime","regime")
        return
    if regime=="coupled" and c.get("timing") not in ("simultaneous","sequential"):
        fail("coupled_timing","timing")
    if not set(modes) & (LIGHT | {"PFC"}) and any(
            positive(c.get(k)) for k in ("irradiance_mW_cm2","irradiation_min")):
        fail("unexplained_irradiation","regime")
    if c.get("conflicts") or c.get("missing_conditions"):
        fail("unresolved_conditions","conditions")
    if not positive(c.get("reaction_min")):
        fail("duration","reaction_min")
    if not quantitative.number(c.get("temperature_C")) or c["temperature_C"] <= -273.15:
        fail("temperature","temperature_C")
    if not quantitative.number(c.get("pH")):
        fail("missing_pH","pH")
    if not positive(c.get("liquid_mL")):
        fail("solution_volume","liquid_mL")
    if c.get("objective") in ("removal","conversion","degradation","reduction","TOC_reduction","COD_reduction"):
        if not positive(c.get("initial_mg_L")):
            fail("initial_concentration","initial_mg_L")
        if not quantitative.number(c.get("dark_min")) or c["dark_min"]<0:
            fail("adsorption_interval","dark_min")
    if set(modes) & (LIGHT | {"PFC"}):
        for k in ("irradiance_mW_cm2","irradiation_min"):
            if not positive(c.get(k)):
                fail("light_context",k)
        if c.get("spectrum") not in ("visible","UV","solar_simulated","monochromatic","broadband","IR"):
            fail("unknown_spectrum","spectrum")
        if "cutoff_nm" in c or "pass" in c:
            if not positive(c.get("cutoff_nm")) or c.get("pass") not in ("above","below"):
                fail("filter_direction","cutoff_nm")
            elif positive(c.get("wavelength_nm")) and (
                    (c["pass"]=="above" and c["wavelength_nm"]<c["cutoff_nm"]) or
                    (c["pass"]=="below" and c["wavelength_nm"]>c["cutoff_nm"])):
                fail("wavelength_outside_filter","wavelength_nm")
            elif c.get("spectrum")=="visible" and c["pass"]=="below":
                fail("visible_only_not_established","pass")
        if c.get("spectrum")=="visible" and positive(c.get("wavelength_nm")) and not c.get("spectral_evidence"):
            fail("visible_range_unverified","wavelength_nm")
        if c.get("spectrum")=="monochromatic" and not positive(c.get("wavelength_nm")):
            fail("wavelength","wavelength_nm")
    if "piezocatalytic" in modes:
        for k in ("acoustic_power_W","frequency_kHz"):
            if not positive(c.get(k)):
                fail("acoustic_context",k)
    if set(modes) & (ELECTRIC | {"PFC"}):
        if not known(c.get("electrode_configuration")):
            fail("electrode_configuration","electrode_configuration")
        if "PFC" in modes:
            if c.get("circuit")!="direct_wire" or c.get("bias_V") is not None:
                fail("circuit_conflict","bias_V")
        elif not quantitative.number(c.get("bias_V")) or not known(c.get("reference_electrode")):
            fail("bias_context","bias_V")
    elif c.get("control")!="blank" and not positive(c.get("catalyst_mg")):
        fail("catalyst_mass","catalyst_mg")
    additives = c.get("additives")
    if not isinstance(additives,list):
        fail("unknown_additives","additives")
    else:
        for a in additives:
            if (not isinstance(a,dict) or not known(a.get("name")) or a.get("conflicts")
                    or a.get("role") not in ("oxidant","sacrificial_agent","scavenger","sensitizer","electrolyte")
                    or not positive(a.get("dose")) or not known(a.get("unit"))):
                fail("additive_context","additives")
            elif a["role"]=="sacrificial_agent" and c.get("objective")=="water_splitting":
                fail("sacrificial_not_overall","objective")


def composition(r, fail):
    """Only same-basis fractions can be scaled. No feed-to-product inference."""
    kind, basis = r.get("composition_kind"), r.get("composition_basis")
    if r.get("quantity_type")!="composition":
        fail("composition_required","quantity_type")
    fraction = r.get("fraction_type")
    if kind not in ("nominal","theoretical","measured","author_reported"):
        fail("composition_kind","composition_kind")
    if basis not in ("feed","precursor","final_product","deposited","coating_ink"):
        fail("composition_basis","composition_basis")
    if not known(r.get("composition_source")):
        fail("composition_source","composition_source")
    if r.get("target_basis")!=basis or r.get("target_kind")!=kind:
        fail("basis_or_origin_change","target_basis")
    if kind=="measured" and not known(r.get("measurement_method")):
        fail("unverified_measurement","measurement_method")
    if fraction=="mass_ratio":
        fail("ratio_not_fraction","fraction_type")
    elif fraction not in ("mass_fraction","molar_fraction","atomic_fraction"):
        fail("fraction_dimension","fraction_type")
    if r.get("target_fraction_type")!=fraction:
        fail("fraction_conversion","target_fraction_type")
    if not known(r.get("denominator")) or r.get("target_denominator")!=r.get("denominator"):
        fail("denominator","denominator")
    if not positive(r.get("denominator_amount")) or not known(r.get("denominator_unit")):
        fail("missing_denominator_amount","denominator_amount")
    if not known(r.get("component_id")) or r.get("component_id") not in (r.get("components") or []):
        fail("component_identity","component_id")
    for field in ("components","dopants","substitutions","vacancies"):
        if r.get("target_material",{}).get(field,r.get(field))!=r.get(field):
            fail("material_change",field)
    if r.get("original_unit")!="1" or not quantitative.number(r.get("value")) or r["value"]<0:
        fail("fraction_input","value")
    elif fraction!="mass_ratio" and r["value"]>1:
        fail("fraction_range","value")


def metric(r, c, fail):
    q,u,v = r.get("quantity_type"),r.get("original_unit"),r.get("value")
    basis = r.get("normalization_basis")
    if q in OBJECTIVES and c.get("objective")!=OBJECTIVES[q]:
        fail("objective_mismatch","quantity_type")
    if q in ("H2_amount","H2_evolution_rate"):
        if c.get("objective") not in ("hydrogen_evolution","water_splitting") or c.get("product")!="H2":
            fail("hydrogen_context","objective")
        if u not in HYDROGEN.get((q,basis),{}):
            fail("rate_or_basis_dimension","original_unit")
        if basis=="mass" and (not positive(c.get("normalizing_mass_g")) or
                              c.get("mass_basis") not in ("catalyst","composite","deposited")):
            fail("mass_denominator","mass_basis")
        if basis=="area" and not positive(c.get("exposed_area_cm2")):
            fail("area_denominator","exposed_area_cm2")
    elif q in PERCENT | set(PHOTON) | {"solar_to_hydrogen_efficiency"}:
        if u!="%":
            fail("percentage_unit","original_unit")
        if q in PHOTON and (c.get("photon_basis")!=PHOTON[q] or not positive(c.get("wavelength_nm"))
                            or not known(c.get("product")) or not positive(c.get("electrons_per_product"))):
            fail("photon_basis","photon_basis")
        if q=="solar_to_hydrogen_efficiency" and (c.get("bias_V")!=0 or not c.get("stoichiometry_evidence")):
            fail("unbiased_operation_unverified","bias_V")
        if q in ("cycling_endpoint","activity_retention") and (
                type(r.get("cycle")) is not int or r["cycle"]<1 or not known(r.get("endpoint_metric"))):
            fail("cycling_context","cycle")
        if q=="activity_retention" and not known(r.get("reference_id")):
            fail("retention_reference","reference_id")
    elif q in ("COD_ratio","COD/COD0","concentration_ratio","C/C0"):
        if u not in ("dimensionless","1","COD/COD0" if q.startswith("COD") else "C/C0"):
            fail("ratio_dimension","original_unit")
    elif q=="TOC_concentration":
        if u not in ("ppm","mg/L","g/L","µg/L"):
            fail("concentration_unit","original_unit")
    elif not q or not q.endswith("rate_constant"):
        fail("unsupported_metric","quantity_type")
    if quantitative.number(v) and v<0 and q!="relative_loss_percent":
        fail("negative_or_sign_unresolved","value")
    if r.get("uncertainty") is not None:
        err = r["uncertainty"]
        if (not isinstance(err,dict) or err.get("type") not in ("SD","SE")
                or not quantitative.number(err.get("plus_minus")) or err["plus_minus"]<0
                or err.get("unit")!=u):
            fail("uncertainty_unsupported","uncertainty")
    if "significant_figures" in r and (type(r["significant_figures"]) is not int or r["significant_figures"]<1):
        fail("precision","significant_figures")


def evaluate(operation, primary, *inputs, target_unit=None, overlay=None):
    from .scientific_validation import consume
    return consume(operation, primary, *inputs, target_unit=target_unit, overlay=overlay)


def _evaluate(operation, primary, *inputs, target_unit=None, vetoes=()):
    """Return a detached advisory. No mutation, selection, implicit join or release.

    normalize: dimensionless fraction to % on the declared unchanged basis.
    convert: same H2 metric and basis only. compare/aggregate: matched contexts
    within one assay, with distinct documented runs for aggregation. derive:
    exactly the declared operands. preserve: lossless, including missingness.
    """
    rows = deepcopy([primary,*inputs])
    reasons, origins, assessments = deepcopy(list(vetoes)), [], []
    result = dict(operation=operation, evidence=rows, reasons=reasons, origins=origins,
                  assessments=assessments, scientific_validity="NOT_ADJUDICATED",
                  researcher_approval="NOT_INFERRED", quantitative_use="NO_RELEASE_GRANTED",
                  ml_eligible=False, publication=False, reproducibility="NOT_DEMONSTRATED",
                  missingness=[r.get("missingness",[]) for r in rows])
    result["scope"] = [{k:r.get(k) for k in IDENTITY} for r in rows]

    def reject(i, code, field):
        reasons.append(dict(code=code,field=field,input_index=i,scope=result["scope"][i],
                            references=rows[i].get("provenance_ids") or rows[i].get("source")))

    numeric = operation in {"assess","derive","convert","compare","aggregate"}
    if operation not in {"preserve","attribute","normalize","mechanism","assess","derive","convert","compare","aggregate"}:
        reject(0,"unsupported_operation","operation")
    if operation in ("compare","aggregate","derive") and not inputs:
        reject(0,"missing_inputs","operation")
    if (not numeric or operation in ("assess","convert")) and inputs:
        reject(0,"unexpected_inputs","operation")
    if operation=="mechanism":
        result["mechanism_evidence"] = {k:rows[0].get(k) for k in (
            "author_mechanism_claim","supporting_observations","contradictions",
            "reviewed_mechanism_label","confidence","has_disagreement","ChargeTransferClass",
            "final_training_eligibility")}
        if any(k in primary for k in ("requested_ml_class","assign_ml","approve_training")):
            reject(0,"ml_assignment_forbidden","requested_ml_class")

    for i,r in enumerate(rows):
        def fail(code,field):
            reject(i,code,field)

        source = r.get("source")
        kind = origin(r)
        origins.append(kind)
        if operation=="preserve":
            continue
        if r.get("si_required") and r.get("si_status")!="SOURCE_CHECKED":
            fail("missing_si_support","si_status")
        if not (r.get("provenance_ids") or source):
            fail("missing_source","source")
        if isinstance(source,dict):
            for k in ("paper_id","document_id","document_version"):
                if source.get(k)!=r.get(k):
                    fail("foreign_source",k)
        if operation=="mechanism":
            if not known(r.get("paper_id")):
                fail("missing_identity","paper_id")
            if r.get("scope")=="sample" and (not known(r.get("sample_id")) or r.get("attribution")!="explicit"):
                fail("ambiguous_scope","sample_id")
            if r.get("scope")=="paper" and r.get("sample_id"):
                fail("scope_expansion","sample_id")
            continue
        required = ("paper_id","sample_id","material_id") if operation=="normalize" else IDENTITY
        for key in required:
            if not known(r.get(key)):
                fail("missing_identity",key)
        if r.get("sample_attribution_status") in ("ambiguous","unresolved","inferred","conflicting"):
            fail("ambiguous_candidates","sample_attribution_status")
        if r.get("scope")!="sample" or r.get("attribution")!="explicit":
            fail("ambiguous_scope","attribution")
        for field in ("sample","test","condition"):
            options = r.get("candidate_"+field+"_ids")
            if options and set(options)!={r.get(field+"_id")}:
                fail("ambiguous_candidates",field+"_id")
        for entity in ("sample","test","condition","material"):
            linked = r.get(entity)
            if isinstance(linked,dict):
                if linked.get(entity+"_id")!=r.get(entity+"_id") or linked.get("paper_id")!=r.get("paper_id"):
                    fail("foreign_entity",entity)
                for k in IDENTITY:
                    if k in linked and linked[k]!=r.get(k):
                        fail("inconsistent_link",k)
        if (r.get("conflicts") or r.get("conflict_group") or r.get("blocking_missing_fields")
                or r.get("status") in ("conflicting_source_assertion","AMBIGUOUS","UNRESOLVED","CONFLICTING")):
            fail("unresolved_assertion","conflicts")
        if (r.get("quantitative_use") in ("WITHHELD","RESTRICTED","BLOCKED")
                or r.get("restriction") or r.get("restrictions") or r.get("isolated_assertions")):
            fail("existing_restriction","quantitative_use")
        if operation=="normalize":
            if kind!="DIRECT_REPORT" or r.get("review_status") in ("UNREVIEWED","REVIEW_REQUIRED"):
                fail("unreviewed_origin","evidence_kind")
            if r.get("missingness"):
                fail("missing_composition","missingness")
            if target_unit not in (None,"%"):
                fail("unsupported_conversion","target_unit")
            composition(r,fail)
        if not numeric:
            continue
        # Every recorded gap still vetoes numeric use. Classify it by field.
        gaps = r.get("missingness") or []
        if not isinstance(gaps, list) or not all(isinstance(k, str) for k in gaps):
            gaps = ["missingness"]  # Unclassified legacy input stays restricted.
        remaining = set(gaps)
        for k in ("document_id","document_version","normalization_basis","sample_role"):
            if not known(r.get(k)) or k in remaining:
                fail("missing_context",k)
                remaining.discard(k)
        if not quantitative.number(r.get("value")) or "numeric_value" in remaining:
            fail("missing_or_invalid_value","value")
        remaining.discard("numeric_value")
        if "original_unit" in remaining:
            fail("missing_evidence","original_unit")
            remaining.discard("original_unit")
        if remaining:
            fail("missing_evidence","missingness")
        if r.get("review_status")=="UNREVIEWED":
            fail("unreviewed_source","review_status")
        if kind=="UNRESOLVED" or r.get("review_status")=="REVIEW_REQUIRED" and kind!="MACHINE_CALCULATION":
            fail("unreviewed_origin","evidence_kind")
        if kind=="GRAPHICAL_ESTIMATE" and (operation!="compare" or not r.get("graph_reading")
                or r.get("evidence_kind")!="graph_digitized_estimate"
                or not r.get("precision_description")
                or not r.get("uncertainty_description") or r.get("review_status")!="SOURCE_CHECKED"):
            fail("estimate_limit","precision_description")
        if kind=="MACHINE_CALCULATION" and not (i==0 and operation=="derive"):
            fail("unvalidated_calculation","derivation")
        c = r.get("conditions") or {}
        if not isinstance(c,dict):
            fail("unresolved_conditions","conditions")
            continue
        for k in ("objective","analyte"):
            if not known(c.get(k)):
                fail("reaction_context",k)
        conditions(c,fail)
        metric(r,c,fail)
        q = r.get("quantity_type") or ""
        if kind=="AUTHOR_CALCULATION" and q not in PHOTON:
            fail("unsupported_author_calculation","quantity_type")
        if q.endswith("rate_constant") or q in PHOTON:
            ctx = dict(c,conditions=c,reaction=c.get("objective"),basis=r.get("normalization_basis"))
            a = quantitative.assess(r,ctx)
            assessments.append(a)
            if q.endswith("rate_constant"):
                if kind!="AUTHOR_FIT" or a["unit_check"]!="COMPATIBLE" or a["conflicts"]:
                    fail("kinetic_model_or_unit","order")
                if not known(c.get("signal")) or not known(c.get("fit_interval")):
                    fail("fit_context","signal")
            elif (q!="apparent_quantum_efficiency" or kind!="AUTHOR_CALCULATION"
                  or a.get("photon_balance")!="REVIEW_REQUIRED" or a["conflicts"]):
                fail("photon_balance_unverified","photon_basis")
        if i:
            for key in ("paper_id","sample_id","sample_role","material_id","assay_id",
                        "document_id","document_version","normalization_basis","conditions"):
                if r.get(key)!=primary.get(key):
                    fail("context_mismatch",key)
            if operation=="derive":
                for key in ("condition_id","physical_run_id","measurement_basis"):
                    if r.get(key)!=primary.get(key):
                        fail("operand_context",key)
                if len(inputs)==1 and any(r.get(k)!=primary.get(k) for k in ("time","time_min","cycle")):
                    fail("operand_context","time")
            else:
                for key in ("quantity_type","original_unit","time","cycle","endpoint_metric",
                            "measurement_basis","uncertainty_type","time_min","reference_id"):
                    if r.get(key)!=primary.get(key):
                        fail("incompatible_measurements",key)
                if kind!=origins[0]:
                    fail("origin_mismatch","value_origin")
                if ((r.get("uncertainty") or {}) and not isinstance(r["uncertainty"],dict)
                        or (primary.get("uncertainty") or {}) and not isinstance(primary["uncertainty"],dict)
                        or (r.get("uncertainty") or {}).get("type")!=(primary.get("uncertainty") or {}).get("type")):
                    fail("uncertainty_mismatch","uncertainty")
        if operation=="aggregate":
            if not known(r.get("observation_key")):
                fail("missing_observation_key","observation_key")
            if (r.get("independent_replicate") is not True or r.get("not_independent_replicate")
                    or not known(r.get("physical_run_id")) or not known(r.get("independence_evidence"))):
                fail("independence_unverified","physical_run_id")
            if r.get("uncertainty") or kind!="DIRECT_REPORT":
                fail("summary_pooling_unsupported","uncertainty")

    if numeric:
        for field in ["measurement_id"] + (["physical_run_id"] if operation=="aggregate" else []):
            if len({r.get(field) for r in rows})!=len(rows):
                reject(0,"duplicate_identity",field)
        if operation in ("compare","aggregate"):
            for i,r in enumerate(rows):
                if any(r.get("observation_key") and r["observation_key"]==p.get("observation_key")
                       for p in rows[:i]):
                    reject(i,"repeated_observation","observation_key")
            if assessments and origins[0]=="AUTHOR_FIT" and any(
                    not quantitative.comparable_fits(assessments[0],x) for x in assessments[1:]):
                reject(0,"unmatched_fit_context","conditions")
    if operation=="derive":
        d = primary.get("derivation")
        if not isinstance(d,dict) or origins[0]!="MACHINE_CALCULATION":
            reject(0,"structured_derivation_required","derivation")
        else:
            ids = [r.get("measurement_id") for r in inputs]
            if ids!=d.get("parent_ids") or primary.get("parent_observation_ids",ids)!=ids:
                reject(0,"operand_identity_or_order","parent_ids")
            if any(k!="DIRECT_REPORT" for k in origins[1:]):
                reject(0,"unsupported_operand_origin","value_origin")
            if len(inputs)==2:
                axis = "cycle" if d.get("formula_id")=="relative_cycling_loss" else "time_min"
                a,b = [x.get(axis) for x in inputs]
                if not (quantitative.number(a) and quantitative.number(b) and 0<=a<b):
                    reject(0,"operand_sequence",axis)
                if axis=="cycle" and (not known(inputs[0].get("endpoint_metric")) or
                        inputs[0].get("endpoint_metric")!=inputs[1].get("endpoint_metric")):
                    reject(0,"cycling_metric","endpoint_metric")
            if not reasons:
                arithmetic = validate_derivation(rows[0],rows[1:])
                result["arithmetic"] = arithmetic
                if arithmetic["status"]!="CONDITIONALLY_VALID":
                    reject(0,"arithmetic_or_parent_mismatch","derivation")
                else:
                    result["reproducibility"]="ARITHMETIC_ONLY"
    if operation=="convert":
        units = HYDROGEN.get((primary.get("quantity_type"),primary.get("normalization_basis")),{})
        if target_unit not in units:
            reject(0,"unsupported_conversion","target_unit")
        elif not reasons:
            factor = Decimal(units[primary["original_unit"]])/Decimal(units[target_unit])
            result["converted"] = dict(value=str(Decimal(str(primary["value"]))*factor),
                                       unit=target_unit, factor=str(factor),
                                       significant_figures=primary.get("significant_figures"),
                                       source_precision=primary.get("precision_description"))
            if primary.get("uncertainty"):
                err = primary["uncertainty"]
                result["converted"]["uncertainty"] = dict(err, unit=target_unit,
                    plus_minus=str(Decimal(str(err["plus_minus"]))*factor))
    if operation=="normalize" and not reasons:
        result["normalized"] = dict(value=str(Decimal(str(primary["value"]))*100),
                                    unit="%",fraction_type=primary["fraction_type"],
                                    basis=primary["composition_basis"],kind=primary["composition_kind"],
                                    denominator=primary["denominator"])
    result["technical_compatibility"] = "RESTRICTED" if reasons else "SUPPORTED"
    return result

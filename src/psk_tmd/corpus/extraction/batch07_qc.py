"""Batch07 proposals. No authority from the Final matrix, no inferred joins."""

from copy import deepcopy


# Logical fields belong to the overlay, not the snapshot schema. Group values
# stay at issue scope, particularly the unassigned four-rate vector.
PROPOSALS = {
    1: ("composition_basis deposition_order sulfur_reagent",
        dict(ratio="Mo/Ba mass", wt_pct="UNKNOWN", deposition="CONFLICTING",
             reagent_assertions=["thiourea","C2H5NS"]),
        "Verify variant masses, deposition direction and sulfur precursor."),
    2: ("catalyst_mass volume concentration spectrum acoustic_power frequency dark_adsorption",
        dict(protocol="SI_UNAVAILABLE", dark_control="NOT_ESTABLISHED", PEC_transfer=False),
        "Supply performance SI or retain unknown conditions."),
    3: ("MO_rate_min_inv", dict(text=.0035, figure_4g=.0036, preference="UNRESOLVED"),
        "Resolve BM20 text versus bar or retain both without pooling."),
    4: ("pollutant_rate_assignment", dict(unassigned_min_inv=[.0914,.0139,.0195,.0259],
                                         assignment="UNRESOLVED"),
        "Require S7f for individual RhB/MB/TCH/CIP assignments."),
    5: ("stirring_current band_route XPS strain",
        dict(current_uA_cm2=[37.8,42.63], settings="UNRESOLVED", mechanism="NOT_ADJUDICATED"),
        "Check Fig.5b/c settings, Ba XPS, strain and transfer interpretation."),
    6: ("SI_characterization SI_performance",dict(SI="UNAVAILABLE", curve_estimation=False),
        "Optional SI verification of AFM, morphology, Cr(VI), cycles, pollutants and BET."),
    7: ("loading_basis feed_mass",dict(STO_g=1,CN_mg_range=[5.26,42.86],
                                      nominal_feed_agreement="CONFLICTING", recalculation=False),
        "Clarify CN denominator and MCNS series trend at fixed Mo feed."),
    8: ("spectrum cutoff uncertainty_type",dict(printed_nm="<420",designation="visible",
                                                methods="SD",caption="SE"),
        "Resolve filter direction and SD versus SE. Do not assign weights."),
    9: ("indole_removal apparent_rate_constant",dict(pooling=False,settings="UNKNOWN"),
        "Clarify CN15 settings before pooling or selecting a series."),
    10: ("oxidant_assistance ROC_reuse",dict(label="Vis/PMS",PMS_recipe="NOT_REPORTED"),
         "Confirm whether PMS was present and at what dose."),
    11: ("phase_identity oxidation_state band_reference mechanism",
         dict(phase="NOMINAL_ONLY",Mo6_assignment="UNVERIFIED",dual_S_equations="CONFLICTING"),
         "Review XRD, Mo6+, band reference and dual S-scheme before interpretation."),
    12: ("RSM_runs graph_values",dict(grain="reported_series",physical_runs="UNKNOWN"),
         "Require RSM table or calibrated figure evidence for individual observations."),
    13: ("scavenger_identity dose",dict(label="IPA",reagent_list="tert-butanol",dose="UNKNOWN"),
         "Confirm identity and dose. No isopropanol substitution."),
    14: ("RhB_removal uncertainty",dict(preference="UNRESOLVED",independent_replicates=False),
         "Resolve abstract versus detailed result and uncertainty definition."),
    15: ("electrode_loading exposed_area BTO_fraction",
         dict(ink_recipe_mg=40,final_loading="UNKNOWN",exposed_area="UNKNOWN",BTO="NOMINAL"),
         "Require deposited mass and active area before normalization."),
    16: ("electrical_regime bias irradiance area electrolyte",
         dict(pooling=False, hydrogen_measurement=False, protocol="INCOMPLETE"),
         "Keep direct-wire PFC separate from biased LSV. Confirm electrical protocol."),
    17: ("scavenger_dose N2_flow cycling_decrease",
         dict(dose="UNKNOWN",N2_flow="UNKNOWN",cycle4_removal_pct=85.19,
              decrease_basis="UNRESOLVED",independent_runs="NOT_ESTABLISHED"),
         "Clarify relative versus percentage-point decrease and trapping conditions."),
    18: ("reference_preparation phase vacancy mechanism",
         dict(pure_MoS2_preparation="NOT_AVAILABLE",carrier_path="NOT_ADJUDICATED"),
         "Review reference synthesis, phase, vacancy and ferroelectric evidence."),
}

# Narrow local text checks. Only the named assertions were checked in the PDF.
TEXT = {
    3: "10.1016/j.jcis.2025.137919 p13 BM20 text 0.0035",
    4: "10.1016/j.jcis.2025.137919 p15 list starts 0.0914, 0.0139",
    9: "10.1016/j.jece.2025.120064 p6 60.4% at 120 min",
    14: "10.1016/j.molstruc.2024.137530 pp1,8,10 abstract 94.23%, results 93.41 ± 2.90%",
    17: "10.1016/j.molstruc.2024.137530 p10 85.19% after four cycles",
}

P1 = {1,2,3,4,7,8,9,10,14,15,17}

# Current-corpus dispositions. No entry confers reuse authority.
RETAIN = "RETAIN_RESTRICTION"
ISOLATE = "ISOLATE_UNRESOLVED_EVIDENCE"
QUALIFY = "ACCEPT_WITH_QUALIFICATION"
CONFIRM = "CONFIRM_EXISTING_EVIDENCE"
FINAL = {
    1: (RETAIN, "Mo/Ba mass ratio only. No product wt%, deposition order or reagent selection."),
    2: (RETAIN, "Withhold quantitative use. No PEC protocol transfer or inferred dark control."),
    3: (ISOLATE, "Keep BM20 text and bar distinct. No selected or pooled rate."),
    4: (ISOLATE, "Keep one unordered rate vector. No pollutant-specific assignments."),
    5: (QUALIFY, "Keep separate current assertions. No pooling, phase or transfer-path conclusion."),
    6: (CONFIRM, "Retain SI citations only. No unseen values or estimates."),
    7: (RETAIN, "Keep nominal labels and feed masses separate. No composition recalculation."),
    8: (RETAIN, "Retain printed cutoff and visible wording. No spectral grouping or SD/SE weighting."),
    9: (ISOLATE, "Retain CN15 series separately. No preferred rate, replicate or pooling."),
    10: (RETAIN, "PMS assistance unknown. No oxidant-free attribution or ROC quantitative reuse."),
    11: (QUALIFY, "Nominal identity only. Preserve conflicting band and phase interpretations."),
    12: (QUALIFY, "Series evidence only. No individual RSM runs or unprinted values."),
    13: (ISOLATE, "Keep IPA and tert-butanol wording. No compound-specific inference or dose."),
    14: (ISOLATE, "Keep abstract and detailed RhB endpoints separate. No preferred value or averaging."),
    15: (RETAIN, "40 mg is ink input only. No final loading, area normalization or measured BTO%."),
    16: (QUALIFY, "Separate biased LSV and direct-wire PFC. No H2 or common protocol inference."),
    17: (RETAIN, "Preserve 85.19% cycle-four endpoint separately. No interpretation of 8.22% loss."),
    18: (QUALIFY, "Preserve missing preparation and author proposals only. No phase or ML assignment."),
}
DOIS = {"PAP-NC01-0003":"10.1016/j.jcis.2025.137919",
        "PAP-NC01-0020":"10.1016/j.jece.2025.120064",
        "PAP-NC01-0021":"10.1016/j.molstruc.2024.137530"}
PRIORITIES = ("P1_BLOCKING_QUANTITATIVE_USE", "P2_NONBLOCKING_SCIENTIFIC_REVIEW",
              "P3_OPTIONAL_ENRICHMENT")

# Supporting assertions are NOT additional targets. In particular 0019 and
# 0111 must not inherit the review hold merely by being cited here.
ANCHORS = {
    3: [(6,6,"MO_apparent_rate_constant",.0035), (19,6,"MO_apparent_rate_constant",.0036)],
    9: [(40,36,"indole_removal",60.4),(41,36,"apparent_rate_constant",.0096),
        (42,44,"indole_removal",70.41),(43,44,"apparent_rate_constant",.0095)],
    14: [(91,90,"RhB_removal",93.41),(105,90,"RhB_removal",94.23)],
    17: [(111,113,"RhB_removal",85.19),(112,113,"RhB_removal_decrease",8.22)],
}


def assertion_sources(n, linked):
    assertions = []
    for i,t,metric,value in ANCHORS.get(n,()):
        m = linked(f"XB07-MEASUREMENT-{i:04}")
        unit = "min−1" if metric.endswith("rate_constant") else "%"
        if ((m["test_id"],m["quantity_type"],m["value"],m["original_unit"]) !=
                (f"XB07-TEST-{t:04}",metric,value,unit) or
                linked(m["test_id"])["sample_id"] != m["sample_id"]):
            raise ValueError(f"Changed Batch07 assertion {i}")
        assertions.append({k:m.get(k) for k in ("measurement_id","test_id","sample_id",
            "provenance_ids","quantity_type","value","original_unit","uncertainty","measurement_basis")})
    return assertions


def proposal(issue, source, linked):
    """Build one non-mutating proposal with the exact listed record perimeter."""
    rid = issue["review_id"]
    n = int(rid.rsplit("-",1)[1])
    fields, group, question = PROPOSALS[n]
    priority = PRIORITIES[0 if n in P1 else 2 if n == 6 else 1]
    ids = issue["affected_record_ids"]
    owner = 3 if n <= 6 else 20 if n <= 13 else 21
    if (rid != f"XB07-REVIEW-{n:04}" or issue["paper_id"] != f"PAP-NC01-{owner:04}"
            or issue["scope"] != "listed_records_only" or issue["paper_wide"] is not False
            or issue["risk_category"] != priority or not ids or len(ids) != len(set(ids))):
        raise ValueError(f"Unexpected Batch07 scope {rid}")
    by_target = {}
    for key in ids:
        record = linked(key)
        if not key.startswith("XB07-") or key not in [record.get(k) for k in (
                "measurement_id","test_id","sample_id","synthesis_id","claim_id","component_id")]:
            raise ValueError(f"Invalid target {key}")
        effect = dict(context_fields=fields.split())
        if n in (9,14) or (n==17 and "measurement_id" in record):
            effect.update({k:record.get(k) for k in ("test_id","quantity_type","value","original_unit",
                                                    "measurement_basis","uncertainty")})
            effect["context_fields"] = [record["quantity_type"],"measurement_basis","uncertainty"]
            effect["pooling"] = False
            if n==17:
                effect["meaning"] = "decrease, not fourth-cycle removal"
        if n==16:
            effect["regime"] = {"illuminated linear sweep voltammetry":"BIASED_LSV",
                                "PFC electrical output":"DIRECT_WIRE_PFC"}[record["application"]]
        if n==4:
            effect["rate_assignment"] = "UNRESOLVED"
        if n==5:
            effect["context_fields"] = (["band_route","XPS","strain"] if "claim_id" in record
                                        else ["stirring_current"])
        if n==17 and "test_id" in record and "measurement_id" not in record:
            effect["context_fields"] = (["cycling_decrease"] if key.endswith("0113") else
                                        ["scavenger_dose","N2_flow"])
        if n==18:
            effect["context_fields"] = (["phase","vacancy","mechanism"] if "claim_id" in record
                                        else ["reference_preparation"])
        by_target[key] = effect
    evidence = [linked(k) for k in issue["provenance_ids"]]
    if not evidence or any(p.get("provenance_id") != k for p,k in zip(evidence,issue["provenance_ids"])):
        raise ValueError(f"Missing evidence {rid}")
    return deepcopy(dict(issue=rid, paper=issue["paper_id"], source=source,
        scope=issue["scope"], priority=priority, question=issue["issue"],
        recommended_action=issue["recommended_action"], evidence=evidence,
        supporting_assertions=assertion_sources(n,linked),
        local_text_check=TEXT.get(n,"NOT_PERFORMED"), fields=fields.split(),
        proposed_context=group, target_effects=by_target, remaining_question=question,
        blocks_quantitative_use=n in P1, authority="OUTSIDE_FINAL_MATRIX",
        status="PROVISIONAL"))

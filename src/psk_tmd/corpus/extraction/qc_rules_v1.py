"""Reviewed-scope adapters for the pinned Final matrix only. No NLP inference."""

AMBIGUOUS = {45, 46, 48, 62}
UNRESOLVED = set(range(93, 99)) | set(range(105, 118))
DEPENDENCIES = {63: 62, 78: 46}
EARLIER = {
    "XP16-MEASUREMENTS-0018": "PAP-NC01-0009",
    "XP17-MEASUREMENTS-0033": "PAP-NC01-0017",
    "XP17-MEASUREMENTS-0035": "PAP-NC01-0017",
}

# A decision may have several independent constraints. P/Q remain authoritative.
GROUPS = {
    "nominal_or_conditional_basis": {1, 14, 19, 21, 28, 29, 40, 51, 61, 82, 84, 88, 108, 130},
    "source_conflict": {3, 4, 5, 6, 8, 9, 10, 11, 23, 30, 31, 33, 34, 93, 96, 97, 105, 106},
    "figure_estimate": {11, 20, 90, 99},
    "attribution": {7, 9, 10, 13, 26, 63, 78, 80, 88, 89, 100, 101, 102, 103, 130} | AMBIGUOUS,
    "missing_or_unverified_context": {2, 5, 12, 25, 33, 43, 49, 54, 57, 64, 71, 73, 75, 76, 79, 86, 90, 99, 109},
    "derivation_review": {1, 14, 16, 18, 19, 24, 28, 34, 61, 70, 108},
    "mechanism_no_ml_transfer": {27, 42, 44, 46, 50, 53, 56, 59, 65, 67, 78, 85, 87, 107, 114, 130},
    "scoped_enrichment": set(range(118, 131)),
    "withholding": {4, 25, 34, 86},
}
QUALIFICATIONS = {
    13: "Duplicate K14 assertion retained once per effective target.",
    25: "SI unavailable. No composition fraction from label suffix.",
    88: "Read with later Case130. Preserve distinct sample identities.",
    90: "Later Q source verification qualifies older P pending wording.",
    111: "Finalization qualified by update request. CASES 110-111 - FINAL row 40.",
    130: "Later nominal interpretation for Case88. Preserve alternative basis and mixture.",
}
RELATED = {**DEPENDENCIES, 88: 130, 130: 88, 91: 90, 92: 90}
SUPPORT = {30: "CASES 29-30 - DECISIONS!A3:D3", 34: "CASES 33-34 - EVIDENCE!A9:D9"}

# Decision-level constraints only. These have no record owner or application path.
UNBOUND = {
    45: "Synthesis objection resolved within rationale only",
    46: "Reviewed staggered alignment, no carrier-path proof",
    48: "Invalid issue premise rejected, no record deletion",
    62: "Preserve GC, Pt, headspace and SI limits",
    63: "Cross-reference 62, keep water and TC arms distinct",
    78: "Duplicate alignment review closed by 46, no second application",
    93: "Separate inferred EE2 endpoints, approximate figure and recycling",
    94: "Nominal composition only, ambiguous morphology generalized",
    95: "Experimental visible conditions preferred, EE2 concentration unknown",
    96: "0.024 preferred over 0.0024 min^-1, no replicate or averaging",
    97: "Table 1 BET and N2 selected, no TGA composition inference",
    98: "Reuse 93 without duplication or statistical weights",
    105: "10 mg selected over 25 mg, no vessel-derived liquid volume",
    106: "80 mL selected over 100 mL, Case99 fractions theoretical",
    107: "3.13 eV preferred over 313, inferred Type-I only",
    108: "Mo/Nb series theoretical only, no unconfirmed cubic variants",
    109: "Main-text claims only, no unseen SI data",
    110: "Keep kinetic regimes separate, combined 0.16979 min^-1 selected",
    111: "Text endpoints preferred, finalization inferred from update request",
    112: "TEOA selected, degradation distinct from inhibition",
    113: "No catalytic ultrasound transfer to PEC",
    114: "Retain reported and derived VB separately, Type-I researcher inference",
    115: "54.74 preferred over 54.96 microA/cm2, no run independence",
    116: "100 to 100000 Hz, 10 mV AC/DC role unresolved",
    117: "Partial surface oxidation only, no third semiconductor or mass assignment",
}


def semantics(case):
    return [name for name, ids in GROUPS.items() if case in ids] or ["scoped_adjudication"]


def pending_reason(case):
    if case in AMBIGUOUS:
        return "Conflicting paper attribution. Require researcher target confirmation."
    if case in DEPENDENCIES:
        return f"Dependent Case{DEPENDENCIES[case]} has ambiguous attribution."
    if case in UNRESOLVED:
        return "K has no resolved record target. Preserve P/Q without binding a field."
    return "Exact attribution required before application."


# Explicit membership guards for each implemented operation, independent of K order.
def ids(prefix, *numbers):
    return {f"{prefix}-{i:04}" for i in numbers}


SCOPES = {
    2: ids("XB06-TEST", 10, 11, 12, 13, 14, 17),
    4: ids("XB03-TEST", 38, 39),
    6: ids("XB01-TEST", 23),
    8: ids("XB05-TEST", 1, 3),
    10: ids("XB04-TEST", 14, 15, 16),
    11: ids("XB02-TEST", 30),
    13: ids("XB06-MEASUREMENT", 22, 25),
    15: {"XB02-MEASUREMENT-0019", "XB02-TEST-0035"},
    17: {"XB02-MEASUREMENT-0034", "XB02-TEST-0054"},
    22: {"XB01-MEASUREMENT-0012", "XB01-TEST-0029"},
    23: ids("XB01-MEASUREMENT", 16, 20),
    25: ids("XB04-SAMPLE", 20, 21, 22),
    29: ids("XB05-TEST", *range(40, 47)),
    30: ids("XB05-TEST", 44),
    34: ids("XB06-MEASUREMENT", 75, 76),
    35: ids("XB06-MEASUREMENT", *range(77, 86)),
    37: {"XB01-MEASUREMENT-0044", "XB01-TEST-0095", "XB01-CONDITION-0095"},
    39: ids("XB03-SAMPLE", 2),
    57: ids("XB06-TEST", *range(18, 27)),
    86: ids("XB05-TEST", *range(74, 80)),
    88: ids("XB05-SAMPLE", 18, 20),
    90: ids("XP16-TESTS", 34),
    91: ids("XP16-TESTS", 35),
    92: ids("XP16-TESTS", 36),
    100: ids("XP16-TESTS", 20),
    130: ids("XB05-TEST", 75, 79, 85),
}


def plan(case, targets, linked):
    """Return staged edits. linked() checks owner and snapshot on each extra hop."""
    if set(targets) != SCOPES[case]:
        raise ValueError("Unexpected target set for adapter")
    edits = []

    def annotate(field, value):
        for key in targets:
            edits.append((key, field, value))

    if case == 2:
        annotate("acoustic_energy_normalization", "RESTRICTED_UNKNOWN_SETTINGS")
    elif case == 4:
        annotate("cycle_2_3_numeric_retention", "WITHHELD_CONFLICT")
    elif case == 6:
        annotate("six_cycle_MB_claim", "approximately 75%, reported with error-bar qualification")
    elif case == 8:
        for test, preferred, alternate, rates in [
            ("XB05-TEST-0001", 7, 1, (202.14, 200.14)),
            ("XB05-TEST-0003", 8, 6, (17.16, 17.76)),
        ]:
            for i, value in zip((preferred, alternate), rates):
                key = f"XB05-MEASUREMENT-{i:04}"
                m = linked(key)
                if (m["test_id"], m["sample_id"], m["quantity_type"], m["value"]) != (
                    test, targets[test]["sample_id"], "H2_evolution_rate", value
                ):
                    raise ValueError("Reference rate or test attribution changed")
                edits.append((key, "reported_rate_preference",
                              "preferred_results" if i == preferred else "retain_discrepant_no_pooling"))
    elif case == 10:
        annotate("figure_6c_curated_catalyst", "CdS@Ba5Nb4O15/MoS2")
    elif case == 11:
        annotate("figure_11_MB_removal", dict(
            origin="FIGURE_EXTRACTED", time_min=20, cycles=[1, 2, 3, 4, 5],
            approximate_percent=[100, 100, 98, 86, 83], precision_pp="~1-2",
            conflict="Retain text claim of 9% decrease separately"))
    elif case == 13:
        for key, value, figure in [("XB06-MEASUREMENT-0022", 88.6, "5b"),
                                   ("XB06-MEASUREMENT-0025", 90.6, "7a")]:
            m = targets[key]
            if (m["quantity_type"], m["value"], m["original_unit"]) != ("MB_removal", value, "%"):
                raise ValueError("MB metric, unit or value changed")
            edits.append((key, "distinct_test_group", figure))
    elif case in (15, 17):
        key, test, value, figure = {
            15: ("XB02-MEASUREMENT-0019", "XB02-TEST-0035", 61, "7e ARS"),
            17: ("XB02-MEASUREMENT-0034", "XB02-TEST-0054", 82, "7f RhB"),
        }[case]
        m = targets[key]
        if (m["test_id"], m["value"], m["original_unit"], m["quantity_type"]) != (
                test, value, "%", "dye_degradation_efficiency"):
            raise ValueError("Figure selection no longer matches the dye test")
        edits.append((key, "selected_report", figure + " printed label, retain conflict"))
    elif case in (22, 23):
        rates = {12: (0.0061, "conclusion only")} if case == 22 else {
            16: (0.016, "Fig. 5b pH series"), 20: (0.012, "Fig. 6a dosage series")}
        for i, (value, basis) in rates.items():
            key = f"XB01-MEASUREMENT-{i:04}"
            m = targets[key]
            if (m["quantity_type"], m["original_unit"], m["value"]) != (
                    "apparent_rate_constant", "min^-1", value):
                raise ValueError("RhB rate context changed")
            edits.append((key, "reported_fit_scope", basis + ", no pooling or imputation"))
    elif case == 25:
        annotate("fraction_from_suffix", "WITHHELD_MISSING_SI")
    elif case == 29:
        annotate("H2_rate_basis", "per gram composite membrane including PVDF (researcher assumption)")
    elif case == 30:
        test = targets["XB05-TEST-0044"]
        condition = test["condition_id"]
        if (condition != "XB05-CONDITION-0044" or test["application"] != "sacrificial H2 ultrasound"
                or linked(condition)["duration"] != "Figure6d180min;proseUS4hconflict"):
            raise ValueError("Ultrasound duration context changed")
        edits.append((condition, "duration", {"value": 180, "unit": "min"}))
    elif case == 34:
        k, fit = "XB06-MEASUREMENT-0075", "XB06-MEASUREMENT-0076"
        for key, metric, unit in [(k, "apparent_rate_constant", "min−1"), (fit, "fit_R2", "dimensionless")]:
            m = targets[key]
            if (m["test_id"], m["quantity_type"], m["original_unit"], m["value"]) != (
                    "XB06-TEST-0067", metric, unit, 0.712):
                raise ValueError("Effluent fit context changed")
        edits.extend([(k, "value", None), (k, "rate_status", "WITHHELD_UNKNOWN"),
                      (fit, "fit_interpretation", "R2_ONLY")])
    elif case == 35:
        for i, value, source in [(84, 2053, "Table 4 p11"), (85, 2059, "prose p10")]:
            key = f"XB06-MEASUREMENT-{i:04}"
            m = targets[key]
            if (m["quantity_type"], m["value"], m["original_unit"], m["test_id"]) != (
                    "TOC_concentration", value, "ppm", "XB06-TEST-0071"):
                raise ValueError("TOC assertion changed")
            edits.append((key, "unresolved_final_TOC", source + ", no pooling"))
    elif case == 37:
        edits.append(("XB01-MEASUREMENT-0044", "H2_reuse",
                      "WITHHELD: experimental vs Faraday attribution unresolved"))
    elif case == 39:
        annotate("figure_6_scope", "characterization only, no inferred pure MoS2 degradation series")
    elif case == 57:
        annotate("sampling_allocation", "UNKNOWN: neither sequential bias nor independent runs established")
    elif case == 86:
        annotate("verified_visible_only_subset", "EXCLUDED_SPECTRUM_UNKNOWN")
    elif case == 88:
        annotate("identity_constraint", "distinct physical mixture and sonicated composite")
    elif case in (90, 91, 92):
        key = next(iter(targets))
        additive_id, name, value = {
            90: ("XP16-TEST_ADDITIVES-0084", "t-BuOH", 89),
            91: ("XP16-TEST_ADDITIVES-0087", "BQ (1,4-benzoquinone)", 31),
            92: ("XP16-TEST_ADDITIVES-0090", "TEOA", 53),
        }[case]
        additive = linked(additive_id)
        if additive["test_id"] != key or additive["name"] != name:
            raise ValueError("Scavenger attribution changed")
        annotate("figure_6d_scavenger", dict(
            origin="FIGURE_EXTRACTED", approximate_degradation_percent=value,
            additive_id=additive_id, additive=name, evidence_case=90,
            concentrations="NOT_REPORTED", interpretation="not species contributions"))
    elif case == 100:
        annotate("pH_6_8_replicate", "DO_NOT_DOUBLE_COUNT_PENDING_CANONICAL_LINK")
    elif case == 130:
        key = "XB05-TEST-0085"
        if targets[key]["sample_id"] != "XB05-SAMPLE-0018":
            raise ValueError("Cycling sample changed")
        edits.append((key, "composition_interpretation",
                      "Case88 follow-up: nominal total-mass interpretation, retain alternative basis"))
    return edits

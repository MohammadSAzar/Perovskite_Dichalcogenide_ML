"""Pinned Final QC regression oracles. No source writes."""
from collections import Counter
from copy import deepcopy
from pathlib import Path

import pytest

from psk_tmd.corpus.extraction import qc_overlay as qc


@pytest.fixture(scope="module")
def overlay():
    return qc.build_overlay(Path(__file__).resolve().parents[3])


@pytest.fixture(scope="module")
def decisions(overlay):
    return {d["case"]: d for d in overlay.report()["active"]}


def test_final_accounting(overlay):
    report = overlay.report()
    print({k:report[k] for k in ("active_count","active_papers","removed_count","outside_count",
                                "outcomes","linkage","restriction_counts","affected_records",
                                "edits","follow_up","follow_up_by_outcome","evidence_rows","scoped_effects")})
    assert len(report["active"]) == sum(report["outcomes"].values()) == 129
    assert {d["case"] for d in report["active"]} == set(range(1,131)) - {47}
    assert len({d["cells"]["A"] for d in report["active"]}) == 21
    assert report["linkage"] == {"EXACT_LINK":106, "AMBIGUOUS_LINK":4, "UNRESOLVED_LINK":19}
    assert [(x["case"],x["issue"]) for x in report["removed"]] == [(47,"XB01-REVIEW-0006")]
    assert len(report["batch07"]) == 18
    assert {x["paper"] for x in report["batch07"]} == {
        "PAP-NC01-0003","PAP-NC01-0020","PAP-NC01-0021"}
    assert all(x["outcome"] == "OUTSIDE_AUTHORITY" for x in report["batch07"])
    assert len({x["issue"] for x in report["batch07"] + report["removed"]} |
               {x["cells"]["B"] for x in report["active"]}) == 148


def test_pq_over_historical_status(decisions):
    d = decisions[90]
    assert d["cells"]["P"] == "researcher_approved_with_source_verification_pending"
    assert d["cells"]["Q"].startswith("Source verified:")
    assert d["changes"][0]["after"]["approximate_degradation_percent"] == 89
    assert decisions[91]["changes"][0]["after"]["approximate_degradation_percent"] == 31
    assert decisions[92]["changes"][0]["after"]["approximate_degradation_percent"] == 53
    assert d["changes"][0]["after"]["concentrations"] == "NOT_REPORTED"
    assert decisions[30]["cells"]["P"] == "resolved_with_evidence"
    assert decisions[30]["authority"] == "'REVIEW MATRIX'!P31:Q31"
    assert "180 min" in decisions[30]["cells"]["Q"]
    assert decisions[30]["outcome"] == "APPLIED"


def test_duration_immutable_idempotent(overlay):
    key = "XB05-CONDITION-0044"
    a = overlay.effective("PAP-NC01-0019", key)
    assert a["original"]["duration"] == "Figure6d180min;proseUS4hconflict"
    assert a["effective"]["duration"] == {"value":180,"unit":"min"}
    assert a["trace"][0]["case"] == 30
    assert len(a["trace"]) == 1
    assert a == overlay.effective("PAP-NC01-0019", key)
    a["effective"]["duration"]["value"] = 0
    a["original"].clear()
    b = overlay.effective("PAP-NC01-0019", key)
    assert b["effective"]["duration"]["value"] == 180
    assert "4hconflict" in b["original"]["duration"]


def test_effluent_k_is_unknown_and_r2_preserved(overlay):
    k, fit = [overlay.effective("PAP-NC01-0024", "XB06-MEASUREMENT-"+n) for n in ("0075","0076")]
    assert k["original"]["value"] == 0.712
    assert k["effective"]["value"] is None
    assert k["quantitative_use"] == "WITHHELD"
    assert fit["effective"]["value"] == 0.712
    assert fit["effective"]["quantity_type"] == "fit_R2"
    assert fit["effective"]["original_unit"] == "dimensionless"
    assert fit["effective"]["fit_interpretation"] == "R2_ONLY"


def test_reference_rates_remain_separate(overlay):
    for suffix, value, preference in [
        ("0001",200.14,"retain_discrepant_no_pooling"), ("0007",202.14,"preferred_results"),
        ("0006",17.76,"retain_discrepant_no_pooling"), ("0008",17.16,"preferred_results")
    ]:
        v = overlay.effective("PAP-NC01-0006", "XB05-MEASUREMENT-"+suffix)
        assert v["effective"]["reported_rate_preference"] == preference
        assert v["original"]["value"] == v["effective"]["value"] == value
        assert v["quantitative_use"] == "NO_RELEASE_GRANTED"


def test_duplicate_target_missing_si_and_chronology(decisions):
    assert decisions[13]["cells"]["K"].count("XB06-MEASUREMENT-0022") == 2
    assert [x["after"] for x in decisions[13]["changes"]] == ["5b","7a"]
    assert decisions[25]["outcome"] == "RESTRICTED"
    assert {x["after"] for x in decisions[25]["changes"]} == {"WITHHELD_MISSING_SI"}
    assert decisions[88]["related_case"] == 130 and decisions[130]["related_case"] == 88
    assert "alternative basis" in decisions[130]["changes"][0]["after"]
    assert "Finalization" in decisions[111]["qualification"]


def test_attribution_and_mechanism_boundaries(decisions):
    for case in [45,46,48,62,63,78,*range(93,99),*range(105,118)]:
        assert decisions[case]["outcome"] == "ISOLATED"
        assert not decisions[case]["changes"]
    assert decisions[63]["related_case"] == 62
    assert decisions[78]["related_case"] == 46
    assert not decisions[50]["changes"] and not decisions[65]["changes"]
    for d in decisions.values():
        assert d["reason"]
        for edit in d["changes"]:
            assert edit["field"] not in {
                "ChargeTransferClass","reviewed_mechanism_label","author_mechanism_claim",
                "confidence","final_training_eligibility","quantitative_reuse_assessment"}
            if edit["existed"]:
                assert (d["case"],edit["field"]) in {(30,"duration"),(34,"value")}


def test_task30_holds(overlay):
    holds = overlay.report()["restrictions"]
    assert Counter(x["origin"] for x in holds.values()) == {
        "author_kinetic_fit":38,"author_AQE":6,"earlier_withheld":3}
    assert {key for key,v in holds.items() if v["origin"]=="earlier_withheld"} == {
        "XP16-MEASUREMENTS-0018","XP17-MEASUREMENTS-0033","XP17-MEASUREMENTS-0035"}
    assert Counter(x["paper"][-4:] for x in holds.values() if x["origin"]!="earlier_withheld") == {
        "0016":18,"0014":10,"0004":6,"0015":6,"0012":3,"0005":1}
    for key,hold in holds.items():
        view = overlay.effective(hold["paper"],key)
        assert view["quantitative_use"] == "WITHHELD" and not view["ml_release"]


def test_foreign_target(overlay):
    with pytest.raises(ValueError, match="Foreign paper"):
        overlay.effective("PAP-NC01-0001","XB05-CONDITION-0044")


@pytest.mark.parametrize("defect", ["foreign","missing","changed","wrong_snapshot"])
def test_failed_join_is_atomic(defect):
    key = "XB05-TEST-0044"
    pid = "PAP-NC01-0019"
    d = dict(case=30, linkage="EXACT_LINK", snapshot_targets=[key],
             cells=dict(A=pid,B="XB05-REVIEW-0007",C="batch05",K=key,M=None))
    record = dict(paper=pid,snapshot="batch05",source="fixture",
                  original=dict(condition_id="XB05-CONDITION-0044",application="sacrificial H2 ultrasound"))
    cond = dict(paper=pid,snapshot="batch05",source="fixture",original={"duration":"changed"})
    records = {key:record,"XB05-CONDITION-0044":cond}
    if defect == "foreign":
        cond["paper"] = "PAP-NC01-0020"
    elif defect == "missing":
        del records["XB05-CONDITION-0044"]
    elif defect == "wrong_snapshot":
        cond["snapshot"] = "pilot"
    before = deepcopy(records)
    result = qc.Overlay(records,{30:d},{},[],[]).report()["active"][0]
    assert result["outcome"] == "ISOLATED" and result["changes"] == []
    assert records == before


def test_reject_other_workbook(tmp_path):
    fake = tmp_path / "fake.xlsx"
    fake.write_bytes(b"not the approved matrix")
    with pytest.raises(ValueError, match="identity"):
        qc.workbook(fake)


def test_deterministic_accounting(overlay):
    initial = overlay.report()
    copy = overlay.report()
    copy["active"][0]["cells"].clear()
    assert initial == overlay.report()


def test_conditional_and_restricted_views(overlay):
    a = overlay.effective("PAP-NC01-0019", "XB05-TEST-0044")
    assert "including PVDF" in a["effective"]["H2_rate_basis"]
    assert "assumption" in a["trace"][0]["rationale"]
    b = overlay.effective("PAP-NC01-0025", "XB01-MEASUREMENT-0044")
    assert b["original"]["value"] == b["effective"]["value"] == 61
    assert b["quantitative_use"] == "WITHHELD"
    assert "Faraday" in b["effective"]["H2_reuse"]


def test_repeated_build_same_result(overlay):
    assert qc.build_overlay(Path(__file__).resolve().parents[3]).report() == overlay.report()


def test_follow_up_is_exact_union(overlay, decisions):
    report = overlay.report()
    isolated = {45,46,48,62,63,78,*range(93,99),*range(105,118)}
    partial = {5,31,34,36,40,60,99}
    assert report["follow_up_by_outcome"] == {
        "ISOLATED":sorted(isolated), "PARTIAL":sorted(partial), "FOLLOW_UP":[]}
    assert report["follow_up"] == sorted(isolated | partial)
    for n in isolated:
        assert not decisions[n]["scope_effect"]
        assert decisions[n]["unbound_disposition"]["scope"] == "DECISION_ONLY"
        with pytest.raises(ValueError):
            overlay.reviewed_scope(decisions[n]["cells"]["A"],n)
    for n,d in decisions.items():
        if n not in isolated:
            assert d["changes"] or d["scope_effect"]


def test_nominal_composite_and_control(overlay):
    def fields(n):
        return overlay.effective("PAP-NC01-0019",f"XB05-SAMPLE-{n:04}")["qc_fields"]
    assert fields(9)["nominal_composition"]["wt_pct"]["MoSe2"] == 19.427953
    assert fields(13)["nominal_composition"]["wt_pct"]["PVDF"] == 89.285714
    assert "nominal_composition" not in fields(12)
    cmp = overlay.effective("PAP-NC01-0002","XB06-SAMPLE-0007")
    assert cmp["qc_fields"]["nominal_composition"]["wt_pct"]["g-C3N4"] == 66.67
    assert cmp["original"]["author_sample_label"] == "50% CMP"
    assert "nominal_composition" not in cmp["effective"]


def test_nominal_basis_chronology_and_harmonization(overlay):
    def view(key):
        return overlay.effective("PAP-NC01-0029","XB05-"+key)
    assert "nominal_composition" not in view("SAMPLE-0020")["qc_fields"]
    assert "composition_interpretation" not in view("TEST-0079")["effective"]
    sample = view("SAMPLE-0018")["qc_fields"]
    assert sample["nominal_composition"]["wt_pct"]["BiFeO3"] == 50
    assert sample["alternative_relative_to_TMD_pct"]["BiFeO3"] == pytest.approx(100/3)
    v = view("MEASUREMENT-0063")
    assert v["original"]["time"]["value"] == 200
    assert v["qc_fields"]["harmonized_time"] == {"value":210,"unit":"min"}
    assert v["original"]["value"] == 88.69
    assert next(t for t in v["trace"] if t["field"]=="harmonized_time")["before"] == v["original"]["time"]


def test_conditional_reductions_and_dye_fits(overlay, decisions):
    for suffix,pct in [(31,88.45),(44,82.93)]:
        v = overlay.effective("PAP-NC01-0014",f"XB02-MEASUREMENT-{suffix:04}")
        assert v["qc_fields"]["conditional_TOC_reduction"]["percent"] == pytest.approx(pct,abs=.005)
    for suffix,final in [(84,2053),(85,2059)]:
        v = overlay.effective("PAP-NC01-0024",f"XB06-MEASUREMENT-{suffix:04}")
        r = v["qc_fields"]["conditional_TOC_reduction"]
        assert r["operands"] == [2593,final] and r["reuse"] == "WITHHELD"
        assert r["percent"] == pytest.approx(100*(2593-final)/2593)
    assert len([x for x in decisions[36]["changes"] if x["field"]=="author_fit_context"]) == 15
    fit = overlay.effective("PAP-NC01-0024","XB06-MEASUREMENT-0052")
    assert fit["effective"]["value"] == .072 and fit["quantitative_use"]=="WITHHELD"
    assert fit["qc_fields"]["author_fit_context"]["R2"] == .9207
    assert [x["after"]["percent"] for x in decisions[24]["changes"]] == [20,44,51,61,74]


def test_enrichment_grain_and_formula_provenance(overlay):
    counts = overlay.report()["evidence_rows"]
    assert set(counts) == set(range(118,131))
    assert sum(counts.values()) == 2970
    scoped = overlay.reviewed_scope("PAP-NC01-0027",118)
    rows = scoped["effects"]["assertions"]
    assert len({(x["sheet"],x["row"]) for x in rows}) == len(rows)
    sm2 = next(x for x in rows if x["sheet"]=="QC118 H2 rates" and x["row"]==4)
    assert sm2["fields"]["H2_mmol_h"] == 5.31
    assert sm2["fields"]["H2_mmol_g_h"] == pytest.approx(26.55)
    assert sm2["derived_formulas"]["H2_mmol_g_h"] == "=E4/G4"
    assert all(x["independent_run"]=="NOT_ESTABLISHED" for x in rows)
    rows = overlay.reviewed_scope("PAP-NC01-0005",121)["effects"]["assertions"]
    fit = next(x["fields"] for x in rows if x["sheet"]=="QC121 kinetics" and x["row"]==5)
    assert fit["author_fit_min_inv"] == .0162
    assert fit["endpoint_k_min_inv"] == pytest.approx(.0178,abs=.0001)
    assert fit["author_fit_min_inv"] != fit["endpoint_k_min_inv"]


def test_mechanism_review_cannot_write_class(overlay):
    view = overlay.reviewed_scope("PAP-NC01-0006",50)
    assert view["effects"]["mechanism_review"]["interpretation"]=="DIRECT_Z_SCHEME"
    assert not view["changes"] and not view["ml_release"]
    claim = overlay.effective("PAP-NC01-0006","XB05-CLAIM-0001")
    assert 50 in claim["review_contexts"] and claim["effective"]==claim["original"]
    view["effects"].clear()
    assert overlay.reviewed_scope("PAP-NC01-0006",50)["effects"]
    with pytest.raises(ValueError,match="Foreign"):
        overlay.reviewed_scope("PAP-NC01-0005",50)


def test_separate_series_and_quantitative_exclusions(overlay):
    mixture = overlay.effective("PAP-NC01-0018","XB04-MEASUREMENT-0007")
    assert mixture["quantitative_use"]=="WITHHELD" and mixture["original"]["value"]==83.9
    for i,basis in [(10,"cumulative"),(11,"cumulative"),(12,"hourly")]:
        v = overlay.effective("PAP-NC01-0018",f"XB04-MEASUREMENT-{i:04}")
        assert v["qc_fields"]["H2_report"]["basis"] == basis
    for i,expected in [(21,63.14),(22,73.42),(23,48.35)]:
        v = overlay.effective("PAP-NC01-0011",f"XP16-TESTS-{i:04}")
        field = v["qc_fields"]["scavenger_removal"]
        assert field["removal_pct"]==expected and field["dose"]=="NOT_REPORTED"
        assert field["derived_loss_pp"] == pytest.approx(96.88-expected)


def test_reject_invalid_derived_parents_and_foreign_evidence():
    first = dict(sample_id="A",test_id="X",quantity_type="reported_TOC_percent",value=96,original_unit="%")
    parents = {"XB02-MEASUREMENT-0030":first,
               "XB02-MEASUREMENT-0031":dict(first,test_id="Y",value=11.09)}
    with pytest.raises(ValueError,match="parent"):
        qc.effects.record_edits(16, parents, parents.__getitem__)
    with pytest.raises(ValueError,match="foreign"):
        qc.effects.scope_effect(118,"PAP-NC01-0027",[{"fields":{"paper":"PAP-NC01-0018"}}])


def test_experimental_context_separation(overlay):
    def fields(paper,key):
        return overlay.effective(f"PAP-NC01-{paper:04}",key)["qc_fields"]
    assert fields(4,"XB03-TEST-0040")=={"photocurrent_bias":"NOT_REPORTED"}
    assert fields(4,"XB03-TEST-0043")["LSV_electrolyte"] == {
        "solute":"Na2SO4","preferred_M":.2,"prose_M":.1,"confirmed":False,"Pt_role":"counter electrode"}
    assert fields(25,"XB01-TEST-0082")["shared_protocol"]["parameters"]["PEC_Xe_W"]==150
    for i in range(45,51):
        assay = fields(25,f"XB01-MEASUREMENT-{i:04}")["RhB_assay"]
        assert assay["Xe_W"]==300 and assay["calculated_g_L"]==.4
        assert assay["C0"]=="after dark equilibrium"
    assert fields(14,"XB02-CHARACTERIZATION-0005")["selected_Fig2_panels"]["e"]=="Mo 3d"
    assert fields(24,"XB06-TEST-0073")["trapping_arm"]["dose_mM"]==2


def test_calibrated_source_points_stay_scoped(overlay):
    evidence = overlay.reviewed_scope("PAP-NC01-0002",119)["effects"]["assertions"]
    point = next(x for x in evidence if x["sheet"]=="QC119 NH4 timepoints" and x["row"]==4)
    assert point["fields"]["approximate_umol_L"]==15
    assert point["fields"]["global_h"]==.5
    assert point["fields"]["y"]==434
    assert "approximate_umol_L" in point["derived_formulas"]
    assert "approximate_umol_L" not in overlay.effective("PAP-NC01-0002","XB06-TEST-0001")["effective"]


"""P2-T02 oracles. Disposition approval never grants quantitative use."""
from collections import Counter
from copy import deepcopy
from pathlib import Path

import pytest

from psk_tmd.corpus.extraction import qc_overlay as qc
from psk_tmd.corpus.extraction.quantitative_qc import assess, classify, comparable_fits


@pytest.fixture(scope="module")
def overlay():
    return qc.build_overlay(Path(__file__).resolve().parents[3])


@pytest.fixture(scope="module")
def proposal():
    """Keep the original pre-approval safety checks on the historical input."""
    return qc._build_proposal(Path(__file__).resolve().parents[3])


def test_batch_accounting(proposal):
    overlay = proposal
    package = overlay.review_batch()
    rows = package["batch07"]
    assert [r["issue"] for r in rows] == [f"XB07-REVIEW-{i:04}" for i in range(1,19)]
    assert Counter(r["priority"][:2] for r in rows)=={"P1":11,"P2":6,"P3":1}
    assert [len(r["target_effects"]) for r in rows]==[7,33,1,4,5,6,14,33,4,1,3,19,3,2,7,14,5,2]
    for r in rows:
        assert r["authority"]=="OUTSIDE_FINAL_MATRIX" and r["status"]=="PROVISIONAL"
        assert r["evidence"] and r["question"] and r["remaining_question"]
        for key in r["target_effects"]:
            v = overlay.effective(r["paper"],key)
            assert v["outside_final_matrix"] and not v["trace"]
            assert v["original"]==v["effective"]
            assert r["issue"] in v["provisional_batch07"]
            assert (r["issue"] in v["batch07_blockers"]) == r["priority"].startswith("P1")
    report = overlay.report()
    print(report["batch07_priorities"],report["task30_assessments"])
    assert report["active_count"]==129 and report["affected_records"]==280 and report["edits"]==301


def test_veto_and_no_paper_wide_propagation(overlay):
    p = "PAP-NC01-0003"
    overlay.require_no_hold(p,"XB07-TEST-0030")
    overlay.require_no_hold(p,"XB07-MEASUREMENT-0019")
    with pytest.raises(PermissionError):
        overlay.require_no_hold(p,"XB07-MEASUREMENT-0019","XB07-TEST-0006")
    with pytest.raises(ValueError):
        overlay.require_no_hold("PAP-NC01-0020","XB07-TEST-0006")
    assert set(overlay.effective(p,"XB07-TEST-0023")["batch07_blockers"]) == {
        "XB07-REVIEW-0002","XB07-REVIEW-0004"}


def test_proposals_preserve_conflict_scope(proposal):
    rows = proposal.review_batch()["batch07"]
    assert rows[2]["proposed_context"]==dict(text=.0035,figure_4g=.0036,preference="UNRESOLVED")
    assert all(v["rate_assignment"]=="UNRESOLVED" for v in rows[3]["target_effects"].values())
    assert rows[13]["target_effects"]["XB07-MEASUREMENT-0091"]["value"]==93.41
    assert rows[13]["target_effects"]["XB07-MEASUREMENT-0105"]["value"]==94.23
    assert rows[15]["target_effects"]["XB07-TEST-0105"]["regime"]=="BIASED_LSV"
    assert rows[15]["target_effects"]["XB07-TEST-0106"]["regime"]=="DIRECT_WIRE_PFC"
    assert rows[16]["proposed_context"]["cycle4_removal_pct"]==85.19
    assert rows[16]["target_effects"]["XB07-MEASUREMENT-0112"]["value"]==8.22


def test_no_implicit_authority(proposal,monkeypatch):
    overlay = proposal
    subject = ("PAP-NC01-0021","XB07-REVIEW-0014","ADOPT_BATCH07_CONTEXT","preserve both")
    req = overlay.request(*subject)
    with pytest.raises(PermissionError):
        overlay.authorized_view(*subject,"fixture")
    with pytest.raises(ValueError):
        overlay.request(subject[0],subject[1],"OVERWRITE","all")
    monkeypatch.setattr(qc,"AUTHORIZED_RECEIPTS",(("fixture",qc.canonical_request(req)),))
    view = overlay.authorized_view(*subject,"fixture")
    assert view["applied"]["evidence"]["status"]=="RESEARCHER_APPROVED_CONTEXT"
    assert overlay.review_batch()["batch07"][13]["status"]=="PROVISIONAL"
    with pytest.raises(PermissionError):
        overlay.require_no_hold(subject[0],"XB07-MEASUREMENT-0091")


def test_exact_release_purpose_only(overlay,monkeypatch):
    args = ("PAP-NC01-0004","XB03-MEASUREMENT-0011","SCOPED_QUANTITATIVE_USE","fixture-only")
    req = overlay.request(*args)
    with pytest.raises(PermissionError):
        overlay.authorized_view(*args,"fixture")
    monkeypatch.setattr(qc,"AUTHORIZED_RECEIPTS",(("fixture",qc.canonical_request(req)),))
    view = overlay.authorized_view(*args,"fixture")
    assert view["applied"]["scoped_use"]["measurement"]==args[1]
    assert not view["publication"] and not view["ml_release"]
    with pytest.raises(PermissionError):
        overlay.authorized_view(*args[:3],"other","fixture")
    with pytest.raises(PermissionError):
        overlay.authorized_view(args[0],"XB03-MEASUREMENT-0012",*args[2:],"fixture")
    with pytest.raises(PermissionError):
        overlay.require_no_hold(*args[:2])


def test_historical_evidence_stays_held(overlay):
    rows = overlay.review_batch()["task30"]
    assert len(rows)==44
    assert Counter(x["paper"][-2:] for x in rows)=={"05":1,"16":18,"12":3,"14":10,"04":6,"15":6}
    assert Counter(x["origin"] for x in rows)=={"AUTHOR_FIT":38,"AUTHOR_CALCULATION":6}
    assert Counter(x["unit_check"] for x in rows if x["origin"]=="AUTHOR_FIT")=={
        "COMPATIBLE":23,"ORDER_UNRESOLVED":15}
    for x in rows:
        assert x["provenance"] and x["original_derivation"]
        assert x["reproduction"]=="NOT_DEMONSTRATED"
        assert not x["researcher_approved"] and x["quantitative_use"]=="WITHHELD"
        v = overlay.effective(x["paper"],x["measurement_id"])
        assert v["technical_assessment"]==x and v["restriction"]==x["historical_hold"]


def test_aqe_bandpass_and_missing_flux(overlay):
    rows = [r for r in overlay.review_batch()["task30"] if r["origin"]=="AUTHOR_CALCULATION"]
    assert [(r["context"]["wavelength_nm"],r["value"]) for r in rows]==[
        (420,.56),(450,1.91),(475,3.68),(500,3.35),(520,2.72),(550,2.16)]
    for r in rows:
        assert r["context"]["electrons_per_product"]==2
        assert r["context"]["photon_basis"]=="incident"
        assert "photon_flux" in r["missing"] and r["photon_balance"]=="INSUFFICIENT"
        assert "arithmetic" not in r


def test_aqe_is_not_internal_or_sth():
    r = dict(quantity_type="apparent_quantum_efficiency",original_unit="%",value=3.68,
             derivation="Author calculated",derived=True)
    ctx = dict(product="H2",photon_basis="absorbed",electrons_per_product=1)
    result = assess(r,ctx)
    assert len(result["conflicts"])==2 and result["photon_balance"]=="INSUFFICIENT"
    for metric in ("internal_quantum_efficiency","external_quantum_efficiency","STH"):
        assert "photon_balance" not in assess(dict(r,quantity_type=metric),ctx)


def test_origin_and_legacy_flag():
    assert classify({"derived":True})=="UNRESOLVED"
    assert classify({"value_origin":"source_text"})=="DIRECT_REPORT"
    assert classify({"value_origin":"figure_extracted_approx"})=="GRAPHICAL_ESTIMATE"
    assert classify({"status":"conflicting_source_assertion"})=="UNRESOLVED"
    m = dict(derived=True,derivation={"formula_id":"cod_reduction","version":"1"})
    result = assess(m,{})
    assert result["origin"]=="MACHINE_CALCULATION"
    assert result["arithmetic"]["status"]=="NOT_ASSESSABLE"
    assert result["quantitative_use"]=="NO_RELEASE_GRANTED"


def test_fit_context_and_dimension():
    r = dict(derived=True,derivation="Author fitted coefficient",value=.024,
             quantity_type="apparent_rate_constant",original_unit="min^-1",
             paper_id="p",test_id="t",sample_id="s",provenance_ids=["source"])
    c = dict(model="pseudo-first-order",order=1,analyte="RhB",reaction="photodegradation",
             basis="C/C0",conditions={"pH":9},fit_interval=[0,20],fit_statistics={"R2":.97},
             time_series=[(0,1),(20,.62)])
    fit = assess(r,c)
    assert fit["origin"]=="AUTHOR_FIT" and comparable_fits(fit,assess(r,c))
    assert assess(dict(r,original_unit="%"),c)["unit_check"]=="INCOMPATIBLE"
    assert not comparable_fits(fit,assess(dict(r,original_unit="h^-1"),c))
    for delta in [dict(order=2),dict(analyte="MB"),dict(conditions={"pH":7}),
                  dict(fit_interval=None),dict(conflicting_assertions=True)]:
        assert not comparable_fits(fit,assess(r,dict(c,**delta)))
    assert fit["reproduction"]=="NOT_DEMONSTRATED"


def test_earlier_distinct_clarifications(overlay):
    earlier = overlay.review_batch()["earlier"]
    assert [r["measurement_id"] for r in earlier]==[
        "XP16-MEASUREMENTS-0018","XP17-MEASUREMENTS-0033","XP17-MEASUREMENTS-0035"]
    a,b,c = [r["context"]["clarification"] for r in earlier]
    assert a["results"]==".024 min−1" and earlier[0]["original_unit"]=="min1 (printed)"
    assert b["minutes"]==12 and b["conversion_to_CrIII"]=="NOT_VERIFIED"
    assert c["cycle"]==4 and c["retention"]=="NOT_ESTABLISHED"
    assert all(r["quantitative_use"]=="WITHHELD" for r in earlier)


def test_batch_detachment(overlay):
    original = overlay.review_batch()
    expected = deepcopy(original)
    original["task30"][0]["context"]["conditions"].clear()
    original["batch07"][0]["approved_context"].clear()
    assert overlay.review_batch()==expected


def test_final_package_is_bound_to_reviewed_evidence(overlay,proposal,monkeypatch):
    package = overlay.decision_package()
    assert package["sha256"] == "75ebf5d5072efd3954fe8d4e8ccb2ecc38bc5f1cbc982f6414f2dd93ef39ea57"
    assert not proposal.final_dispositions()["decisions"]
    assert qc.FINAL_APPROVAL == (package["sha256"],qc.FINAL_RECEIPT)
    assert overlay.final_dispositions()["receipt"] == dict(
        package="P2-T02-F-v1",sha256=package["sha256"],receipt=qc.FINAL_RECEIPT)
    stale = deepcopy(proposal)
    stale._proposals["XB07-REVIEW-0003"]["proposed_context"]["text"] = .9
    with pytest.raises(PermissionError):
        stale.apply_final()
    for pin in (None, ("wrong",qc.FINAL_RECEIPT), (package["sha256"],""),
                (package["sha256"],"unrelated")):
        monkeypatch.setattr(qc,"FINAL_APPROVAL",pin)
        with pytest.raises(PermissionError):
            overlay.apply_final()
    package["payload"]["recommendations"].clear()
    assert overlay.decision_package()["payload"]["recommendations"]


def test_final_view_preserves_separate_authorities(overlay,proposal):
    digest = overlay.decision_package()["sha256"]
    approved = overlay
    assert not approved.final_dispositions()["pending"]
    assert approved.final_dispositions()==proposal.apply_final().final_dispositions()
    assert approved.final_dispositions()==approved.apply_final().final_dispositions()
    assert approved.report()==approved.apply_final().report()
    before, after = proposal.report(), approved.report()
    assert {k:v for k,v in after.items() if k!="final_dispositions"} == {
        k:v for k,v in before.items() if k!="final_dispositions"}
    assert after["active_count"]==129 and after["removed_count"]==1
    assert after["affected_records"]==280 and after["edits"]==301
    batch = approved.review_batch()
    assert all(r["status"]=="FINAL" and r["disposition_approved"] and
               "remaining_question" not in r and "review_question" not in r
               for group in batch.values() for r in group)
    assert sum(r["blocks_quantitative_use"] for r in batch["batch07"])==11
    assert Counter(r["final_decision"]["disposition"] for r in batch["batch07"])=={
        "RETAIN_RESTRICTION":7,"ISOLATE_UNRESOLVED_EVIDENCE":5,
        "ACCEPT_WITH_QUALIFICATION":5,"CONFIRM_EXISTING_EVIDENCE":1}
    rows = approved.final_dispositions()["decisions"]
    assert Counter(v["population"] for v in rows.values())==dict(batch07=18,task30=44,earlier=3)
    for key,v in rows.items():
        if v["population"]!="batch07":
            assert v["quantitative_use"]=="WITHHELD"
        if v["population"]=="task30":
            assert v["disposition"]=="RETAIN_RESTRICTION"
        for target in v["targets"]:
            view = approved.effective(v["paper"],target)
            assert view["final_qc_dispositions"][key]["authority"]["sha256"]==digest
            assert not view["provisional_batch07"] and not view["ml_release"]
            if v["quantitative_use"]=="WITHHELD":
                assert view["quantitative_use"]=="WITHHELD"
    assert rows["XB07-REVIEW-0014"]["disposition"]=="ISOLATE_UNRESOLVED_EVIDENCE"
    assert rows["XP17-MEASUREMENTS-0035"]["disposition"]=="ACCEPT_WITH_QUALIFICATION"
    assert not approved.effective("PAP-NC01-0003","XB07-MEASUREMENT-0019")["final_qc_dispositions"]
    assert not proposal.final_dispositions()["decisions"]
    p = "PAP-NC01-0021"
    assert approved.effective(p,"XB07-TEST-0105")["qc_fields"]["batch07"]["XB07-REVIEW-0016"]["regime"]=="BIASED_LSV"
    assert approved.effective(p,"XB07-TEST-0106")["qc_fields"]["batch07"]["XB07-REVIEW-0016"]["regime"]=="DIRECT_WIRE_PFC"
    with pytest.raises(ValueError,match="Outside approved"):
        approved.require_assertion_use(p,"XB07-TEST-0105","XB07-REVIEW-0014")
    with pytest.raises(PermissionError,match="Isolated"):
        approved.require_assertion_use("PAP-NC01-0020","XB07-TEST-0085","XB07-REVIEW-0013")
    endpoint = approved.effective("PAP-NC01-0017","XP17-MEASUREMENTS-0035")
    assert endpoint["qc_fields"]["qualified_endpoint"]["cycle"]==4
    assert endpoint["qc_fields"]["qualified_endpoint"]["retention"]=="NOT_ESTABLISHED"
    assert endpoint["quantitative_use"]=="WITHHELD"
    assert not qc.AUTHORIZED_RECEIPTS

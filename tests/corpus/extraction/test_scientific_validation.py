"""Consumer regressions with invented, independent source observations."""
from copy import deepcopy
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pytest

from psk_tmd.corpus.extraction.qc_overlay import Overlay
from psk_tmd.corpus.extraction.scientific_rules import evaluate

spec = spec_from_file_location("operation_validator",
    Path(__file__).parents[3] / "scripts/validate_scientific_extraction.py")
validator = module_from_spec(spec)
spec.loader.exec_module(validator)


def observation():
    return dict(paper_id="lab", sample_id="particle", test_id="reactor", condition_id="lamp",
                measurement_id="signal", material_id="oxide", assay_id="gas",
                document_id="article", document_version="published", provenance_ids=["page"],
                attribution="explicit", sample_role="composite", scope="sample",
                original_unit="mmol/h", quantity_type="H2_evolution_rate", value=2,
                measurement_basis="absolute rate", normalization_basis="absolute",
                value_origin="source_text", status="reported",
                conditions=dict(regime="photocatalytic", objective="hydrogen_evolution",
                    product="H2", analyte="H2", reaction_min=60, irradiation_min=60,
                    spectrum="solar_simulated", irradiance_mW_cm2=100, temperature_C=20,
                    pH=7, liquid_mL=90, catalyst_mg=20, additives=[]))


def snapshot(m):
    base = dict(paper_id="lab",provenance_ids=["page"])
    return dict(papers=[dict(base,document_id="article",sha256="b"*64)],
        provenance=[dict(provenance_id="page",paper_id="lab",document_id="article",
                         pdf_sha256="b"*64,pdf_file_pages=[2])],
        conditions=[dict(base,condition_id="lamp",condition_scope="direct_test",pH=7)],
        samples=[dict(base,sample_id="particle",material_id="oxide")],
        tests=[dict(base,test_id="reactor",condition_id="lamp",sample_id="particle",
                    sample_attribution_status="explicit",record_semantics="reported_condition_group")],
        test_stimuli=[dict(stimulus_id="sun",test_id="reactor",stimulus_type="light",
                           purpose="catalysis",timing_relation="single_active_stage",
                           source="solar simulator",duration={"value":60,"unit":"min"},
                           provenance_ids=["page"])],measurements=[m])


def reviewed(m, *holds):
    x = snapshot(m)
    records = {}
    for table, field in (("measurements","measurement_id"),("tests","test_id"),
                         ("samples","sample_id"),("conditions","condition_id")):
        row = x[table][0]
        records[row[field]] = dict(paper="lab", original=deepcopy(row),source=table,snapshot="fixture")
    return Overlay(records,{},dict.fromkeys(holds,"restricted"),[],[])


def convert(qc, row):
    return qc.validate_operation("convert",row,target_unit="µmol/h")


def test_reviewed_correction_is_consumed_and_detached():
    m = observation()
    qc = reviewed(m)
    # Inject a synthetic staged edit at the same seam used by Overlay.effective.
    qc._changes["signal"].append((901,dict(namespace="record",field="value",after=3,before=2)))
    qc._decisions[901] = dict(cells={"A":"lab","B":"check","P":"correct","Q":"table"},
                              scope_effect={},outcome="APPLIED",authority="fixture")
    out = convert(qc, m)
    assert float(out["converted"]["value"])==3000
    assert out["submitted_evidence"][0]["value"]==2
    assert out["qc_dependencies"]["signal"]["trace"][0]["case"]==901
    assert convert(qc,m)==out
    out["evidence"][0]["conditions"].clear()
    assert convert(qc,m)["evidence"][0]["conditions"]==m["conditions"]
    assert qc.effective("lab","signal")["original"]["value"]==2


@pytest.mark.parametrize("held",["signal","particle","reactor","lamp"])
def test_scoped_veto_without_historical_flag(held):
    m = observation()
    qc = reviewed(m,held)
    out = convert(qc,dict(paper_id="lab",measurement_id="signal"))
    assert any(r["code"]=="overlay_restriction" for r in out["reasons"])
    assert "converted" not in out
    assert qc.validate_operation("preserve",m)["evidence"]==[m]
    other = dict(m,paper_id="independent",measurement_id="new",sample_id="s2",
                 test_id="t2",condition_id="c2")
    assert float(convert(qc,other)["converted"]["value"])==2000


def test_reassigned_or_unresolvable_links():
    m = observation()
    qc = reviewed(m)
    for change in (dict(condition_id="fake"),dict(paper_id="other"),dict(measurement_id="fake")):
        assert "converted" not in convert(qc,dict(m,**change))
    assert "converted" not in evaluate("convert",dict(m,paper_id="PAP-NC01-9999"),target_unit="µmol/h")


def test_validator_consumes_rules_and_holds():
    m = observation()
    x = snapshot(m)
    before = deepcopy(x)
    def assess(qc):
        return validator.validate(x,Path("."),False,overlay=qc)["quantitative_assessments"][0]
    assert assess(None)["operation_guard"]["compatibility"]=="SUPPORTED"
    held = assess(reviewed(m,"lamp"))
    assert held["quantitative_reuse"]=="WITHHOLD_PENDING_REVIEW"
    assert "lamp" in held["operation_guard"]["dependencies"]
    assert x==before
    m["conditions"]["conflicts"]=["opposing irradiation descriptions"]
    assert assess(None)["operation_guard"]["compatibility"]=="RESTRICTED"
    del m["conditions"]["irradiance_mW_cm2"]
    assert any(r["code"]=="light_context" for r in assess(None)["operation_guard"]["reasons"])


def test_parent_discovery_and_veto():
    m = observation()
    m["conditions"].update(objective="removal",analyte="dye",dark_min=15,initial_mg_L=5)
    m.update(quantity_type="C/C0",value=.4,original_unit="1",measurement_basis="post-dark",
             normalization_basis="post-dark")
    out = dict(m,measurement_id="calculated",quantity_type="removal_percentage",value=60,
               original_unit="%",derived=True,derivation=dict(formula_id="concentration_removal",
               parent_ids=["signal"],version="1",assumptions=["matched baseline"],
               decimal_places=1,review_status="conditional"))
    good = reviewed(m).validate_operation("derive",out)
    assert good["arithmetic"]["calculated_value"]==60
    assert good["quantitative_use"]=="NO_RELEASE_GRANTED"
    held = reviewed(m,"signal")
    for args in [(out,), (out,m)]:
        result = held.validate_operation("derive",*args)
        assert result["technical_compatibility"]=="RESTRICTED"
        assert "arithmetic" not in result
    assert "converted" not in convert(held,dict(out,derived=False))


def test_claim_cannot_be_promoted():
    claim = dict(paper_id="novel",scope="paper",provenance_ids=["abstract"],
                 author_mechanism_claim="S-scheme")
    qc = reviewed(observation())
    preserved = qc.validate_operation("mechanism",claim)
    assert preserved["mechanism_evidence"]["ChargeTransferClass"] is None
    assert not preserved["ml_eligible"]
    for op in ("mechanism","ml_projection"):
        assert qc.validate_operation(op,dict(claim,assign_ml=True))["technical_compatibility"]=="RESTRICTED"

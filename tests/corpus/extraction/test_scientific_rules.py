"""Synthetic scientific oracles. No corpus IDs, workbooks or network inputs."""
from copy import deepcopy

import pytest

from psk_tmd.corpus.extraction.evidence import EvidenceObservation
from psk_tmd.corpus.extraction.qc_overlay import Overlay
from psk_tmd.corpus.extraction.scientific_rules import evaluate, evaluate_evidence


def assay(**changes):
    context = dict(regime="photocatalytic", objective="removal", analyte="phenol",
                   reaction_min=60, irradiation_min=60, dark_min=20,
                   temperature_C=25, pH=7, liquid_mL=100, catalyst_mg=20, initial_mg_L=8,
                   spectrum="visible", cutoff_nm=430, **{"pass":"above"},
                   irradiance_mW_cm2=75, additives=[])
    return dict(context,**changes)


def observation(n=1, **changes):
    row = dict(paper_id="synthetic-A",document_id="article",document_version="manuscript",
               provenance_ids=[f"page-6/table-2/row-{n}"], material_id="oxide-1",
               sample_id="catalyst", sample_role="composite", scope="sample",
               test_id=f"run-test-{n}",condition_id=f"settings-{n}",measurement_id=f"point-{n}",
               observation_key=f"series-{n}/endpoint", assay_id="phenol-assay",
               conditions=assay(),attribution="explicit",value_origin="source_text",
               value=72,original_unit="%",quantity_type="removal_percentage",
               original_displayed_value="72%",normalization_basis="light-on concentration",
               physical_run_id=f"run-{n}",independent_replicate=True,
               independence_evidence="Methods: separately prepared vessels",time=60)
    return dict(row,**changes)


def supported(result):
    assert result["technical_compatibility"]=="SUPPORTED", result["reasons"]
    assert result["quantitative_use"]=="NO_RELEASE_GRANTED"
    assert not result["ml_eligible"]


def blocked(result,reason):
    assert result["technical_compatibility"]=="RESTRICTED"
    assert reason in {x["code"] for x in result["reasons"]}


def test_identity_and_granularity():
    supported(evaluate("attribute",observation()))
    blocked(evaluate("attribute",observation(candidate_sample_ids=["catalyst","reference"])),
            "ambiguous_candidates")
    blocked(evaluate("attribute",observation(scope="paper")),"ambiguous_scope")
    blocked(evaluate("attribute",observation(test=dict(test_id="run-test-1",paper_id="other"))),
            "foreign_entity")
    blocked(evaluate("compare",observation(),observation(2,sample_role="blank")),"context_mismatch")
    blocked(evaluate("compare",observation(),observation(2,material_id="other")),"context_mismatch")


def test_independent_runs_not_timepoints():
    supported(evaluate("aggregate",observation(),observation(2,value=75)))
    blocked(evaluate("aggregate",observation(),observation(2,physical_run_id="run-1")),
            "duplicate_identity")
    blocked(evaluate("aggregate",observation(),observation(2,time=30)),"incompatible_measurements")
    blocked(evaluate("aggregate",observation(),observation(2,independent_replicate=False)),
            "independence_unverified")
    blocked(evaluate("aggregate",observation(),observation(2,observation_key="series-1/endpoint")),
            "repeated_observation")


def mixture(**changes):
    return observation(value=.075,original_unit="1",quantity_type="composition",
        **dict(dict(composition_kind="nominal",composition_basis="feed",composition_source="recipe",
                    target_kind="nominal",target_basis="feed",fraction_type="mass_fraction",
                    target_fraction_type="mass_fraction",component_id="B",components=["A","B","C"],
                    denominator="all solids",denominator_amount=100,denominator_unit="mg",
                    target_denominator="all solids",dopants=["N"],vacancies=["oxygen"],
                    substitutions=["Fe on Ti"]),**changes))


def test_composition_scaling_keeps_chemistry():
    x = evaluate("normalize",mixture())
    supported(x)
    assert float(x["normalized"]["value"])==7.5 and x["normalized"]["basis"]=="feed"
    blocked(evaluate("normalize",mixture(target_kind="measured",target_basis="final_product")),
            "basis_or_origin_change")
    blocked(evaluate("normalize",mixture(denominator=None)),"denominator")
    blocked(evaluate("normalize",mixture(fraction_type="mass_ratio",target_fraction_type="mass_ratio")),
            "ratio_not_fraction")
    blocked(evaluate("normalize",mixture(denominator_amount=0)),"missing_denominator_amount")
    for field in ("dopants","vacancies","substitutions","components"):
        blocked(evaluate("normalize",mixture(target_material={field:[]})),"material_change")
    for kind in ("mass_ratio","molar_fraction","atomic_fraction"):
        blocked(evaluate("normalize",mixture(fraction_type=kind)),"fraction_conversion")
    blocked(evaluate("normalize",mixture(composition_basis="coating_ink",target_basis="deposited")),
            "basis_or_origin_change")


def hydrogen(**changes):
    return observation(**dict(dict(quantity_type="H2_evolution_rate",value=1.23,original_displayed_value="1.23 mmol/g/h",
        original_unit="mmol/g/h",normalization_basis="mass",significant_figures=3,
        conditions=assay(objective="hydrogen_evolution",product="H2",analyte="H2",
                         mass_basis="catalyst",normalizing_mass_g=.02)),**changes))


def test_conversion_respects_dimension_precision_and_uncertainty():
    h = hydrogen(uncertainty=dict(type="SD",plus_minus=.04,unit="mmol/g/h"))
    result = evaluate("convert",h,target_unit="µmol/g/h")
    supported(result)
    assert float(result["converted"]["value"])==1230
    assert float(result["converted"]["uncertainty"]["plus_minus"])==40
    assert result["evidence"][0]["significant_figures"]==3
    for target in ("µmol/g","µmol/cm2/h","%"):
        blocked(evaluate("convert",h,target_unit=target),"unsupported_conversion")
    blocked(evaluate("convert",hydrogen(quantity_type="H2_amount"),target_unit="µmol/g"),
            "rate_or_basis_dimension")
    h["conditions"]["mass_basis"]="coating_ink"
    blocked(evaluate("convert",h,target_unit="µmol/g/h"),"mass_denominator")
    blocked(evaluate("convert",hydrogen(normalization_basis="area",original_unit="mmol/cm2/h"),
                     target_unit="µmol/cm2/h"),"area_denominator")


def test_regimes_and_conditions():
    electro = assay(regime="electrocatalytic",bias_V=.4,reference_electrode="Ag/AgCl",
                    electrode_configuration="three-electrode")
    blocked(evaluate("compare",observation(),observation(2,conditions=electro)),"context_mismatch")
    for changes,code in [
        ({"pass":"below"},"visible_only_not_established"),
        (dict(wavelength_nm=365),"wavelength_outside_filter"),
        (dict(dark_min=None),"adsorption_interval"),
        (dict(irradiance_mW_cm2=None,rated_power_W=500),"light_context"),
        (dict(liquid_mL=None,vessel_mL=200),"solution_volume"),
        (dict(regime="photoelectrochemical"),"bias_context"),
        (dict(regime="piezocatalytic"),"acoustic_context"),
        (dict(regime="coupled",modes=["photocatalytic","piezocatalytic"]),"coupled_timing"),
        (dict(additives=[dict(role="oxidant",name="persulfate")]),"additive_context"),
        (dict(pH=None),"missing_pH"),(dict(temperature_C=None),"temperature")]:
        blocked(evaluate("compare",observation(),observation(2,conditions=assay(**changes))),code)


def test_different_reaction_endpoints():
    for q in ["conversion","degradation","product_yield","reduction","C/C0"]:
        blocked(evaluate("compare",observation(),observation(2,quantity_type=q)),
                "incompatible_measurements")
    h = hydrogen()
    h["conditions"].update(objective="water_splitting",
                           additives=[dict(name="methanol",role="sacrificial_agent",dose=10,unit="%")])
    blocked(evaluate("convert",h,target_unit="µmol/g/h"),"sacrificial_not_overall")


def test_qualified_uncertainty():
    a = observation(uncertainty=dict(type="SD",plus_minus=1,unit="%"))
    b = observation(2,uncertainty=dict(type="SE",plus_minus=1,unit="%"))
    blocked(evaluate("compare",a,b),"uncertainty_mismatch")
    blocked(evaluate("aggregate",a,b),"summary_pooling_unsupported")
    blocked(evaluate("compare",a,observation(2,uncertainty=dict(type="UNKNOWN"))),
            "uncertainty_unsupported")


def test_derivation_requires_matched_evidence():
    ratio = observation(value=.28,quantity_type="C/C0",original_unit="dimensionless")
    out = observation(measurement_id="computed",derived=True,derivation=dict(
        formula_id="concentration_removal",version="1",decimal_places=2,review_status="conditional",
        assumptions=["C0 measured after adsorption"],parent_ids=["point-1"]))
    result = evaluate("derive",out,ratio)
    supported(result)
    assert result["arithmetic"]["calculated_value"]==pytest.approx(72)
    assert result["reproducibility"]=="ARITHMETIC_ONLY"
    blocked(evaluate("derive",dict(out,value=28),ratio),"arithmetic_or_parent_mismatch")
    blocked(evaluate("derive",out,dict(ratio,condition_id="other")),"operand_context")
    blocked(evaluate("derive",out,dict(ratio,test_id="foreign")),"arithmetic_or_parent_mismatch")
    blocked(evaluate("derive",out,dict(ratio,quantity_type="COD_ratio")),"objective_mismatch")
    blocked(evaluate("derive",out,dict(ratio,conflicts=["two C0 values"])),"unresolved_assertion")


def test_cycles_are_not_retention():
    a = observation(quantity_type="cycling_endpoint",cycle=1,endpoint_metric="removal",value=80)
    b = dict(a,cycle=4,value=60,measurement_id="final")
    out = observation(measurement_id="loss",quantity_type="relative_loss_percent",value=25,
        derived=True,derivation=dict(formula_id="relative_cycling_loss",version="1",decimal_places=1,
            review_status="conditional",assumptions=["matched cycles"],parent_ids=["point-1","final"]))
    supported(evaluate("derive",out,a,b))
    blocked(evaluate("derive",out,a,dict(b,cycle=1)),"operand_sequence")
    blocked(evaluate("derive",out,a,dict(b,endpoint_metric="yield")),"cycling_metric")
    blocked(evaluate("compare",a,dict(b,quantity_type="activity_retention")),"retention_reference")


def test_fit_origin_and_signal():
    c = assay(model="pseudo-first-order", order=1, signal="UV-vis", fit_interval=[0,60],
              fit_statistics={"R2":.97},time_series=[(0,1),(60,.28)])
    a = observation(derived=True,derivation="Author fitted coefficient",conditions=c,
                    quantity_type="apparent_rate_constant",original_unit="min^-1",value=.021)
    b = dict(a,measurement_id="second",test_id="second-run",observation_key="second-endpoint")
    result = evaluate("compare",a,b)
    supported(result)
    assert result["origins"]==["AUTHOR_FIT","AUTHOR_FIT"]
    assert result["reproducibility"]=="NOT_DEMONSTRATED"
    blocked(evaluate("compare",a,dict(b,conditions=dict(c,signal="COD"))),"context_mismatch")
    blocked(evaluate("compare",a,dict(b,conditions=dict(c,order=2))),"kinetic_model_or_unit")
    blocked(evaluate("derive",a,b),"structured_derivation_required")


def test_photon_metrics_cannot_be_substituted():
    c = assay(objective="hydrogen_evolution",product="H2",analyte="H2",photon_basis="incident",
              electrons_per_product=2,wavelength_nm=455)
    a = observation(quantity_type="apparent_quantum_efficiency",conditions=c,
                    derivation="Author calculated AQE",derived=True)
    b = dict(a,measurement_id="next",observation_key="other")
    blocked(evaluate("compare",a,b),"photon_balance_unverified")
    for q in ["internal_quantum_efficiency","external_quantum_efficiency","solar_to_hydrogen_efficiency"]:
        blocked(evaluate("compare",a,dict(b,quantity_type=q)),"incompatible_measurements")


def test_missingness_and_explicit_zero():
    supported(evaluate("compare",observation(value=0),observation(2)))
    blocked(evaluate("assess", observation(value=float("nan"))), "missing_or_invalid_value")
    blocked(evaluate("assess", observation(missingness=["numeric_value"])), "missing_or_invalid_value")
    for state in ("NOT_REPORTED","NOT_ASSESSED","NOT_AVAILABLE","AMBIGUOUS","CONFLICTING","NOT_APPLICABLE"):
        x = observation(value=None,missingness=[state])
        assert evaluate("preserve",x)["missingness"]==[[state]]
        blocked(evaluate("compare",x,observation(2)),"missing_or_invalid_value")
    blocked(evaluate("compare",observation(si_required=True,si_status="NOT_AVAILABLE"),
                     observation(2)),"missing_si_support")
    blocked(evaluate("compare",observation(),observation(2,document_version="publisher")),"context_mismatch")


@pytest.mark.parametrize("gap,code,field", [
    ("original_unit", "missing_evidence", "original_unit"),
    ("unknown_gap", "missing_evidence", "missingness"),
    ("normalization_basis", "missing_context", "normalization_basis"),
])
def test_recorded_gap_blocks_otherwise_supported_conversion(gap, code, field):
    row = hydrogen(missingness=[gap, gap])
    result = evaluate("convert", row, target_unit="µmol/g/h")
    blocked(result, code)
    assert [(r["code"], r["field"]) for r in result["reasons"]] == [(code, field)]
    assert result["submitted_evidence"] == [row]
    assert result["missingness"] == [[gap, gap]]
    assert "converted" not in result
    assert result["quantitative_use"] == "NO_RELEASE_GRANTED"
    assert not result["ml_eligible"] and not result["publication"]


def test_mechanism_separation():
    r = observation(author_mechanism_claim="direct Z-scheme",supporting_observations=["PL"],
                    contradictions=["opposite carrier direction"],confidence="low",
                    has_disagreement=True,reviewed_mechanism_label="unknown",ChargeTransferClass=None)
    out = evaluate("mechanism",r)
    supported(out)
    assert out["mechanism_evidence"]["ChargeTransferClass"] is None
    assert out["mechanism_evidence"]["has_disagreement"]
    blocked(evaluate("mechanism",dict(r,requested_ml_class="mediated_recombination")),
            "ml_assignment_forbidden")


def test_historical_veto_preserved():
    x = hydrogen(historical=True)
    records = {x[field]:dict(paper=x["paper_id"],original=deepcopy(x),
                             snapshot="synthetic",source="fixture")
               for field in ("measurement_id","test_id","condition_id","sample_id")}
    blocked(evaluate("convert",x,target_unit="µmol/g/h"),"overlay_required")
    supported(evaluate("convert",x,target_unit="µmol/g/h",overlay=Overlay(records,{}, {},[],[])))
    for key in records:
        overlay = Overlay(records,{}, {key:"withheld"},[],[])
        result = evaluate("convert",x,target_unit="µmol/g/h",overlay=overlay)
        blocked(result,"overlay_restriction")
        assert "converted" not in result
        assert overlay.effective(x["paper_id"],key)["quantitative_use"]=="WITHHELD"


def test_detached_determinism():
    a,b = observation(),observation(2)
    original = deepcopy(a)
    out = evaluate("compare",a,b)
    assert out==evaluate("compare",a,b)
    out["evidence"][0]["conditions"].clear()
    assert a==original
    assert evaluate("compare",a,b)["evidence"][0]==original


def test_evidence_contract_binds_only_supported_links():
    source = dict(paper_id="synthetic-K", document_id="main", document_version="publisher",
                  pdf_path="example.pdf", pdf_sha256="b"*64, pdf_file_page=6,
                  section="Results", table_id=None, figure_id=None, panel_id=None,
                  caption_reference=None, footnote_references=[], source_description="paragraph 2")
    links = [dict(entity_type=k, entity_id=k+"-A", status="source_supported",
                  evidence_reference="p6") for k in ("sample","test","condition")]
    obs = EvidenceObservation(observation_id="reading", source=source,
        evidence_kind="reported_numeric", modality="text", original_displayed_value="72%",
        original_unit="%", numeric_value=72.0, metric_type="removal_percentage",
        measurement_basis="light-on", row_label=None, column_header_path=[],
        original_sample_label="A", candidate_links=links, extraction_method="manual",
        precision_description="integer", uncertainty_description=None, review_status="SOURCE_CHECKED",
        missingness=[], conflicts=[], graph_reading=None, parent_observation_ids=[],
        derivation_reference=None)
    context = dict(material_id="oxide", assay_id="phenol", scope="sample", attribution="explicit")
    result = evaluate_evidence("attribute", [obs], {"reading":context})
    supported(result)
    assert result["evidence"][0]["sample_id"] == "sample-A"
    blocked(evaluate_evidence("attribute", [obs], {"reading":dict(context,sample_id="B")}),
            "missing_identity")
    with pytest.raises(ValueError):
        evaluate_evidence("attribute", [obs], {"reading":dict(context,paper_id="other")})

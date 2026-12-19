"""Final-matrix scientific projections, bound to the workbook digest in qc_overlay.

One row of supporting evidence is one assertion, never a new independent run.
No Excel evaluation. Only the reviewed formula families below are calculated.
"""
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from math import log
from typing import TypedDict


class SourceAssertion(TypedDict):
    sheet: str
    row: int
    fields: dict[str, str | int | float | None]
    derived_formulas: dict[str, str]
    grain: str
    independent_run: str


# Column names include the original basis. Shared sheets carry their own case key.
TABLES = {
    "QC118 H2 rates": (118, "sample ratio_pct psk_pct tmd_pct H2_mmol_h origin catalyst_g H2_mmol_g_h source doi"),
    "QC118 H2 stability": (118, "sample segment global_h segment_h y zero top span_mmol approximate_mmol origin source doi"),
    "QC119 NH4 rates": (119, "sample regime NH4_umol_L_g_h origin increase_pct source doi"),
    "QC119 NH4 timepoints": (119, "sample series global_h cycle_h y zero top span_umol_L approximate_umol_L qualification source doi"),
    "QC120 H2 endpoints": (120, "sample La_Ni nominal_tmd_pct nominal_psk_pct H2_umol hours umol_h umol_g_h origin source doi"),
    "QC120 H2 timepoints": (120, "experiment condition hours H2_umol origin source doi qualification"),
    "QC120 AQE": (120, "nm AQE_pct origin source doi"),
    "QC121 removal timepoints": (121, "experiment condition minutes removal_pct origin source doi qualification"),
    "QC121 composition": (121, "tmd_pct psk_pct heptamolybdate_mg thiourea_mg PbTiO3_mg basis source doi"),
    "QC121 kinetics": (121, "sample light_on_pct final_pct minutes endpoint_k_min_inv author_fit_min_inv qualification source doi"),
    "QC122-123 composition": (None, "case sample psk tmd CdS psk_pct tmd_pct CdS_pct source"),
    "QC118-119 source evidence": (None, "case paper context metric value unit origin source qualification doi"),
    "QC120-121 source evidence": (None, "case context metric value unit origin source doi qualification"),
    "QC122-123 source evidence": (None, "case paper context metric value unit origin source qualification"),
    "QC124-125 source evidence": (None, "case paper doi context metric value unit source origin qualification"),
    "QC126-127 source evidence": (None, "case context metric value unit origin source doi qualification"),
    "QC128-130 source evidence": (None, "case context metric value unit origin source doi qualification"),
}


def calculate(sheet, row, previous):
    """Return only calculated columns. Retain the formula and inputs separately."""
    if sheet == "QC118 H2 rates" and row["ratio_pct"] is not None:
        r = row["ratio_pct"]
        return dict(psk_pct=10000/(100+r), tmd_pct=100*r/(100+r),
                    H2_mmol_g_h=row["H2_mmol_h"]/row["catalyst_g"])
    if sheet in ("QC118 H2 stability", "QC119 NH4 timepoints"):
        h2 = sheet == "QC118 H2 stability"
        scale = Decimal("0.1" if h2 else "5")
        span = row["span_mmol" if h2 else "span_umol_L"]
        ticks = Decimal(str(row["zero"]-row["y"])) * Decimal(str(span))
        ticks /= Decimal(str(row["zero"]-row["top"])) * scale
        value = float(scale * ticks.quantize(1, rounding=ROUND_HALF_UP))
        return {"approximate_mmol" if h2 else "approximate_umol_L": value}
    if sheet == "QC119 NH4 rates" and row["increase_pct"] is not None:
        if row["sample"] != previous["sample"] or previous["regime"] != "Light + stirring":
            raise ValueError("NH4 reference arm")
        return dict(increase_pct=100*(row["NH4_umol_L_g_h"]/previous["NH4_umol_L_g_h"]-1))
    if sheet == "QC120 H2 endpoints":
        rate = row["H2_umol"]/row["hours"]
        return dict(umol_h=rate, umol_g_h=rate/0.02)
    if sheet == "QC121 kinetics":
        ratio = (100-row["light_on_pct"])/(100-row["final_pct"])
        return dict(endpoint_k_min_inv=log(ratio)/row["minutes"])
    if sheet == "QC122-123 composition":
        names = ("psk", "tmd", "CdS")
        total = sum(row[k] for k in names)
        return {k+"_pct": 100*row[k]/total for k in names}
    return {}


def project_tables(book) -> dict[int, list[SourceAssertion]]:
    result = defaultdict(list)
    for sheet, (fixed, fields) in TABLES.items():
        previous = {}
        names = fields.split()
        for i, values in enumerate(book[sheet].iter_rows(min_row=2, max_col=len(names),
                                                        values_only=True), 2):
            row = dict(zip(names, values))
            case = fixed or row.pop("case")
            bounds = [int(n) for n in sheet.split()[0][2:].split("-")]
            if not bounds[0] <= case <= bounds[-1]:
                raise ValueError(f"Unexpected evidence owner {sheet}!{i}")
            formulas = {k:v for k,v in row.items() if isinstance(v,str) and v.startswith("=")}
            computed = calculate(sheet, row, previous)
            if formulas.keys() != computed.keys():
                raise ValueError(f"Unexpected formula columns {sheet}!{i}")
            row.update(computed)
            result[case].append(SourceAssertion(sheet=sheet, row=i, fields=row, derived_formulas=formulas,
                                                grain="source_assertion", independent_run="NOT_ESTABLISHED"))
            previous = row
    return result


# Reviewed systems only. No propagation to individual components or training labels.
MECHANISMS = {
    27: ("MoS2/BaTiO3", "TYPE_II", "researcher adjudication", "excitation and redox caveats"),
    42: ("CMP", "S_SCHEME", "author proposal reviewed", "SI-only details unavailable"),
    44: ("LaNiO3/MoS2", "TYPE_I_ALIGNMENT", "researcher inference", "Eq.2 sign and band variants"),
    50: ("MoS2/CaTiO3", "DIRECT_Z_SCHEME", "author proposal reviewed", "pH conversion ambiguous"),
    53: ("CdS/BNO-MoS2", "UNKNOWN", "cocatalyst-assisted", "no resolved heterojunction subtype"),
    56: ("nominal CeCoO3/MoS2", "TYPE_II", "Fig.10 and section 3.5", "conclusion reverses transfer, phase unverified"),
    59: ("LaCoO3/MoS2", "TYPE_II", "author proposal reviewed", "Eq.6 loss channel, HER unmeasured"),
    65: ("PbTiO3/MoS2", "S_SCHEME", "author proposal reviewed", "SI unverified, EPR and scavenging atmospheres differ"),
    67: ("MoS2/SrTiO3-x", "DIRECT_Z_SCHEME", "author proposal reviewed", "parent bands cannot transfer to defective oxide"),
    85: ("SrTiO3/MoS2", "TYPE_I", "researcher inference", "authors describe electron but no hole migration"),
    87: ("BiFeO3/MoS2", "TYPE_II", "author proposal reviewed", "excerpt only, Fig.8 caption conflict"),
}

# Group-level scientific effects. Keys carrying units are separate from source record fields.
# These objects describe the named experiment or system, never every target individually.
GROUP = {
    7: dict(figure="7a", sample="UNRESOLVED", loading="UNKNOWN",
            scavenger_efficiency_pct=dict(IPA=55.2, K2Cr2O7=81.5, KI=83.3),
            sample_quantitation="WITHHELD"),
    12: dict(nominal="CeCoO3", XRD_indicated=["CeO2","Co3O4"], phase="UNVERIFIED",
             oxide_matches=10, compared=12, tolerance_deg=0.35, structure_mapping="WITHHELD"),
    14: dict(stock_report="7 lg", stock_log10_CFU_mL_assumed=7, aliquot_mL=0.1,
             total_mL=5, conditional_CFU_mL=200000, conditional_log10=5.3010,
             formula="10**7 * 0.1 / 5", measured_start="UNVERIFIED"),
    20: dict(origin="FIGURE_APPROX", cycle_h=3, cycles=[1,2,3], H2_umol_g=[670,650,640],
             TC_relative=[.24,.24,.25], TC_removal_pct=[76,76,75],
             estimated_decline_pct=[4.5,1.3], author_decline_pct=[4,2]),
    24: dict(COD_baseline=dict(time_min=0, ratio=1, reduction_pct=0),
             conditions="UNKNOWN", scope="COD only"),
    27: dict(precontact_electron="BaTiO3 -> MoS2", H_adsorption_eV=dict(BTO=-.69,MoS2=1.19,MB=.17)),
    28: dict(Se_g=.03, sodium_molybdate_dihydrate_g=.1, BaTiO3_g=.2, synthesis_C=220,
             hours=24, theoretical_MoSe2_g=.048225, powder_mg=30, PVDF_mg=250),
    31: dict(preference="figure_by_series", approximate_TC_residual=.40,
             prose_removal_gt_pct=65, dark_baseline="UNKNOWN", fig8c_time_unit="UNVERIFIED"),
    33: dict(sunlight_min=45, removal_pct=dict(MB=96,CV=95,EBT=99),
             effluent=dict(minutes=60,removal_pct=36), SI_conditions="UNVERIFIED",
             table_preference="Table 4 for comparison only, Case35 retains both"),
    35: dict(effluent_pH=[5.4,6.52], colour=["Bright Yellow","Light Yellow"],
             sampling_time="UNVERIFIED", pooling="WITHHELD"),
    38: dict(SI_author_fit_min_inv={"NaNbO3":.0005,"P25":.0098,"NaNbO3/MoS2":.045,"NaNbO3/BiVO4":.021},
             SI_table="S3", independent_replicates="NOT_ESTABLISHED"),
    40: dict(curated_composite_RhB_pct=88.69, minutes=210, origin="RESEARCHER_HARMONIZED",
             alternatives=[[88.6,210],[88.69,200]], pure_BiFeO3_pct=21.03,
             same_run="UNRESOLVED", pooling="WITHHELD"),
    41: dict(product="NH4+", controls=["Ar","dark ultrasound"], isotope_validation="NOT_REPORTED",
             contamination_validation="NOT_REPORTED", calibration="UNVERIFIED"),
    42: dict(order=["MoS2","g-C3N4","PbTiO3"], UPS_eV=[4.70,3.97,3.66],
             flat_band_V_AgAgCl=[-.29,-1.28,-1.61], author_CB_eV=[-.09,-1.08,-1.41],
             author_VB_eV=[1.88,1.57,1.41], evidence="CASES 41-42 - FINAL!D6:D10"),
    43: dict(protocol="general H2", GC="SP-2100", column="13X", detector="TCD", carrier="N2",
             aliquot_mL=.5, interval_min=60, reactor_mL=250, catalyst_mg=20, TEOA_pct=10,
             liquid_mL=100, EY_mg=50, purge_min=40, Xe_W=300, cutoff_gt_nm=420,
             AQE_max_pct=3.68, wavelength_nm=475, calibration="UNVERIFIED", pH10_scope="optimum only"),
    44: dict(author_CB_VB_Eg_eV={"LaNiO3":[-.1,2.44,2.54],"MoS2":[-.04,2.04,1.92]},
             arithmetic_check_MoS2_eV=[.04,1.96], printed_sign="-", check_sign="+"),
    49: dict(catalyst_mg=50, liquid_mL=100, vitamin_C_M=.3, Xe_W=300, distance_cm=10,
             nominal_Pt_wt_pct=3, evacuation_min=30, GC="7900", carrier="N2", AQE_nm=[350,600],
             unknown=["detector","calibration","Pt deposition and actual loading","temperature","pH","irradiance"]),
    50: dict(author_CB_VB_NHE={"CaTiO3":[-.19,3.37],"MoS2":[-.42,1.46]}, spurious_material="Bi12O17Cl2"),
    51: dict(SI_page=4, ternary_feed_mg=dict(CdS=100,MoS2=6,BNO=3.6),
             nominal_feed_pct=dict(CdS=91.2408759,MoS2=5.4744526,BNO=3.2846715),
             SI_claim_pct=5, main_claim_pct=6, denominator="UNRESOLVED"),
    52: dict(text_h=40, approximate_plot_extent_h=70, cycles=5, decreased=[2,3],
             replenished_cycles=[4,5], added_lactic_acid_mL=3, pooled_retention="WITHHELD"),
    54: dict(oxide=dict(nitrate_M=.1,NaOH_M=1,pH=11,stir_h=4,dry_C=80,calcine_C=500,calcine_h=4),
             composite=dict(water_mL=20,molybdate_dihydrate_mmol=1,thiourea_mmol=5,
                            stir_min=30,hydrothermal_C=220,hours=24,dry_C=80,dry_h=12),
             loading="UNKNOWN", atmosphere="NOT_REPORTED"),
    55: dict(regime="H2O2-assisted visible MB conversion", approximate_pct=98, H2O2_uL=75,
             minutes=20, temperature_C=50,pH=5,catalyst_mg=3,liquid_mL=20,MB_mg_L=20,
             approximate_controls_pct=dict(dark=35,no_peroxide=0)),
    56: dict(electron="MoS2 -> nominal CeCoO3",hole="nominal CeCoO3 -> MoS2", conflicting_conclusion=True),
    58: dict(minutes=50, MB_removal_pct={"blank":94.6,"IPA":69.5,"EDTA-2Na":57.3,"BQ":34.2},
             doses="NOT_REPORTED", pathway_fraction="WITHHELD",
             approximate_inactivation_pct={"E. coli":99.99,"S. aureus":99.99}),
    59: dict(electron="LaCoO3 -> MoS2", hole="MoS2 -> LaCoO3",HER="PROPOSED_ONLY"),
    60: dict(XPS_Fig2=dict(d="O 1s",e="Mo 3d",f="S 2p"), caption_conflict=True,
             PL_excitation_nm=450, PL_emission_nm=390, Mo_assignments="UNVERIFIED",
             FTIR_unverified=["C-H/CoO6","C=S"]),
    64: dict(SI_unverified=["S1-S3 tables","S1-S9 figures"], SI_only_reuse="WITHHELD"),
    65: dict(anaerobic_TC_pct=dict(blank=76.97,IPA=57,TEOA=52.28,BQ=70.26),
             EPR="oxygenated", retained_electron="PbTiO3 CB",retained_hole="MoS2 VB",
             author_Eg_CB_VB_work_eV=dict(PbTiO3=[2.82,-1.41,1.41,3.66],MoS2=[1.97,-.09,1.88,4.7])),
    66: dict(RhB_mg_L=[3,5,7,9],author_k_min_inv=[.0075,.017,.024,.0072],
             exact_removal_pct="NOT_REPORTED", trend_conflict=True),
    67: dict(parent_CB_VB_NHE=dict(SrTiO3=[-.30,2.90],MoS2=[-.57,1.17]),
             Eg_eV={"SrTiO3":3.2,"SrTiO3-x":2.9,"MoS2":1.74,"heterostructure":2.45}),
    68: dict(regimes=["light","ultrasound","combined"],catalyst_mg=5,RhB_mg_L=20,
             liquid_mL=25,dark_min=60, cleaner="KQ-500DE", combined_MB10_pct=95.2,
             minutes=60,k_min_inv=.05289, PEC_settings_transfer="FORBIDDEN", spectrum="NOT_REPORTED",
             acoustic_power="NOT_REPORTED",frequency="NOT_REPORTED"),
    69: dict(RhB_removal_pct={"VC":48.7,"EDTA-2Na":60.7}, graphical_only=["TBA","AgNO3"],
             doses="UNKNOWN", ROS_yields="WITHHELD"),
    70: dict(hours=3, cumulative_umol_g=dict(ultrasound=3860.54,combined=8623.47),
             combined_rate_umol_g_h=2874.49,catalyst_mg=5,TEOA_mL_solution=100,temperature_C=20,
             N2_min=30,GC="9700II",TEOA_concentration="UNKNOWN", overall_splitting="NOT_ESTABLISHED"),
    71: dict(SI_unverified=["S2-S9 figures","S1 comparison"],SI_only_reuse="WITHHELD"),
    72: dict(material="MoSe2/BaTiO3", source_tau1_tau2_avg_ns={"BT":[.53,3.41,5.86],"MSe/BT":[1.48,2.66,1.55]},
             method="SOURCE_REPORTED_METHOD_NOT_REPRODUCED",current_bias_V_SCE=.5,
             open_circuit_current=False),
    73: dict(membrane="MoSe2/BaTiO3@PVDF", H2_umol_g_h=dict(combined=1220.6,light=386,ultrasound=187.7),
             activity_pct_12h=94.4, radicals_uM_30min=dict(superoxide=98.8,hydroxyl=48.2), SI="UNVERIFIED"),
    74: dict(order=["LaCoO3","MoS2"],cited_CBM_eV=[-.16,-.73],VBM_eV=[2.54,.92],Eg_eV=[2.78,1.68],
             check_CBM_eV=[-.24,-.76],variant_MoS2_Eg_eV=1.65,
             BET_m2_g={"LaCoO3":16.489,"MoS2":40.978,"LM-1":14.364,"LM-3":13.73},
             BJH_area_use="REJECTED", direct_Z="AUTHOR_CLAIM_ONLY"),
    75: dict(LM3_dyes=["MB","CV","EBT"], cycles=10, minutes_per_cycle=45, degradation_gt_pct=90,
             recovery=["filter","water wash","dry"], post_cycle_aggregation=True,
             scavenger_mM=dict(IPA=2,BQ=2,EDTA=2), ambiguous_pct=dict(IPA=25,BQ=33)),
    77: dict(metric="APPLIED_BIAS_PEC_EFFICIENCY",source_label="STH efficiency",
             bias_V_AgAgCl=-.35,Na2SO4_M=.5,minutes=90,reported_umol_h=61,
             approximate_gas_umol_h=44, approximate_Faraday_umol_h=61, direct_rate="WITHHELD"),
    79: dict(scan_mV_s=20,volts_AgAgCl=-1,approximate_mA_cm2={"NaNbO3/MoS2":4.54,
             "NaNbO3/BiVO4":3.56,"MoS2":1.08,"BiVO4":.74},Mott_Schottky_kHz=1,
             Na2SO4_M=.5,PEC_Xe_W=150,area="NOT_REPORTED",counter="UNKNOWN",substrate="UNKNOWN"),
    81: dict(carbon_interlayers="AUTHOR_INFERRED",SrCO3="SZO reference only",
             XPS_basis="surface_states",bulk_fractions="UNKNOWN"),
    83: dict(MO_degradation_pct=99.81,UV_min=60, MO_mg_L=30,volume_mL=250,catalyst_g=.30,
             derived_g_L=1.2, UV_W=100,peak_nm=365,dark_min=30,sampling_min=15,aliquot_mL=5,
             Fig6_caption_axis_min=[90,75],Fig8_min=[50,60],replicates="UNKNOWN"),
    87: dict(order=["BiFeO3","MoS2"],cited_CB_V_NHE=[.60,-.08],author_VB=[2.58,2.02],
             electron="TMD -> PSK",hole="PSK -> TMD", scavenger_doses="UNKNOWN"),
    89: dict(inferred_sample="CaTiO3(20 wt%)/WS2",minutes_per_cycle=120,
             approximate_C_C0=[.20,.22,.24,.27,.31], approximate_removal_pct=[80,78,76,73,69],
             loss_pp=11,retention_pct=86.25,recovery=["centrifuge","ethanol and water wash","dry"]),
    99: dict(pH=[2,6.8,12.2],RhB_pct=[54,96.88,44],origin=["approximate","Table 2","approximate"],
             MCTO2=["inferred","direct","inferred"],minutes=180,dark_min=30,RhB_mg_L=1,
             catalyst_g=.01,vessel_mL=300,liquid_mL="UNKNOWN",LED_W=15,aliquot_mL=3,UV_vis_nm=554,
             pixel_verification="PENDING",feed_only=[
                 dict(sample=f"MCTO-{i}",precursor_g=m,TAA_g=1.8*m,
                      theoretical_CTO_pct=100*(.1*135.942/74.092)/(.1*135.942/74.092+m*160.07/241.95))
                 for i,m in enumerate([.1,.2,.4,.8],1)], source="CASES 99-100 - FINAL!A22:H32"),
    101: dict(control_removal_pct=96.88, shared_by=[101,102,103], inferred_sample="MCTO-2"),
    104: dict(sample="MCTO-2",approximate_removal_pct=[97,96,94,93,92],cycle_min=180,total_min=900,
              loss_pp=5, retention_pct=100*92/97, relative_loss_pct=100*5/97,
              support="stainless steel mesh",recovery="UNKNOWN"),
    118: dict(rate_bases=["absolute","mass normalized derived"], excitation_conflict=["365 nm","5.4 eV"],
              named_mechanism="NOT_ASSIGNED", segment_pooling="FORBIDDEN"),
    119: dict(precedence="direct rates over ratio estimates", shared_trace="Fig5a/c stirring",
              replicate_count="UNKNOWN",error_bar_definition="UNKNOWN",duplicate_stirring="FORBIDDEN"),
    120: dict(dose_authority="Fig.5d",EY_role="sensitizer",band_variants="RETAIN",
              strict_precursor_scope_case=3,alignment_case=44),
    121: dict(author_fit_sample="1%",endpoint_fit_equivalence=False,SI_fit_imputation="FORBIDDEN",
              author_claim="S-scheme",alignment="staggered",source_crosswalk="FLAGGED"),
    122: dict(separate_series=["H2","TC"],reference_rate_case=8,mechanism_case=50),
    123: dict(feed_case=51,stability_case=52,mechanism_case=53,
              unresolved=["loading","irradiance","dosage","reactor","XPS","stability"]),
    124: dict(phase="nominal CeCoO3",mechanism_case=56,regime="H2O2-assisted",
              preference="section 3.5 and Fig.10 over conclusion"),
    125: dict(Ta_support="INFERRED_Fig1d",preparation="UNKNOWN",component_pct="UNKNOWN",
              author_claims=["p-n","Schottky"],binary_transfer="Type-II-like",ML_transfer="FORBIDDEN"),
    126: dict(hydrate="ammonium heptamolybdate tetrahydrate",source="Scheme 1",
              composition_case=19, separate_contexts=["water","TC","Pt conditions"],mechanism_case=65),
    127: dict(cycles=4,cycle_min=40,retention_origin="APPROXIMATE",synthesis="Experimental",
              sample_authority="Fig1f",mechanism_case=67),
    128: dict(shell_mass="UNKNOWN",conflicts=["Bragg","PL excitation","potential reference"]),
    129: dict(cycles=4,series_case=80,surface_bulk_transfer="FORBIDDEN",spectral_time="CONFLICTING"),
    130: dict(basis="researcher nominal total mass",weighed_masses="UNKNOWN",
              physical_mixture="SEPARATE",caption_swap=True,mechanism_case=87),
}

PREPARATION = {
    9: dict(product="NaNbO3",NaOH_M=2,CTAB_g=.5,C=130,h=60,Nb2O5_g="NOT_REPORTED"),
    10: dict(product="MoS2",heptamolybdate_tetrahydrate_g=.88,hydroxylamine_HCl_g=.7,
             sodium_sulfide_nonahydrate_g=2.64,C=130,h=12),
    11: dict(product="BiVO4",bismuth_nitrate_pentahydrate_mM=.5,NH4VO3_mM=.5,
             DEG_water="3:1",C=130,h=12),
    12: dict(shell="MoS2",MPA_uL=20,feed=["(NH4)2MoO4·2H2O","Na2S·9H2O"],C=180,h=30,
             shell_loading="NOT_REPORTED"),
    13: dict(shell="BiVO4",MPA_uL="UNVERIFIED",feed=["Bi(NO3)3·5H2O","NH4VO3"],C=180,h=30,
             shell_loading="NOT_REPORTED"),
}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def composition(case, linked, put):
    def sample(prefix, number, label, basis, **fractions):
        key = f"XB{prefix:02}-SAMPLE-{number:04}"
        check(linked(key)["author_sample_label"] == label, "Composition identity "+key)
        check(abs(sum(fractions.values())-100) < .001, "Nominal mass balance")
        put(key, "nominal_composition", dict(wt_pct=fractions, basis=basis, measured=False))

    if case == 1:
        for i,p in enumerate([10,30,50,70,100],5):
            if p == 50:
                values = [66.67,24.37,8.96]
                basis = "recipe 0.30 g CN + 0.15 g MP, 33.33% MP conflicts with label"
            else:
                values = [100-p,p*.7312,p*.2688]
                basis = "assumed label denominator and theoretical MP split"
            sample(6,i,f"{p}% CMP",basis,**dict(zip(["g-C3N4","MoS2","PbTiO3"],values)))
    elif case == 19:
        for i,(p,tmd) in enumerate([(25,18.477),(50,31.191),(100,47.551),(150,57.625)],22):
            sample(3,i,f"{p}% M@Pb","theoretical full recovery, Case126 hydrate evidence, "+
                   ("recipe" if p==50 else "proportional extrapolation"),MoS2=tmd,PbTiO3=100-tmd)
    elif case == 21:
        for i,(ratio,tmd) in enumerate(zip(["1:1","1:2","1:3","2:1","3:1"],
                                           [50,33.33,25,66.67,75]),10):
            sample(1,i,f"MoS2/SrTiO3-x ({ratio})","mass ratio preferred over mole wording",
                   **{"MoS2":tmd,"SrTiO3-x":100-tmd})
    elif case == 28:
        sample(5,9,"MSe/BT","full Se conversion",MoSe2=19.427953,BaTiO3=80.572047)
        sample(5,13,"MSe/BT/PVDF","30 mg powder + 250 mg PVDF",
               MoSe2=2.081566,BaTiO3=8.632719,PVDF=89.285714)
    elif case == 32:
        for i,p in enumerate([20,40,50],1):
            sample(6,24+i,f"LM-{i}","author nominal, not stock molarity",MoS2=p,LaCoO3=100-p)
    elif case == 61:
        for i,p in enumerate([2.5,5,7.5,10],6):
            sample(2,i,f"LM-{p}%","starting feed, full retention assumed",
                   MoS2=100*p/(100+p),LaCoO3=10000/(100+p))
    elif case == 82:
        for i,p in enumerate([1,3,5,7,10],14):
            sample(2,i,f"MS{p}","binary feed excluding carbon and impurities",
                   SrZrO3=100*p/(100+p),MoS2=10000/(100+p))
    elif case == 84:
        for i,p in enumerate([.01,.05,.1,.5,1,3,5],3):
            sample(3,i,f"{p} wt% MoS2/SrTiO3","author total binary mass",SrTiO3=100-p,MoS2=p)
            put(f"XB03-SAMPLE-{i:04}","conditional_feed_check",
                dict(MoS2_pct=100*160.07*p/(87.25*183.484+160.07*p),
                     assumption="complete Mo conversion and SrTiO3 retention"))
    elif case == 130:
        for i,p in enumerate([25,50,75],17):
            sample(5,i,f"{p}% Wt BiFeO3/MoS2","researcher total-mass interpretation",
                   BiFeO3=p,MoS2=100-p)
            put(f"XB05-SAMPLE-{i:04}","alternative_relative_to_TMD_pct",
                dict(BiFeO3=100*p/(100+p),MoS2=10000/(100+p),status="CONDITIONAL_ONLY"))


def toc(case, targets, put):
    pairs = {
        16:[(30,31,96,11.09,"ARS")],18:[(43,44,98.4,16.8,"RhB")],
        33:[(77,78,15.53,.071,"EBT"),(79,80,26.01,.121,"MB"),(81,82,19.07,.18,"CV")],
        35:[(83,84,2593,2053,"Table 4"),(83,85,2593,2059,"prose")],
    }
    prefix,metric,unit = (("XB02","reported_TOC_percent","%") if case in (16,18)
                          else ("XB06","TOC_concentration","ppm"))
    for a,b,start,end,context in pairs[case]:
        first,last = [f"{prefix}-MEASUREMENT-{i:04}" for i in [a,b]]
        x,y = targets[first],targets[last]
        check(x["test_id"] == y["test_id"] and x["sample_id"] == y["sample_id"]
              and all((m["quantity_type"],m["original_unit"],m["value"]) == (metric,unit,v)
                      for m,v in [(x,start),(y,end)]), "TOC parent mismatch")
        put(last,"conditional_TOC_reduction",dict(
            percent=100*(start-end)/start, parents=[first,last], operands=[start,end], unit=unit,
            formula="100*(initial-final)/initial", context=context, assumption="common basis",
            origin="DERIVED_CONDITIONAL", reuse="WITHHELD" if case==35 else "NO_RELEASE_GRANTED"))


def dye_fits(targets, linked, put):
    r2 = [[.9313,.9485,.927],[.9189,.9034,.9538],[.9884,.9207,.9641],
          [.9894,.9851,.9738],[.9959,.9914,.9982]]
    rates = [.0045,.0032,.003,.0154,.0096,.0056,.0158,.072,.0158,.025,.0235,.033,.0281,.0258,.0361]
    removal = [60,45,42,72,53,31,78,72,80,90,83,95,96,95,99]
    for i,rate in enumerate(rates):
        s,j = divmod(i,3)
        dye = ["MB","CV","EBT"][j]
        a,b = [f"XB06-MEASUREMENT-{n+2*i:04}" for n in (37,38)]
        x,y = targets[a],targets[b]
        check(x["test_id"] == y["test_id"] and x["sample_id"] == y["sample_id"] ==
              f"XB06-SAMPLE-{23+s:04}" and linked(x["test_id"])["application"] == dye+" decolorization"
              and (x["value"],x["quantity_type"],x["original_unit"]) == (removal[i],"dye_removal","%")
              and (y["value"],y["quantity_type"],y["original_unit"]) ==
              (rate,"apparent_rate_constant","min−1"), "Dye fit context "+b)
        put(a,"paired_author_fit",b)
        put(b,"author_fit_context",dict(dye=dye,endpoint=a,R2=r2[s][j],R2_unit="dimensionless",
            printed_unit_anomaly="stray rate units in Table 2", origin="AUTHOR_FIT",
            evidence=f"CASES 33-34 - EVIDENCE!{'BCD'[j]}{26+s}", consistency_review=i==7))
        if i==7:
            put(b,"QC_hold","LM-1 CV endpoint conflict, intercept and fit interval unknown")


def record_edits(case, targets, linked):
    edits = []

    def put(key, field, value):
        edits.append((key,field,value))

    composition(case,linked,put)
    if case in (16,18,33,35):
        toc(case,targets,put)
    if case == 3:
        for key,x in targets.items():
            label = x.get("author_sample_label")
            if label and label != "pure MoS2":
                put(key,"strict_La_Ni_scope","1:1 precursor" if label=="LaNiO3-3" else
                    "EXCLUDED: 2:1 loading series, 1:1 hypothesis unverified" if "%" in label else
                    "EXCLUDED: non-1:1 precursor")
    elif case == 5:
        for key,x in targets.items():
            if x["application"] == "LSV":
                put(key,"LSV_electrolyte",dict(solute="Na2SO4",preferred_M=.2,prose_M=.1,
                                                confirmed=False,Pt_role="counter electrode"))
            else:
                check(x["application"]=="photocurrent",key)
                put(key,"photocurrent_bias","NOT_REPORTED")
    elif case == 9:
        for n,label,rate in [(3,"MoS2",.04),(4,"BNO/MoS2",.58)]:
            key = f"XB04-SAMPLE-{n:04}"
            check(linked(key)["author_sample_label"] == label,key)
            put(key,"reviewed_H2_rate",dict(mmol_g_h=rate,origin="researcher editorial attribution",
                                             independent_observation=False))
        put("XB04-SAMPLE-0002","bare_BNO_reference","REJECTED_FOR_0.04")
    elif case == 14:
        for key in targets:
            put(key,"inoculum_basis",dict(source_log10=7,conditional_log10=5.3010,
                                          measured_start="UNVERIFIED",calculation_case=14))
    elif case in (20,89,99,104):
        application,field = {
            20:("coupled three-cycle stability","coupled_cycles"),
            89:("EE2_recycling","EE2_cycles"),
            99:("RhB_pH_comparison","pH_series"),
            104:("RhB_cycling","RhB_cycles"),
        }[case]
        check(len(targets)==1,"Expected a single series")
        key = next(iter(targets))
        check(targets[key]["application"]==application,key)
        put(key,field, GROUP[case] if case!=99 else
            {k:v for k,v in GROUP[99].items() if k not in ("feed_only","source")})
    elif case == 24:
        for i,r in enumerate([.80,.56,.49,.39,.26],1):
            key = f"XB01-MEASUREMENT-{27+i:04}"
            m = targets[key]
            check((m["quantity_type"],m["value"],m["original_unit"],m["time"]) ==
                  ("COD_ratio",r,"dimensionless",dict(value=i*10,unit="min")),key)
            put(key,"COD_reduction",dict(percent=round(100*(1-r),8),minutes=10*i,parent=key,
                                         formula="100*(1-COD/COD0)",origin="DERIVED"))
    elif case == 26:
        for n,t,p,route in [(5,46,95.2,"hydrothermal MB-10"),(7,48,83.9,"mechanical mixture")]:
            key = f"XB04-MEASUREMENT-{n:04}"
            test = f"XB04-TEST-{t:04}"
            m = linked(key)
            check(m["test_id"] == test and targets[test]["sample_id"] == m["sample_id"]
                  and (m["value"],m["original_unit"],m["quantity_type"]) ==
                  (p,"%","RhB_removal_efficiency"),key)
            put(key,"RhB_route",dict(route=route,dark_baseline="UNKNOWN",selected=n==5))
            if n==7:
                put(key,"QC_hold","Mechanical comparison lacks independent synthesis specification")
    elif case == 31:
        for key in targets:
            put(key,"plot_selection",dict(priority="individual figure",dark_baseline="UNKNOWN",
                                           independent_run="NOT_ESTABLISHED",axis_8c="UNVERIFIED"))
    elif case == 36:
        dye_fits(targets,linked,put)
    elif case == 38:
        for n,v in enumerate([43,1.1,42,47,95.2,74.6],45):
            key = f"XB01-MEASUREMENT-{n:04}"
            x = targets[key]
            check((x["value"],x["quantity_type"],x["original_unit"]) ==
                  (v,"pollutant_degradation_efficiency","%"),key)
            put(key,"RhB_assay",dict(catalyst_mg=40,liquid_mL=100,initial_M=1e-5,
                calculated_g_L=.4,Xe_W=300,cutoff_nm=420,dark_min=45,rpm=450,
                monitoring_nm=554,aliquot_mL=1.5,interval_min=[5,10],window_min=80,
                centrifuge_rpm=8000,endpoint_min=60,C0="after dark equilibrium",
                temperature_C="UNKNOWN",irradiance="UNKNOWN",source="SI pp5-6 and Fig.9"))
            if n in (45,50):
                put(key,"alternative_S3_pct",{45:43.1,50:75.6}[n])
    elif case == 40:
        for n,p in [(60,88.6),(63,88.69)]:
            key = f"XB05-MEASUREMENT-{n:04}"
            m = linked(key)
            check((m["test_id"],m["quantity_type"],m["value"]) ==
                  ("XB05-TEST-0077","RhB_decolorization",p),key)
            put(key,"harmonized_endpoint_role","selected at 210 min" if n==63 else "alternative, do not pool")
            if n==63:
                check(m["time"] == dict(value=200,unit="min") and m["original_unit"]=="%",key)
                put(key,"harmonized_time",dict(value=210,unit="min"))
    elif case == 41:
        for key,x in targets.items():
            if "measurement_id" in x:
                check(x["quantity_type"]=="NH4_production_rate",key)
                put(key,"nitrogen_fixation",dict(product="NH4+",isotope_validation="NOT_REPORTED",
                                                  calibration="UNVERIFIED"))
            else:
                check(x["test_role"]=="control",key)
                put(key,"qualitative_control",{"XB06-TEST-0015":"almost no NH4+",
                                               "XB06-TEST-0016":"NH4+ not detected"}[key])
    elif case == 54:
        for i,route in [(1,"oxide"),(2,"composite")]:
            key = f"XB02-SYNTHESIS-{i:04}"
            check(key in targets,key)
            put(key,"reviewed_preparation",GROUP[54][route])
    elif case == 55:
        for n,role in [(1,"optimized visible"),(17,"dark control")]:
            key = f"XB02-TEST-{n:04}"
            condition = targets[key]["condition_id"]
            check(condition in targets and condition == f"XB02-CONDITION-{n:04}",key)
            put(key,"conversion_arm",dict(role=role,assisted_by="H2O2",general_settings="NOT_RUN_SPECIFIC"))
    elif case in (58,69,75):
        prefix,test,additive,names = {
            58:("XB06",27,45,["IPA","EDTA-2Na","BQ"]),
            69:("XB04",49,42,["EDTA-2Na","VC (ascorbic acid)","TBA","AgNO3"]),
            75:("XB06",72,99,["IPA","BQ","EDTA"]),
        }[case]
        for i,name in enumerate(names):
            key = f"{prefix}-TEST-{test+i:04}"
            aid = f"{prefix}-ADDITIVE-{additive+2*i:04}"
            a = linked(aid)
            check(key in targets and (a["test_id"],a["name"])==(key,name),aid)
            put(key,"trapping_arm",dict(additive=aid,name=name,dose_mM=2 if case==75 else "UNKNOWN",
                species_fraction="NOT_ESTABLISHED",figure_only=case==69 and i>=2))
        if case==75:
            for n in (64,65,66):
                key = f"XB06-TEST-{n:04}"
                check(key in targets and targets[key]["application"].endswith("cycling"),key)
                put(key,"cycling_lower_bound",dict(operator=">",percent=90,cycles=10,minutes_each=45))
            for n,v in [(86,25),(87,33)]:
                key = f"XB06-MEASUREMENT-{n:04}"
                check(linked(key)["value"]==v and linked(key)["test_id"]==f"XB06-TEST-{n-14:04}",key)
                put(key,"QC_hold","Inhibition versus residual degradation unresolved without Fig.S7")
    elif case == 60:
        for i,technique,field,value in [
                (4,"DRS/PL","reported_PL_nm",dict(excitation=450,emission=390,ordering="FLAGGED")),
                (5,"XPS","selected_Fig2_panels",GROUP[60]["XPS_Fig2"]),
                (8,"FTIR author assignments","unverified_assignments",GROUP[60]["FTIR_unverified"])]:
            key = f"XB02-CHARACTERIZATION-{i:04}"
            check(targets[key]["technique"]==technique,key)
            put(key,field,value)
    elif case == 66:
        for i,(c,k) in enumerate(zip(GROUP[66]["RhB_mg_L"],GROUP[66]["author_k_min_inv"]),24):
            key = f"XB01-MEASUREMENT-{i:04}"
            m = linked(key)
            check((m["test_id"],m["quantity_type"],m["value"],m["original_unit"]) ==
                  (f"XB01-TEST-{i+23:04}","apparent_rate_constant",k,"min^-1"),key)
            put(key,"Fig6b_fit",dict(initial_RhB_mg_L=c,author_k_min_inv=k,
                                      exact_removal_pct="NOT_REPORTED"))
    elif case in (49,68,79,83):
        application,fields = {
            49:("sacrificial H2 evolution",["catalyst_mg","liquid_mL","vitamin_C_M","Xe_W",
                "distance_cm","nominal_Pt_wt_pct","evacuation_min","GC","carrier","unknown"]),
            68:("RhB degradation",["catalyst_mg","RhB_mg_L","liquid_mL","dark_min","PEC_settings_transfer",
                                   "spectrum","acoustic_power","frequency"]),
            79:("PEC LSV photocurrent",["scan_mV_s","Na2SO4_M","PEC_Xe_W","area","counter","substrate"]),
            83:("UV MO photodegradation",["MO_mg_L","volume_mL","catalyst_g","derived_g_L","UV_W",
                                         "peak_nm","dark_min","sampling_min","aliquot_mL"]),
        }[case]
        for key,x in targets.items():
            check(x["application"]==application,key)
            put(key,"shared_protocol",dict(scope="paper_general",
                                            parameters={k:GROUP[case][k] for k in fields}))
    elif case == 70:
        for n,test,v in [(10,55,3860.54),(11,58,8623.47),(12,58,2874.49)]:
            key = f"XB04-MEASUREMENT-{n:04}"
            m = linked(key)
            metric = "H2_evolution_rate" if n==12 else "mass_normalized_H2_amount"
            check(m["test_id"] in targets and m["test_id"]==f"XB04-TEST-{test:04}"
                  and m["quantity_type"]==metric and m["value"]==v and
                  m["time"]==dict(value=3,unit="h"),key)
            put(key,"H2_report",dict(regime="ultrasound" if test==55 else "combined",
                basis="hourly" if n==12 else "cumulative",hours=3,origin="AUTHOR_REPORTED"))
    elif case == 77:
        put("XB01-TEST-0095","efficiency_metric","APPLIED_BIAS_PEC_EFFICIENCY")
    elif case == 76:
        for n,recipe in PREPARATION.items():
            key = f"XB01-SYNTHESIS-{n:04}"
            check(key in targets,key)
            put(key,"reviewed_preparation",recipe)
    elif case == 80:
        put("XB02-TEST-0084","standalone_MB",dict(within_min=80,percent=99.7,figure="5a"))
        put("XB02-TEST-0088","recycling_MB",dict(first_pct=97.3,fourth_pct=95.5,figure="5b",
                                                 pooling="WITHHELD",recovery="NOT_REPORTED"))
        for i,v in enumerate([99.7,97.3,95.5],47):
            key = f"XB02-MEASUREMENT-{i:04}"
            m = linked(key)
            test = "XB02-TEST-0084" if i==47 else "XB02-TEST-0088"
            check(test in targets and m["test_id"]==test and m["value"]==v,key)
            put(key,"series_context",dict(figure="5a" if i==47 else "5b",
                time_basis="within 80 min" if i==47 else "per-cycle conditions unconfirmed",
                independent_replicate="NOT_ESTABLISHED"))
    elif case == 88:
        put("XB05-SAMPLE-0018","preparation_identity","sonicated composite")
        put("XB05-SAMPLE-0020","preparation_identity","physical mixture")
    elif case in (101,102,103):
        n,name,v = {101:(55,"EDTA",63.14),102:(58,"t-BuOH",73.42),
                    103:(61,"p-benzoquinone",48.35)}[case]
        key = f"XP16-TESTS-{case-80:04}"
        aid = f"XP16-TEST_ADDITIVES-{n:04}"
        a = linked(aid)
        check(key in targets and (a["test_id"],a["name"])==(key,name),aid)
        put(key,"scavenger_removal",dict(sample_inferred="MCTO-2",additive=aid,removal_pct=v,
            source_axis="C/C0",curated_axis="removal fraction",control="CASES 101-103 - FINAL!C2",
            derived_loss_pp=round(96.88-v,2),derived_inhibition_pct=100*(96.88-v)/96.88,
            derived_C_C0=1-v/100,dose="NOT_REPORTED",duration="UNKNOWN",pH="UNKNOWN",
            species_fraction="NOT_ESTABLISHED"))
    return edits

# Restricted outcomes implement a prohibition. Partial outcomes require additional
# evidence for the specific remaining operation, not a second decision on P/Q.
CONSTRAINTS = {
    7: "No sample-level scavenger attribution without sample and loading.",
    12: "No phase-specific MP/CMR mapping without independently indexed phase evidence.",
    26: "Exclude mechanical comparator from quantitative and ML selection.",
    52: "No single stable duration or pooled retention across replenishment.",
    64: "No SI-only reuse without the cited tables and figures.",
    71: "No import of unverified SI-only data.",
    77: "No unbiased efficiency or direct-gas interpretation of the ambiguous rate.",
}
RESIDUAL = {
    5: "LSV methods and prose disagree. 0.2 M is preferred only. Photocurrent bias missing.",
    31: "Figure 8c time units and dark baseline require source verification.",
    34: "Effluent slope unavailable. R2 is not k. Synthetic fits handled by Case36.",
    36: "LM-1 CV fit interval and intercept needed to reconcile printed k with removal.",
    40: "Preserve harmonization but run identity between source series remains unverified.",
    60: "Mo spin/oxidation assignments require independent spectral confirmation.",
    99: "pH extremes lack independent pixel verification and explicit sample identity.",
}


def scope_effect(case, paper, evidence):
    """Separate reviewed context from target-level field edits and model inputs."""
    result = {}
    if case in GROUP:
        result["reviewed_context"] = GROUP[case]
    if case in MECHANISMS:
        system,review,basis,caveat = MECHANISMS[case]
        result["mechanism_review"] = dict(system=system, interpretation=review, basis=basis,
            qualification=caveat, confidence="PROBABLE" if case==85 else "NO_NEW_SCORE",
            disagreement="reversed conclusion" if case==56 else "PRESERVE_SOURCE",
            ml_assignment="NOT_PERFORMED")
    if case in CONSTRAINTS:
        result["restriction"] = CONSTRAINTS[case]
    if case in range(118,131):
        check(evidence and all(x["fields"].get("paper",paper)==paper for x in evidence),
              "Missing or foreign source assertions")
        result["assertions"] = evidence
    return result

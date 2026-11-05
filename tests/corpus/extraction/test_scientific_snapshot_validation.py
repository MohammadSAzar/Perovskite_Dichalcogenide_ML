"""Synthetic checks only; no PDFs or network calls."""
import copy
import importlib.util
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location('pilot_validator', Path(__file__).parents[3] / 'scripts/validate_scientific_extraction.py')
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def fixture():
    p = ['V1']
    return dict(
        papers=[dict(paper_id='P1', document_id='D1', sha256='a'*64, provenance_ids=p)],
        provenance=[dict(provenance_id='V1', paper_id='P1', document_id='D1', pdf_sha256='a'*64, pdf_file_pages=[1])],
        samples=[dict(sample_id='S1', paper_id='P1', provenance_ids=p)],
        conditions=[dict(condition_id='C1', paper_id='P1', condition_scope='direct_test', pH=7, temperature=25, replicate_count=3, irradiance={'value':100, 'unit':'mW/cm2'}, provenance_ids=p)],
        tests=[dict(test_id='T1', sample_id='S1', sample_attribution_status='explicit', paper_id='P1', condition_id='C1', record_semantics='reported_condition_group', provenance_ids=p)],
        test_stimuli=[dict(stimulus_id='L1', test_id='T1', stimulus_type='UV_light', purpose='catalysis', timing_relation='single_active_stage', source='lamp', duration={'value':1, 'unit':'h'}, provenance_ids=p)],
        measurements=[dict(measurement_id='M1', paper_id='P1', sample_id='S1', test_id='T1', quantity_type='hydrogen_evolution_rate', value=2, original_unit='mmol/h', measurement_basis='absolute rate', status='reported', provenance_ids=p)],
    )


@pytest.mark.parametrize('unit,dimension,basis', [
    ('μmol', 'amount', None), ('µmol', 'amount', None), ('umol', 'amount', None),
    ('μmol/h', 'absolute_rate', None), ('µmol h^-1', 'absolute_rate', None),
    ('μmol h⁻¹', 'absolute_rate', None), ('mmol/h', 'absolute_rate', None),
    ('μmol g⁻¹ h⁻¹', 'mass_normalized_rate', 'g'),
    ('µmol g-1 h-1', 'mass_normalized_rate', 'g'),
    ('umol/g/h', 'mass_normalized_rate', 'g'),
    ('mmol g^-1 h^-1', 'mass_normalized_rate', 'g'),
    ('mmol g⁻¹ h⁻¹', 'mass_normalized_rate', 'g'),
    ('μmol cm^-2 h^-1', 'area_normalized_rate', 'cm2'),
    ('µmol cm⁻² h⁻¹', 'area_normalized_rate', 'cm2'),
    ('umol/cm2/h', 'area_normalized_rate', 'cm2'),
    ('mol', 'amount', None), ('mmol', 'amount', None),
    ('mol/h', 'absolute_rate', None),
    ('mmol h⁻¹ g⁻¹', 'mass_normalized_rate', 'g'),
    ('mmol·h⁻¹·g⁻¹', 'mass_normalized_rate', 'g'),
    ('μmol·g⁻¹', 'mass_normalized_amount', 'g'),
    ('μmol/g', 'mass_normalized_amount', 'g'),
    ('µmol g^-1', 'mass_normalized_amount', 'g'),
    ('umol g-1', 'mass_normalized_amount', 'g'),
    ('µmol ⋅ g⁻¹ ⋅ h⁻¹', 'mass_normalized_rate', 'g'),
    ('umol/h/g', 'mass_normalized_rate', 'g'),
    ('umol h^-1 cm^-2', 'area_normalized_rate', 'cm2'),
    ('umol/h/cm^2', 'area_normalized_rate', 'cm2'),
])
def test_hydrogen_unit_spellings_and_no_source_mutation(unit, dimension, basis):
    result = MODULE.recognize_hydrogen_unit(unit)
    assert result['dimension'] == dimension
    assert result['normalization_basis'] == basis
    assert result['time_unit'] == ('h' if dimension.endswith('_rate') else None)
    x = fixture()
    x['measurements'][0].update(original_unit=unit,
        quantity_type={'amount': 'cumulative_H2', 'mass_normalized_amount': 'mass_normalized_H2_amount'}.get(dimension, 'H2_evolution_rate'))
    before = copy.deepcopy(x)
    qc = MODULE.validate(x, '.', False)
    assert not qc['errors']
    assert qc['quantitative_assessments'][0]['quantitative_reuse'] == 'PROVISIONALLY_USABLE'
    assert not qc['quantitative_assessments'][0]['researcher_approved']
    assert x == before


@pytest.mark.parametrize('unit', [None, '', 'μmol/cm2', 'μmol gh',
    'μmol··g⁻¹', 'μmol·', 'μmol g-1 g-1', 'μmol/h/g/h',
    'μmol g h-1', 'μmol/g*h', 'μmol cm-1 h-1', 'μmol/g/h extra',
    'not μmol/h', 'μmol/L/h', 'mA/cm2', 'μmol//h'])
def test_hydrogen_units_reject_ambiguous_or_incompatible(unit):
    assert MODULE.recognize_hydrogen_unit(unit) is None
    x = fixture(); x['measurements'][0]['original_unit'] = unit
    assert MODULE.validate(x, '.', False)['quantitative_assessments'][0]['quantitative_reuse'] == 'WITHHOLD_PENDING_REVIEW'


@pytest.mark.parametrize('quantity,unit', [
    ('cumulative_H2', 'μmol/h'), ('H2_evolution_rate', 'μmol'),
    ('mass_normalized_h2_evolution_rate', 'μmol cm^-2 h^-1'),
    ('area_normalized_h2_evolution_rate', 'μmol g⁻¹ h⁻¹'),
    ('H2_evolution_rate', 'μmol/g'), ('cumulative_H2', 'μmol·g⁻¹'),
    ('mass_normalized_H2_amount', 'μmol/h'),
    ('mass_normalized_H2_amount', 'μmol g⁻¹ h⁻¹'),
    ('mass_normalized_H2_amount', 'μmol'),
    ('mass_normalized_H2_amount', 'μmol cm⁻² h⁻¹'),
    ('mass_normalized_h2_evolution_rate', 'μmol/h'),
    ('area_normalized_h2_evolution_rate', 'μmol/h'),
])
def test_hydrogen_dimensions_are_not_converted(quantity, unit):
    x = fixture(); x['measurements'][0].update(quantity_type=quantity, original_unit=unit)
    result = MODULE.validate(x, '.', False)
    assert any(f['rule_id'] == 'UNIT_DIMENSION' for f in result['findings'])
    assert result['quantitative_assessments'][0]['quantitative_reuse'] == 'WITHHOLD_PENDING_REVIEW'


@pytest.mark.parametrize('blocker', ['conflict', 'attribution', 'missing_evidence'])
@pytest.mark.parametrize('quantity,unit', [('H2_evolution_rate', 'mmol·h⁻¹·g⁻¹'),
    ('mass_normalized_H2_amount', 'μmol·g⁻¹'), ('H2_evolution_rate', 'µmol g-1 h-1')])
def test_recognized_hydrogen_unit_does_not_clear_scientific_blockers(blocker, quantity, unit):
    x = fixture(); m = x['measurements'][0]
    m.update(original_unit=unit, quantity_type=quantity)
    if blocker == 'conflict':
        m.update(status='conflicting_source_assertion', conflict_group='G', not_independent_replicate=True)
    elif blocker == 'attribution':
        m['attribution_status'] = 'unresolved'
    else:
        m['blocking_missing_fields'] = ['gas quantification evidence']
    result = MODULE.validate(x, '.', False)['quantitative_assessments'][0]
    assert result['quantitative_reuse'] == 'WITHHOLD_PENDING_REVIEW'
    assert not result['researcher_approved']


def test_hydrogen_mu_equivalence_preserves_scale():
    assert MODULE.recognize_hydrogen_unit('μmol') == MODULE.recognize_hydrogen_unit('µmol') == MODULE.recognize_hydrogen_unit('umol')
    assert MODULE.recognize_hydrogen_unit('mmol')['amount_unit'] == 'mmol'
    assert MODULE.recognize_hydrogen_unit('μmol')['amount_unit'] == 'umol'


def test_valid_and_wrapped():
    x = fixture()
    assert not MODULE.validate(x, '.', False)['errors']
    assert not MODULE.validate({'complex_paper_extraction': x}, '.', False)['errors']


@pytest.mark.parametrize('case', ['duplicate_id', 'missing_fk', 'wrong_sample', 'provenance', 'timing', 'conflict', 'duplicate_measurement', 'ml_class', 'empty'])
def test_rejects_invalid(case):
    x = fixture()
    if case == 'duplicate_id': x['samples'].append(copy.deepcopy(x['samples'][0]))
    elif case == 'missing_fk': x['tests'][0]['condition_id'] = 'missing'
    elif case == 'wrong_sample': x['measurements'][0]['sample_id'] = 'missing'
    elif case == 'provenance': x['measurements'][0]['provenance_ids'] = []
    elif case == 'timing': x['test_stimuli'][0].update(purpose='pretreatment_only', timing_relation='concurrent')
    elif case == 'conflict': x['measurements'][0]['status'] = 'conflicting_source_assertion'
    elif case == 'duplicate_measurement':
        m = copy.deepcopy(x['measurements'][0]); m['measurement_id'] = 'M2'; x['measurements'].append(m)
    elif case == 'ml_class': x['mechanism_claims'] = [dict(claim_id='K1', author_mechanism_claim='claim', reviewed_mechanism_label='z_scheme', ChargeTransferClass='mediated_recombination', provenance_ids=['V1'])]
    elif case == 'empty': x = {}
    assert MODULE.validate(x, '.', False)['errors']


def test_hash_failure(tmp_path):
    x = fixture(); p = tmp_path / 'input.txt'; p.write_text('original')
    x['source_manifest'] = [dict(path='input.txt', sha256='0'*64)]
    assert any('hash mismatch' in e for e in MODULE.validate(x, tmp_path)['errors'])


def assess(x):
    return MODULE.validate(x, '.', False)


def test_advisory_positive_and_no_mutation():
    x = fixture(); before = copy.deepcopy(x); r = assess(x)
    assert r['quantitative_assessments'][0]['quantitative_reuse'] == 'PROVISIONALLY_USABLE'
    assert not r['quantitative_assessments'][0]['researcher_approved']
    assert r['physical_run_total'] is None and r['known_evidenced_physical_runs'] == 0
    assert r['test_rows_with_unestablished_run_identity'] == 1
    assert x == before


@pytest.mark.parametrize('case,rule', [
    ('doc', 'STRUCTURE'), ('run', 'UNSUPPORTED_RUN_ID'), ('replicate', 'UNSUPPORTED_REPLICATES'),
    ('prep', 'PREPARATION_AS_CATALYSIS'), ('irradiance', 'POWER_AS_IRRADIANCE'),
    ('blank', 'BLANK_CATALYST_MASS'), ('volume', 'VOLUME_BASIS'),
    ('concurrency', 'CONCURRENCY'), ('conflict_replica', 'CONFLICT_AS_REPLICATE'),
    ('additive', 'ADDITIVE_AS_COMPONENT'), ('units', 'UNIT_DIMENSION'),
    ('formula', 'FORMULA_INFERENCE'), ('nominal', 'NOMINAL_AS_MEASURED'),
])
def test_scientific_semantic_errors(case, rule):
    x = fixture()
    if case == 'doc': x['provenance'][0]['document_id'] = 'wrong'
    elif case == 'run': x['tests'][0]['physical_run_id'] = 'RUN1'
    elif case == 'replicate': x['tests'][0]['independent_replicate_count'] = 2
    elif case == 'prep': x['test_stimuli'][0].update(stimulus_type='ultrasound', stage='synthesis')
    elif case == 'irradiance': x['test_stimuli'][0]['irradiance'] = dict(value=300, unit='W', basis='lamp_rating')
    elif case == 'blank':
        x['tests'][0].update(sample_id=None, sample_attribution_status='no_catalyst_control'); x['conditions'][0]['catalyst_mass'] = dict(value=10, unit='mg'); x['measurements'] = []
    elif case == 'volume': x['conditions'][0]['solution_volume'] = dict(value=300, unit='mL', basis='reactor_capacity')
    elif case == 'concurrency': x['test_stimuli'][0].update(timing_relation='concurrent', concurrent_group='G')
    elif case == 'conflict_replica': x['measurements'][0].update(status='conflicting_source_assertion', conflict_group='C', not_independent_replicate=True, is_replicate=True)
    elif case == 'additive': x['test_additives'] = [dict(additive_id='A1', test_id='T1', role='sacrificial_electron_donor', structural_component=True, provenance_ids=['V1'])]
    elif case == 'units': x['measurements'][0]['original_unit'] = '%'
    elif case == 'formula': x['material_components'] = [dict(component_id='CPT1', phase='2H', phase_basis='formula_only', provenance_ids=['V1'])]
    elif case == 'nominal': x['samples'][0].update(measured_loading=2, loading_basis='precursor_ratio')
    r = assess(x)
    assert any(f['rule_id'] == rule and f['severity'] == 'ERROR' for f in r['findings'])


def test_concurrent_and_sequential_are_distinct():
    x = fixture()
    x['test_stimuli'][0].update(timing_relation='concurrent', concurrent_group='G')
    x['test_stimuli'].append(dict(stimulus_id='U1', test_id='T1', stimulus_type='ultrasound', purpose='catalysis', timing_relation='concurrent', concurrent_group='G', provenance_ids=['V1']))
    assert not assess(x)['errors']
    x['test_stimuli'][1].update(purpose='pretreatment_only', timing_relation='sequential', concurrent_group=None, sequence_order=0)
    x['test_stimuli'][0].update(timing_relation='sequential', concurrent_group=None, sequence_order=1)
    assert not assess(x)['errors']


def test_missing_ancillary_conditions_are_not_universal_blockers():
    x = fixture(); x['conditions'][0]['pH'] = None
    r = assess(x)
    assert not r['errors']
    assert r['quantitative_assessments'][0]['quantitative_reuse'] == 'CONDITIONALLY_USABLE'


def test_unknown_propagation_warns_and_does_not_confirm_scope():
    x = fixture(); x['conditions'][0].pop('condition_scope'); x['conditions'][0]['propagated_from_test_id'] = 'T-other'
    r = assess(x)
    assert not r['errors']
    assert any(f['rule_id'] == 'CONDITION_PROPAGATION_NOT_ASSESSABLE' for f in r['findings'])
    assert r['quantitative_assessments'][0]['not_assessable']


@pytest.mark.parametrize('case', ['identity', 'conflict', 'unit', 'blocking_missing'])
def test_withheld_quantitative_associations(case):
    x = fixture()
    if case == 'identity': x['samples'][0]['identity_status'] = 'ambiguous'
    elif case == 'conflict': x['measurements'][0].update(status='conflicting_source_assertion', conflict_group='G', not_independent_replicate=True)
    elif case == 'unit': x['measurements'][0]['original_unit'] = 'min1 (printed)'
    else: x['measurements'][0]['blocking_missing_fields'] = ['normalization mass']
    r = assess(x)
    assert not r['errors']
    assert r['quantitative_assessments'][0]['quantitative_reuse'] == 'WITHHOLD_PENDING_REVIEW'


def test_characterization_is_not_primary_catalytic_target():
    x = fixture(); x['tests'][0]['test_role'] = 'supporting_characterization'; x['measurements'][0]['is_primary_performance'] = True
    r = assess(x)
    assert not r['errors']
    assert r['quantitative_assessments'][0]['quantitative_reuse'] == 'NOT_A_PRIMARY_TARGET'
    assert any(f['rule_id'] == 'TARGET_ROLE_CONFLICT' for f in r['findings'])


def test_accepted_review_blocks_without_editing_snapshot():
    x = fixture(); review = dict(task16_audit=dict(pending_review_triage=[dict(risk_category='P1_BLOCKING_QUANTITATIVE_USE', affected_record_ids=['T1'], original_issue='Known wrong conditions')]))
    r = MODULE.validate(x, '.', False, review_context=review)
    assert r['quantitative_assessments'][0]['quantitative_reuse'] == 'WITHHOLD_PENDING_REVIEW'


def test_historical_code_drift_is_explicit_and_narrow(tmp_path):
    x = fixture(); p = tmp_path / 'scripts/validate_scientific_extraction.py'; p.parent.mkdir(); p.write_text('changed code')
    x['source_manifest'] = [dict(path='scripts/validate_scientific_extraction.py', sha256='0'*64)]
    assert MODULE.validate(x, tmp_path)['errors']
    r = MODULE.validate(x, tmp_path, allow_validator_code_drift=True)
    assert not r['errors'] and any(f['rule_id'] == 'HISTORICAL_CODE_DRIFT' for f in r['findings'])
    p = tmp_path / 'science.json'; p.write_text('{}'); x['source_manifest'] = [dict(path='science.json', sha256='0'*64)]
    assert MODULE.validate(x, tmp_path, allow_validator_code_drift=True)['errors']


def test_known_run_requires_own_evidence_and_not_counted_per_measurement():
    x = fixture(); x['tests'][0].update(record_semantics='physical_run', physical_run_id='R1', physical_run_provenance_ids=['V1'])
    r = assess(x)
    assert r['known_evidenced_physical_runs'] == 1 and r['physical_run_total'] == 1


def test_findings_identify_measurement_not_its_sample():
    r = assess(fixture())
    f = next(f for f in r['findings'] if f['rule_id'] == 'QUANTITATIVE_REUSE')
    assert f['record_id'] == 'M1' and f['paper_id'] == 'P1'


def test_unscoped_pending_review_is_not_assumed_harmless():
    x = fixture(); x['pending_reviews'] = [dict(review_id='REV1', paper_id='P1', issue='Unresolved source issue', provenance_ids=['V1'])]
    r = assess(x)
    assert r['quantitative_assessments'][0]['not_assessable']
    assert r['quantitative_assessments'][0]['quantitative_reuse'] == 'WITHHOLD_PENDING_REVIEW'
    review = dict(task16_audit=dict(pending_review_triage=[dict(review_id='REV1', risk_category='P3_OPTIONAL_ENRICHMENT', affected_record_ids=[])]))
    assert MODULE.validate(x, '.', False, review_context=review)['quantitative_assessments'][0]['quantitative_reuse'] == 'CONDITIONALLY_USABLE'


def test_unassigned_observation_requires_attribution_evidence():
    x = fixture(); x['measurements'][0]['value_origin'] = 'unassigned_source_observation'
    assert any(f['rule_id'] == 'UNSUPPORTED_OBSERVATION_ASSIGNMENT' and f['severity'] == 'ERROR' for f in assess(x)['findings'])


def test_positive_detailed_label_without_ml_class_is_valid():
    x = fixture()
    x['mechanism_claims'] = [dict(claim_id='K1', paper_id='P1', author_mechanism_claim='author claim', reviewed_mechanism_label='z_scheme', confidence='medium', review_status='provisional', ChargeTransferClass=None, provenance_ids=['V1'])]
    before = copy.deepcopy(x)
    assert not assess(x)['errors']
    assert x == before


def test_separate_explicit_ml_approval_is_required():
    x = fixture()
    x['mechanism_claims'] = [dict(claim_id='K1', paper_id='P1', author_mechanism_claim='author claim', reviewed_mechanism_label='type_i', confidence='medium', review_status='reviewed', ChargeTransferClass='type_i', ML_class_approval=dict(status='researcher_approved', reference='synthetic approval'), provenance_ids=['V1'])]
    assert not assess(x)['errors']

import importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location('units_tests',Path(__file__).with_name('test_scientific_units.py'))
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
validator,base=module.validator,module.base
import copy
import pytest

@pytest.mark.parametrize('q,u', [('apparent_rate_constant','min⁻¹'),('fit_R2','dimensionless'),('COD_ratio','1'),('TOC_concentration','ppm'),('COD_removal','%'),('nominal_mass_fraction','wt.%'),('cumulative_H2','μmol'),('H2_evolution_rate','μmol/g/h')])
def test_valid(q,u):
    assert validator.metric_unit_compatibility(q,u) is True

@pytest.mark.parametrize('q,u',[('fit_R2','min^-1'),('COD_ratio','%'),('TOC_concentration','%'),('dye_removal','min^-1'),('apparent_rate_constant','%'),('cumulative_H2','μmol/h'),('dye_removal','wt.%')])
def test_invalid(q,u):
    assert validator.metric_unit_compatibility(q,u) is False
    x=base.fixture();x['measurements'][0].update(quantity_type=q,original_unit=u)
    before=copy.deepcopy(x);r=validator.validate(x,'.',False)
    assert any(f['rule_id']=='METRIC_UNIT_INCOMPATIBLE' for f in r['findings'])
    assert x==before

def test_fit_role_and_unknown():
    x=base.fixture();x['measurements'][0].update(quantity_type='fit_R2',original_unit='1',is_primary_performance=True)
    r=validator.validate(x,'.',False)
    assert r['quantitative_assessments'][0]['quantitative_reuse']=='NOT_A_PRIMARY_TARGET'
    assert any(f['rule_id']=='TARGET_ROLE_CONFLICT' for f in r['findings'])
    assert validator.metric_unit_compatibility('unknown_metric','%') is None

def test_ratio_above_one_and_embedded_fit():
    x=base.fixture();x['measurements'][0].update(quantity_type='COD_ratio',original_unit='dimensionless',value=1.2)
    assert not validator.validate(x,'.',False)['errors']
    x['measurements'][0].update(quantity_type='apparent_rate_constant',original_unit='min^-1',value=.0281,fit_R2=.712)
    assert validator.validate(x,'.',False)['quantitative_assessments'][0]['quantitative_reuse']=='PROVISIONALLY_USABLE'

@pytest.mark.parametrize('unit',['µA cm–2','mA cm−2','mA·cm−2'])
def test_accepted_current_spellings(unit):
    assert validator.metric_unit_compatibility('photocurrent_density',unit) is True

def test_explicit_embedded_unit_does_not_change_parent():
    x=base.fixture();m=x['measurements'][0]
    m.update(quantity_type='apparent_rate_constant',original_unit='min^-1',fit_R2=.712,fit_R2_unit='min^-1')
    before=copy.deepcopy(x);r=validator.validate(x,'.',False)
    assert any(f['rule_id']=='EMBEDDED_R2_UNIT_ANNOTATION' for f in r['findings'])
    assert not r['errors'] and x==before
    m['blocking_missing_fields']=['assay'];r=validator.validate(x,'.',False)
    assert r['quantitative_assessments'][0]['quantitative_reuse']=='WITHHOLD_PENDING_REVIEW'

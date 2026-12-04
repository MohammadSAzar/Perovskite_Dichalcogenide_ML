import copy
import importlib.util
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location('baseline_tests', Path(__file__).with_name('test_scientific_snapshot_validation.py'))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
validator = base.MODULE


@pytest.mark.parametrize('unit,category', [
    ('min^-1','inverse_time'),('min−1','inverse_time'),('min⁻¹','inverse_time'),
    ('h^-1','inverse_time'),('h⁻¹','inverse_time'),('ppm','concentration'),
    ('mg/L','concentration'),('g/L','concentration'),('µg/L','concentration'),
    ('μg/L','concentration'),('ug/L','concentration'),('dimensionless','dimensionless'),
    ('1','dimensionless'),('C/C0','concentration_ratio'),('COD/COD0','COD_ratio'),
    ('C/C₀','concentration_ratio'),('%','percent'),('wt.%','weight_percent'),
    ('wt%','weight_percent'),('μmol/h','molar'),('µmol g⁻¹ h⁻¹','molar'),
])
def test_recognition_preserves_source(unit,category):
    result=validator.recognize_scientific_unit(unit)
    assert result['category']==category
    assert result['original_unit']==unit
    assert 'converted_value' not in result


@pytest.mark.parametrize('unit',[None,'','unknown','min','min^-2','mg//L','ppm/h','%/h','C/C','1 or %','mmol/g/h extra'])
def test_unknown_units(unit):
    assert validator.recognize_scientific_unit(unit) is None


def test_ppm_is_not_mass_per_volume():
    assert validator.recognize_scientific_unit('ppm')['dimension'] != validator.recognize_scientific_unit('mg/L')['dimension']


@pytest.mark.parametrize('blocker',[None,'conflict','missing'])
def test_recognition_is_not_scientific_approval(blocker):
    x=base.fixture();m=x['measurements'][0]
    m.update(quantity_type='TOC_concentration',original_unit='ppm',value=2053)
    if blocker=='conflict':m['status']='conflicting_source_assertion'
    if blocker=='missing':m['blocking_missing_fields']=['assay basis']
    before=copy.deepcopy(x)
    result=validator.validate(x,'.',False)
    assessment=result['quantitative_assessments'][0]
    assert assessment['quantitative_reuse']==('CONDITIONALLY_USABLE' if blocker is None else 'WITHHOLD_PENDING_REVIEW')
    assert not assessment['researcher_approved']
    assert x==before
    assert any(f['rule_id']=='METRIC_COMPATIBILITY_NOT_ASSESSED' for f in result['findings'])

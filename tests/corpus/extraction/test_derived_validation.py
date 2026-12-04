import copy
import pytest
from psk_tmd.corpus.extraction.derived_validation import validate_derivation

def example(toc=False):
    context=dict(paper_id='P',sample_id='S',test_id='T',assay_id='A',normalization_basis='same assay',provenance_ids=['V'])
    p=dict(context,measurement_id='I',quantity_type='COD_ratio',original_unit='dimensionless',value=.26)
    out=dict(context,measurement_id='O',quantity_type='COD_removal',original_unit='%',value=74,
             derivation=dict(formula_id='cod_reduction',version='1',parent_ids=['I'],assumptions=['Matched COD reference'],decimal_places=2,review_status='conditional'))
    parents=[p]
    if toc:
        p.update(quantity_type='TOC_concentration',original_unit='ppm',value=2593)
        parents.append(dict(p,measurement_id='F',value=2053))
        out.update(quantity_type='TOC_removal',value=20.83)
        out['derivation'].update(formula_id='toc_reduction',parent_ids=['I','F'])
    return out,parents

@pytest.mark.parametrize('toc',[False,True])
def test_valid_and_immutable(toc):
    o,p=example(toc);before=copy.deepcopy((o,p));r=validate_derivation(o,p)
    assert r['status']=='CONDITIONALLY_VALID'
    assert not r['researcher_approved'] and not r['ml_eligible']
    assert (o,p)==before

@pytest.mark.parametrize('problem',['zero','missing','sample','test','assay','unit','formula','basis','conflict','arithmetic','provenance','cycle','legacy'])
def test_reject(problem):
    o,p=example(True)
    if problem=='zero':p[0]['value']=0
    if problem=='missing':o['derivation']['parent_ids'][0]='absent'
    if problem in ['sample','test','assay']:p[1][problem+'_id']='other'
    if problem=='unit':o['original_unit']='ppm'
    if problem=='formula':o['derivation']['formula_id']='eval'
    if problem=='basis':p[1]['normalization_basis']='different'
    if problem=='conflict':p[1].update(value=2059,status='conflicting_source_assertion')
    if problem=='arithmetic':o['value']=99
    if problem=='provenance':p[0]['provenance_ids']=[]
    if problem=='cycle':p[0]['derived']=True
    if problem=='legacy':o['derivation']='Author fitted kinetic constant, not removal'
    assert validate_derivation(o,p)['status']!='CONDITIONALLY_VALID'

def test_other_formulas():
    o,p=example();o['quantity_type']='dye_removal';o['derivation']['formula_id']='concentration_removal';p[0]['quantity_type']='C/C0'
    assert validate_derivation(o,p)['status']=='CONDITIONALLY_VALID'
    o,p=example(True);o['quantity_type']='relative_loss_percent';o['derivation']['formula_id']='relative_cycling_loss'
    assert validate_derivation(o,p)['status']=='CONDITIONALLY_VALID'

"""Independent numerical/geometry cases plus read-only local-PDF regression."""
import copy
import hashlib
import importlib.util
from pathlib import Path

import pymupdf
import pytest

from psk_tmd.corpus.extraction.evidence import AxisCalibration, GraphReading, SourceLocation
from psk_tmd.corpus.extraction.pdf_evidence import (
    parse_number, region_text, extract_table, figure_annotation,
    text_figure_assertion, linear_coordinate, digitize_point, discover_tables,
)


@pytest.mark.parametrize('spelling,value', [('0',0),('0.0281',.0281),('−2.5',-2.5),
    ('1.4 × 10⁻³',.0014),('2.1e-3',.0021),('2×10^2',200),('3.2 × 10−2',.032)])
def test_numeric_spelling(spelling,value):
    assert parse_number(spelling)==pytest.approx(value)


@pytest.mark.parametrize('spelling',[None,'','1,5','1,000','0.5 0.6','NaN','1e999','<0.1','5%'])
def test_ambiguous_numeric_is_not_zero(spelling):
    assert parse_number(spelling) is None


@pytest.fixture
def pdf(tmp_path):
    path=tmp_path/'local.pdf'
    with pymupdf.open() as doc:
        p=doc.new_page(width=400,height=400)
        for xy,text in [((20,20),'Table 1 Example'),((20,50),'Material'),((105,50),'Rate (min^-1)'),
                        ((20,80),'Alpha'),((110,80),'0'),((20,110),'Beta'),
                        ((20,140),'* Estimated'),((20,200),'R2 = 0.7120'),
                        ((20,240),'Figure 2: rate constant 0.03 min^-1'),
                        ((20,270),'Figure 3: ratio 0.26.')]:
            p.insert_text(xy,text,fontsize=10)
        doc.save(path)
    return SourceLocation(paper_id='P',document_id='D',document_version='synthetic test',
        pdf_path=str(path),pdf_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),pdf_file_page=1,
        section=None,table_id=None,figure_id='Figure 2',panel_id='a',caption_reference=None,
        footnote_references=[],source_description='Independent edge-case PDF fixture')


def layout():
    return dict(table_id='Table 1',id_prefix='SYN',caption_box=[10,5,300,25],confirmation='fixture geometry',
        footnote_boxes=[[15,125,200,145]],rows=[dict(label_box=[15,y,90,y+25],label_role='sample',cells=[
            dict(box=[100,y,200,y+25],header_box=[100,35,210,55],header_contains='Rate',
                 header_path=['Rate'],mode='number',metric='apparent_rate_constant',unit='min^-1')])
            for y in [65,95]])


def test_simple_table_zero_missing_footnote_and_no_mutation(pdf):
    plan=layout();before=copy.deepcopy(plan);raw=Path(pdf.pdf_path).read_bytes()
    result=extract_table(pdf,plan)
    assert [x.numeric_value for x in result.observations]==[0,None]
    assert result.observations[0].original_unit=='min^-1'
    assert result.observations[1].original_displayed_value==''
    assert result.observations[0].source.footnote_references==['* Estimated']
    assert result.observations[0].original_sample_label=='Alpha'
    assert result.observations[0].candidate_links==[]
    assert plan==before and Path(pdf.pdf_path).read_bytes()==raw


@pytest.mark.parametrize('error',['header','logical_header','boundary','overlap','confirmation','caption'])
def test_invalid_layout_never_shifts_values(pdf,error):
    plan=layout();cell=plan['rows'][0]['cells'][0]
    if error=='header':cell['header_contains']='Wrong'
    if error=='logical_header':cell['header_path']=['R2']
    if error=='boundary':cell['box'][0]=112
    if error=='overlap':plan['rows'][0]['cells'].append(copy.deepcopy(cell))
    if error=='confirmation':plan['confirmation']=''
    if error=='caption':plan['table_id']='Table 99'
    result=extract_table(pdf,plan)
    assert result.reviews
    assert sum(o.numeric_value==0 for o in result.observations)<=(1 if error=='overlap' else 0)


def test_no_detection_is_visible(pdf):
    result=discover_tables(pdf)
    assert result['status']=='REVIEW_REQUIRED'


def test_printed_fit_is_not_rate_and_unconfirmed_raster_is_rejected(pdf):
    result=figure_annotation(pdf,[15,185,180,205],'FIT')
    assert len(result.observations)==1
    obs=result.observations[0]
    assert obs.metric_type=='fit_R2' and obs.original_unit is None
    assert obs.numeric_value==.712 and obs.evidence_kind=='figure_label_numeric'
    assert not figure_annotation(pdf,[15,280,180,300],'BAD',confirmed_transcription='R2=0.9').observations


def test_narrative_needs_explicit_unique_figure_link(pdf):
    args=dict(figure_mention='Figure 2',number_text='0.03',metric='apparent_rate_constant',unit='min^-1',conflicts=['Source disagreement retained'])
    result=text_figure_assertion(pdf,[15,225,300,245],'TEXT',**args)
    assert result.observations[0].modality=='text'
    assert result.observations[0].conflicts==['Source disagreement retained']
    args['figure_mention']='Figure 9'
    assert not text_figure_assertion(pdf,[15,225,300,245],'TEXT',**args).observations
    ratio=text_figure_assertion(pdf,[15,255,300,275],'RATIO',figure_mention='Figure 3',
        number_text='0.26',metric='COD/COD0',unit=None)
    assert ratio.observations[0].numeric_value==.26
    assert not text_figure_assertion(pdf,[15,255,300,275],'BAD',figure_mention='Figure 3',
        number_text='0.2',metric='COD/COD0',unit=None).observations


def axis(**overrides):
    d=dict(metric='C/C0',original_unit='dimensionless',scale='linear',
        pixel_reference_points=[100,0],value_reference_points=[0,1],displayed_limits=[0,1])
    d.update(overrides);return AxisCalibration(**d)


def test_linear_inverted_axis_independent_math():
    assert linear_coordinate(axis(),75)==.25
    assert linear_coordinate(axis(pixel_reference_points=[20,120],value_reference_points=[0,20],displayed_limits=[0,20]),45)==5


@pytest.mark.parametrize('changes,pixel',[({'scale':'logarithmic'},50),({'scale':'unknown'},50),
    ({'original_unit':None},50),({'pixel_reference_points':None},50),
    ({'pixel_reference_points':[0,0]},50),({'displayed_limits':None},50),
    ({},101),({},float('nan'))])
def test_unsupported_axes_are_not_linear_guesses(changes,pixel):
    with pytest.raises(ValueError):linear_coordinate(axis(**changes),pixel)


def reading(pdf):
    with pymupdf.open(pdf.pdf_path) as doc:
        image=doc[0].get_pixmap(matrix=pymupdf.Matrix(2,2)).tobytes('png')
    return GraphReading(image_sha256=hashlib.sha256(image).hexdigest(),render_description='Full page scale2 PNG',
        x_axis=axis(metric='time',original_unit='min',pixel_reference_points=[0,100],value_reference_points=[0,20],displayed_limits=[0,20]),
        y_axis=axis(),series_label='independently identified data',series_identity_evidence='One explicit series',
        point_pixels=[50,75],error_bars='not_assessable',uncertainty_description='1pixel coordinate error')


def test_digitized_estimate_not_reported_or_derived_removal(pdf):
    r=reading(pdf);before=r.model_dump()
    result=digitize_point(pdf,'DIG',r,pixel_uncertainty=1,plotted_object='data_point')
    obs=result.observations[0]
    assert obs.numeric_value==.25 and obs.original_displayed_value is None
    assert obs.evidence_kind=='graph_digitized_estimate' and obs.metric_type=='C/C0'
    assert obs.review_status=='REVIEW_REQUIRED'
    assert result.regions[0]['x']==10 and result.regions[0]['y_uncertainty']==.01
    assert r.model_dump()==before


@pytest.mark.parametrize('problem',['series','fitted_line','hash','uncertainty','log'])
def test_digitization_refuses_missing_identity_or_calibration(pdf,problem):
    r=reading(pdf);kind='data_point';uncertainty=1
    if problem=='series':r.series_identity_evidence=None
    if problem=='fitted_line':kind='fitted_line'
    if problem=='hash':r.image_sha256='b'*64
    if problem=='uncertainty':uncertainty=0
    if problem=='log':r.y_axis.scale='logarithmic'
    result=digitize_point(pdf,'DIG',r,pixel_uncertainty=uncertainty,plotted_object=kind)
    assert not result.observations and result.reviews


def test_wrong_source_hash_fails(pdf):
    with pytest.raises(ValueError,match='hash mismatch'):
        extract_table(pdf.model_copy(update={'pdf_sha256':'b'*64}),layout())


def test_real_pdf_reference_with_independent_oracle():
    spec=importlib.util.spec_from_file_location('milestone2_reference',Path(__file__).with_name('milestone2_reference.py'))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    if not (module.ROOT/'data/raw/literature/21-Papers (Manual Downloads)/10.1016.j.susmat.2024.e01225.pdf').exists():
        pytest.skip('Private source PDFs not available; real-PDF verification not performed')
    result=module.run_reference()
    assert [result['table_counts'][t]['correct_values'] for t in ['Table 2','Table 3','Table 4']]==[45,9,24]
    assert sum(x['correct_source_unit'] for x in result['table_comparisons'])==78
    assert sum(x['correct_row_column'] for x in result['table_comparisons'])==78
    assert len(result['tables']['comparison_rows']['observations'])==16
    assert all('cited_literature' in o['measurement_basis'] and o['conflicts'] for o in result['tables']['comparison_rows']['observations'])
    assert all(not x['automatic']['observations'] for x in result['figure_annotations'])
    assert [x['assisted']['observations'][0]['numeric_value'] for x in result['figure_annotations']]==[.712,.9833,.9823]
    estimates=[x['observations'][0]['numeric_value'] for x in result['cycling_estimates']]
    # Researcher readings are approximate, not an oracle for exact geometry.
    assert all(abs(a-b)<=.020001 for a,b in zip(estimates,[0,0,.02,.14,.17]))
    assert result['narrative_conflict']['observations'][0]['metric_type']=='apparent_rate_constant'
    assert result['narrative_conflict']['observations'][0]['conflicts']
    assert [x['evidence']['observations'][0]['numeric_value'] for x in result['cod_narrative']]==[.8,.56,.49,.39,.26]
    assert result['toc_narrative_conflict']['observations'][0]['numeric_value']==2059
    assert result['toc_narrative_conflict']['observations'][0]['conflicts']
    assert result['sample_test_ids_assigned']==0
    assert result['sources_unchanged']

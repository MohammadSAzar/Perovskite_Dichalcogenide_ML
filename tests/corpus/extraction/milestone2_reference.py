"""Reproducible LOCAL reference evaluation, not a production DOI-specific parser.

Run from repository root. Private PDFs are required; no network or OCR fallback.
The v0_1 benchmark is read-only. Supplied layouts/calibration are review metadata.
"""
import argparse
import hashlib
import json
from pathlib import Path

import pymupdf

from psk_tmd.corpus.extraction.evidence import SourceLocation, GraphReading
from psk_tmd.corpus.extraction.pdf_evidence import (
    discover_tables, extract_table, figure_annotation, text_figure_assertion,
    digitize_point, normalized,
)

ROOT = Path(__file__).parents[3]
REFERENCE = ROOT/'docs/codex/scientific_extraction_reliability/v0_1'
FIXTURES = Path(__file__).parent/'fixtures'


HISTORICAL_QC = 'data/review/corpus/scientific_qc_review_v0_1/PSK_TMD_Scientific_QC_Review_Matrix_First34_Adjudicated.xlsx'
HISTORICAL_QC_SHA256 = 'f8ac96e9d1ea1b397ead0a3c97474767219e9da768d910fd4f68e081b694edf1'
CURRENT_QC = 'data/review/corpus/scientific_qc_review_v0_1/PSK_TMD_Scientific_QC_Review_Matrix_Final.xlsx'


def prepare_integrity(root, protected):
    """Only the exact historical monitoring-only workbook may be unavailable."""
    import warnings
    active = dict(protected)
    unavailable = []
    for name, expected in protected.items():
        path = root / name
        if not path.exists() and name == HISTORICAL_QC and expected == HISTORICAL_QC_SHA256:
            unavailable.append(dict(path=name, expected_sha256=expected,
                                    status='HISTORICAL_ARTIFACT_UNAVAILABLE'))
            del active[name]
            warnings.warn('Historical QC workbook unavailable; historical integrity verification is incomplete: ' + name,
                          RuntimeWarning, stacklevel=2)
            continue
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise AssertionError('Protected hash mismatch: ' + name)
    current = root / CURRENT_QC
    current_status = 'CURRENT_ARTIFACT_UNAVAILABLE'
    if current.exists():
        active[CURRENT_QC] = hashlib.sha256(current.read_bytes()).hexdigest()
        current_status = 'CURRENT_RUN_BASELINE_ONLY'
    return active, dict(unavailable_historical_artifacts=unavailable,
        historical_integrity_complete=not unavailable,
        current_qc=dict(path=CURRENT_QC, status=current_status,
                        sha256=active.get(CURRENT_QC)))


def verify_run_integrity(root, active):
    for name, expected in active.items():
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != expected:
            raise AssertionError('Within-run hash mismatch: ' + name)


def source(manifest, pid, page, figure=None, panel=None):
    p=manifest['sources'][pid]['paper']
    return SourceLocation(paper_id=pid,document_id=p['document_id'],document_version=p['source_version'],
        pdf_path=str(ROOT/p['pdf_path']),pdf_sha256=p['sha256'],pdf_file_page=page,section=None,
        table_id=None,figure_id=figure,panel_id=panel,caption_reference=None,footnote_references=[],
        source_description='Milestone2 source-backed reference evaluation; no scientific approval')


def unit_key(s):
    return None if s is None else normalized(s).replace('−','-').replace('^','')


def run_reference():
    manifest=json.loads((REFERENCE/'source_manifest.json').read_text(encoding='utf8'))
    protected=dict(manifest['protected_sha256'])
    # Keep the original manifest immutable; record/check current authorized code
    # for within-run integrity instead of comparing it to historical code.
    code='scripts/validate_scientific_extraction.py'
    protected[code]=hashlib.sha256((ROOT/code).read_bytes()).hexdigest()
    # Protect the additive contract, benchmark, all prior reports and existing tests too.
    for path in list(REFERENCE.glob('*'))+[ROOT/'src/psk_tmd/corpus/extraction/evidence.py',ROOT/'tests/corpus/extraction/test_evidence.py']:
        if path.is_file():protected[str(path)]=hashlib.sha256(path.read_bytes()).hexdigest()
    protected, integrity = prepare_integrity(ROOT, protected)
    for fixture in FIXTURES.glob('milestone2_*.json'):
        protected[str(fixture)] = hashlib.sha256(fixture.read_bytes()).hexdigest()
    bench=json.loads((REFERENCE/'benchmark_cases.json').read_text(encoding='utf8'))
    layouts=json.loads((FIXTURES/'milestone2_layouts.json').read_text())
    figs=json.loads((FIXTURES/'milestone2_figures.json').read_text(encoding='utf8'))
    a='PAP-NC01-0024';table_results={}
    for name,layout in layouts.items():
        table_results[name]=extract_table(source(manifest,a,11 if name=='table4' else 10),layout)
    comparisons=[]
    for case in bench['cases']:
        table=case['source_location']
        if table not in {'Table 2','Table 3','Table 4'}:continue
        rows=table_results['table'+table[-1]].observations
        column=case['column_label']
        if table=='Table 2':
            row,dye=case['row_label'].split(' / ')
            suffix={'Degradation (%)':'removal','K':'k','R²':'R2'}[column]
            candidates=[r for r in rows if r.row_label==row and r.column_header_path[0]==dye and r.column_header_path[-1]==suffix]
        elif table=='Table 3':
            row=case['row_label'].split(' / ')[1]
            suffix={'Degradation':'removal','Time':'time','Light source':'text'}[column]
            candidates=[r for r in rows if r.row_label==row and r.column_header_path[-1]==suffix]
        else:
            header=column.replace(' of solution','')
            candidates=[r for r in rows if r.row_label==case['row_label'] and r.column_header_path[0]==header]
        observation=candidates[0] if len(candidates)==1 else None
        correct=False;unit_correct=False;metric_correct=False
        if observation:
            expected=case['expected_numeric_value']
            correct=(observation.numeric_value==expected if expected is not None else
                     normalized(observation.original_displayed_value)==normalized(case['original_displayed_value']))
            unit_correct=unit_key(observation.original_unit)==unit_key(case['original_unit'])
            expected_metric={'TOC concentration':'TOC_concentration','apparent kinetic rate constant':'apparent_rate_constant',
                'exposure duration':'irradiation_time','goodness of fit':'fit_R2','illumination':'illumination_source',
                'pH':'pH','removal percentage':'removal_percentage','visual colour':'colour'}[case['expected_metric']]
            metric_correct=observation.metric_type==expected_metric
        comparisons.append(dict(case_id=case['case_id'],table=table,row=case['row_label'],column=column,
            extracted_id=observation.observation_id if observation else None,correct_value=correct,
            correct_row_column=observation is not None,correct_source_unit=unit_correct,
            correct_metric=metric_correct,status='RECOVERED_CANDIDATE' if correct and unit_correct and metric_correct else 'REVIEW_REQUIRED',
            explanation=None if observation else 'Shared brace-associated time not safely attributed; no inferred value'))
    annotations=[]
    for i,f in enumerate(figs['annotations']):
        s=source(manifest,f['paper_id'],f['page'],f['figure'],f['panel'])
        automatic=figure_annotation(s,f['box'],f'M2-ANN-{i+1}')
        assisted=figure_annotation(s,f['box'],f'M2-ANN-{i+1}',confirmed_transcription=f['transcription'],
                                   confirmation='Original PDF panel visually inspected; numeric label and R2 meaning confirmed, no series/sample ID inferred')
        annotations.append(dict(automatic=automatic.as_dict(),assisted=assisted.as_dict()))
    c=figs['cycling'];s=source(manifest,c['paper_id'],c['page'],c['figure'])
    with pymupdf.open(s.pdf_path) as doc:
        image=doc[s.pdf_file_page-1].get_pixmap(matrix=pymupdf.Matrix(2,2)).tobytes('png')
    cycling=[]
    for cycle in c['cycles']:
        axis=lambda metric,unit,pixels,values:dict(metric=metric,original_unit=unit,scale='linear',
            pixel_reference_points=pixels,value_reference_points=values,displayed_limits=values)
        reading=GraphReading(image_sha256=hashlib.sha256(image).hexdigest(),render_description='Full PDF file page11; PyMuPDF scale2 PNG, origin top-left',
            x_axis=axis('time','min',cycle['x_pixels'],[0,20]),y_axis=axis('C/C0','dimensionless',cycle['y_pixels'],[0,1]),
            series_label=f"cycle {cycle['cycle']}",series_identity_evidence='Figure11 numbered separate cycle panel; single plotted dataset, not assigned by colour',
            point_pixels=cycle['point_pixels'],error_bars='not_assessable',uncertainty_description='Human endpoint/tick selection ±4pixels; no instrument precision claimed')
        result=digitize_point(s.model_copy(update={'panel_id':f"cycle {cycle['cycle']}"}),f"M2-CYCLE-{cycle['cycle']}",reading,
                              pixel_uncertainty=c['pixel_uncertainty'],plotted_object='data_point')
        cycling.append(result.as_dict())
    narrative=text_figure_assertion(source(manifest,a,10,'Figure 8','c'),[304,491,560,568], 'M2-TEXT-K',
        figure_mention='Fig. 8',number_text='0.7120',metric='apparent_rate_constant',unit='min−1',
        conflicts=['Text calls0.7120 k; Figure8c prints R2=0.7120. No preferred k or endpoint-derived substitute.'])
    cod=[]
    for time,number in zip([10,20,30,40,50],['0.8','0.56','0.49','0.39','0.26']):
        r=text_figure_assertion(source(manifest,'PAP-NC01-0016',9,'Figure 6','c'),
            [35,173,295,322],f'M2-COD-{time}',figure_mention='Fig. 6(c)',number_text=number,
            metric='COD/COD0',unit=None)
        # Explicit parallel time/value lists in the narrative, human-confirmed.
        for o in r.observations:
            o.measurement_basis=f'Author narrative COD/COD0 ratio at {time} min, explicit ordered time/value list; conditions not independently resolved; not a percentage'
        cod.append(dict(reported_time_min=time,evidence=r.as_dict()))
    toc_text=text_figure_assertion(source(manifest,a,10).model_copy(update={'table_id':'Table 4'}),
        [304,594,560,743],'M2-TOC-TEXT',figure_mention='Table 4',number_text='2059',
        metric='TOC_concentration',unit='ppm',conflicts=['Narrative2059ppm versus Table4 final2053ppm; preserve both, no replacement'])
    counts={}
    for table in ['Table 2','Table 3','Table 4']:
        rows=[r for r in comparisons if r['table']==table]
        counts[table]=dict(attempted=len(rows),correct_values=sum(r['correct_value'] for r in rows),
                          correct_row_column=sum(r['correct_row_column'] for r in rows),
                          correct_source_units=sum(r['correct_source_unit'] for r in rows),
                          correct_metrics=sum(r['correct_metric'] for r in rows),
                          unresolved=sum(r['status']=='REVIEW_REQUIRED' for r in rows))
    verify_run_integrity(ROOT, protected)
    return dict(schema_version='milestone2_evaluation/0.1',execution_mode='OFFLINE_REVIEW_ASSISTED',
        sources_unchanged=True,integrity=integrity,protected_file_hashes=protected,
        detection=dict(page10=discover_tables(source(manifest,a,10)),page11=discover_tables(source(manifest,a,11))),
        tables={k:v.as_dict() for k,v in table_results.items()},table_comparisons=comparisons,table_counts=counts,
        figure_annotations=annotations,cycling_estimates=cycling,narrative_conflict=narrative.as_dict(),
        cod_narrative=cod,toc_narrative_conflict=toc_text.as_dict(),
        known_review_cases=bench['review_cases'],sample_test_ids_assigned=0,
        scientific_approval=False,corpus_measurements_published=0)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,help='Optional new report JSON, exclusive creation only')
    args=parser.parse_args()
    if args.output and args.output.exists():parser.error('Output exists; never overwrite')
    result=run_reference()
    if args.output:
        with args.output.open('x',encoding='utf8') as stream:json.dump(result,stream,ensure_ascii=False,indent=2)
    print(json.dumps(result['table_counts']))
    print('figure candidates', [len(x['assisted']['observations']) for x in result['figure_annotations']],
          'cycles',[len(x['observations']) for x in result['cycling_estimates']],
          'text conflict',len(result['narrative_conflict']['observations']))
    print('COD text candidates',[len(x['evidence']['observations']) for x in result['cod_narrative']],
          'TOC text',len(result['toc_narrative_conflict']['observations']))

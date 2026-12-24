import importlib.util
import json
import shutil
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('project_memory_validator', ROOT/'scripts/validate_project_memory.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


@pytest.fixture
def canonical_knowledge(tmp_path):
    base = tmp_path/'docs/codex'
    base.mkdir(parents=True)
    for name in m.CANONICAL:
        shutil.copyfile(ROOT/'docs/codex'/(name+'.md'), base/(name+'.md'))
    shutil.copytree(ROOT/'docs/codex/history', base/'history')
    shutil.copytree(ROOT/'docs/codex/roadmap_assets', base/'roadmap_assets')
    architecture = Path('nlp_machine_architecture/v0_1')
    shutil.copytree(ROOT/'docs/codex'/architecture, base/architecture)
    return tmp_path


def test_canonical_knowledge_without_private_sources(canonical_knowledge):
    assert m.validate(canonical_knowledge) == []


@pytest.mark.parametrize('fault', ['missing','link','decision','status','phase','handoff','asset','catalog'])
def test_rejects_broken_knowledge(knowledge, fault):
    base = knowledge/'docs/codex'
    if fault == 'missing':
        (base/'CHAT_HANDOFF.md').unlink()
    elif fault == 'link':
        with (base/'PROJECT_MEMORY_INDEX.md').open('a') as f: f.write('\n[bad](missing.md)\n')
    elif fault in ('decision','status'):
        with (base/'DECISION_REGISTER.md').open('a') as f:
            f.write('\n| '+('DR-001' if fault=='decision' else 'DR-999')+' | '+('ACTIVE' if fault=='decision' else 'INVALID')+' | fixture | evidence |\n')
    elif fault == 'phase':
        p = base/'APPROVED_ROADMAP.md'
        p.write_text(p.read_text(encoding='utf8').replace('| 11 |','| 12 |'), encoding='utf8')
    elif fault == 'handoff':
        p = base/'CHAT_HANDOFF.md'
        p.write_text(p.read_text(encoding='utf8').replace('"phase": 0','"phase": 1'), encoding='utf8')
    elif fault == 'asset':
        next((base/'roadmap_assets').glob('*.png')).write_bytes(b'wrong')
    else:
        (base/'history/PROMPT_CATALOG.json').write_text('{bad')
    expected = {'missing':'Missing required file','link':'Missing required file','decision':'duplicate decision IDs','status':'Invalid decision status','phase':'Roadmap must contain','handoff':'metadata mismatch','asset':'Roadmap hash mismatch','catalog':'Malformed knowledge structure'}[fault]
    assert any(expected in issue for issue in m.validate(knowledge))


@pytest.fixture
def knowledge(tmp_path):
    import hashlib
    base = tmp_path/'docs/codex'
    (base/'history').mkdir(parents=True)
    (base/'roadmap_assets').mkdir()
    for name in m.CANONICAL:
        (base/(name+'.md')).write_text('# Fixture\n', encoding='utf8')
    (base/'DECISION_REGISTER.md').write_text('| DR-001 | ACTIVE | fixture | evidence |\n')
    (base/'PROJECT_HISTORY.md').write_text('## HIST-001 fixture\n')
    (base/'APPROVED_ROADMAP.md').write_text('\n'.join('| %d | phase | gate |'%i for i in range(12)))
    state = dict(baseline_date='2026-12-04',baseline_commit='a'*40,phase=0,status='PENDING_HARDENING_VALIDATION')
    for name in ['CURRENT_STATE','CHAT_HANDOFF']:
        (base/(name+'.md')).write_text('<!-- ppks-state: '+json.dumps(state)+' -->')
    (base/'history/PPKS_RECOVERY_AUDIT.md').write_text('Fixture evidence')
    assets=[]
    for i in range(5):
        file='roadmap_assets/%d.png'%i
        (base/file).write_bytes(b'fixture asset')
        assets.append(dict(file=file,sha256=hashlib.sha256(b'fixture asset').hexdigest()))
    historical=dict(path='data/review/corpus/scientific_qc_review_v0_1/PSK_TMD_Scientific_QC_Review_Matrix_First34_Adjudicated.xlsx',sha256='f8ac96e9d1ea1b397ead0a3c97474767219e9da768d910fd4f68e081b694edf1',status='HISTORICAL_ARTIFACT_UNAVAILABLE')
    (base/'history/SOURCE_CATALOG.json').write_text(json.dumps(dict(schema='ppks_source_catalog/1.0',roadmap_assets=assets,historical_first34=historical,final_qc=dict(path='private/final.xlsx',sha256='b'*64))))
    (base/'history/PROMPT_CATALOG.json').write_text(json.dumps(dict(schema='ppks_prompt_catalog/1.0',count=1,records=[dict(id='PROMPT-001',archive_file='private_prompt_archive/PROMPT-001.md',body_sha256='c'*64,status='HISTORICAL_PROMPT_CANDIDATE_NOT_EXECUTION_AUTHORIZATION') ])))
    return tmp_path


def test_independent_valid_fixture(knowledge):
    assert m.validate(knowledge)==[]


@pytest.mark.parametrize('catalog', ['SOURCE_CATALOG','PROMPT_CATALOG'])
@pytest.mark.parametrize('value', [[], {}, None, {'schema':'wrong'}, 42])
def test_malformed_catalog_controlled_cli(knowledge, catalog, value, monkeypatch, capsys):
    (knowledge/('docs/codex/history/'+catalog+'.json')).write_text(json.dumps(value))
    monkeypatch.setattr('sys.argv', ['validator','--root',str(knowledge)])
    assert m.main()==1
    assert json.loads(capsys.readouterr().out)['issues']


@pytest.mark.parametrize('fault,expected', [('supersession','Unknown decision reference'),('history','duplicate history IDs'),('missing_asset','Missing required file'),('records','Invalid prompt records'),('count','Invalid prompt count metadata')])
def test_specific_contract_failures(knowledge,fault,expected):
    base=knowledge/'docs/codex'
    if fault=='supersession':
        (base/'DECISION_REGISTER.md').write_text('| DR-001 | SUPERSEDED | superseded by DR-999 | evidence |')
    elif fault=='history':
        (base/'PROJECT_HISTORY.md').write_text('## HIST-001 one\n## HIST-001 two')
    elif fault=='missing_asset':
        (base/'roadmap_assets/0.png').unlink()
    else:
        p=base/'history/PROMPT_CATALOG.json'; data=json.loads(p.read_text())
        data['records' if fault=='records' else 'count'] = [None] if fault=='records' else True
        p.write_text(json.dumps(data))
    assert any(expected in issue for issue in m.validate(knowledge))


@pytest.mark.parametrize('fault,expected', [('identity','Historical identity mismatch'),('approval','Recovery requires evidence'),('hash','Recovered historical hash not verified')])
def test_historical_recovery_gates(knowledge,fault,expected):
    p=knowledge/'docs/codex/history/SOURCE_CATALOG.json';data=json.loads(p.read_text());h=data['historical_first34']
    if fault=='identity': h['path']=data['final_qc']['path']
    else:
        h['status']='HISTORICAL_ARTIFACT_RECOVERED'
        if fault=='hash': h.update(recovery_evidence='researcher receipt',researcher_approval_reference='explicit approval')
    p.write_text(json.dumps(data))
    assert any(expected in issue for issue in m.validate(knowledge))

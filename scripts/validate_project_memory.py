"""Offline structural PPKS checks; no scientific approval, Git or network calls."""
import argparse
import hashlib
import json
from pathlib import Path
import re

CANONICAL = ('PROJECT_MEMORY_INDEX', 'PROJECT_HISTORY', 'DECISION_REGISTER', 'APPROVED_ROADMAP', 'CHAT_HANDOFF', 'CURRENT_STATE', 'PROJECT_CONTEXT', 'SCIENTIFIC_RULES', 'WORKFLOW_PROTOCOL', 'REFACTORING_RULES')


def validate(root):
    root = Path(root).resolve()
    base = root / 'docs/codex'
    issues = []
    def require(path):
        if not path.is_file():
            issues.append('Missing required file: ' + str(path))
            return False
        return True
    def internal(path, parent=base):
        candidate = (parent / path).resolve()
        if not candidate.is_relative_to(root):
            raise ValueError('Internal path escapes repository: ' + path)
        require(candidate)
        return candidate
    def load(name):
        p = base / name
        if not require(p):
            return None
        value = json.loads(p.read_text(encoding='utf-8-sig'))
        if not isinstance(value, dict) or not value:
            raise ValueError('Catalog must be a nonempty object: ' + name)
        return value
    try:
        texts = {}
        for name in CANONICAL:
            p = base / (name + '.md')
            if require(p):
                texts[name] = p.read_text(encoding='utf-8-sig')
                for link in re.findall(r'\]\(([^)]+)\)', texts[name]):
                    if not re.match(r'[a-z]+:|#', link):
                        internal(link.split('#')[0], p.parent)
        require(base / 'history/PPKS_RECOVERY_AUDIT.md')
        decisions = re.findall(r'^\| (DR-\d+) \| ([^|]+?) \|(.+)$', texts.get('DECISION_REGISTER', ''), re.M)
        ids = [r[0] for r in decisions]
        if not ids or len(ids) != len(set(ids)):
            issues.append('Missing or duplicate decision IDs')
        for ident, status, body in decisions:
            if status not in {'ACTIVE','HISTORICAL','SUPERSEDED','PENDING'}:
                issues.append('Invalid decision status: ' + ident)
            refs = re.findall(r'DR-\d+', body)
            if any(ref not in ids for ref in refs):
                issues.append('Unknown decision reference: ' + ident)
            if status == 'SUPERSEDED' and not refs:
                issues.append('Missing supersession reference: ' + ident)
        history = re.findall(r'^## (HIST-\d+)', texts.get('PROJECT_HISTORY',''), re.M)
        if not history or len(history) != len(set(history)):
            issues.append('Missing or duplicate history IDs')
        phases = re.findall(r'^\| (\d+) \|', texts.get('APPROVED_ROADMAP',''), re.M)
        if phases != [str(i) for i in range(12)]:
            issues.append('Roadmap must contain phases 0 through 11 exactly once')
        states = []
        for name in ('CURRENT_STATE','CHAT_HANDOFF'):
            matches = re.findall(r'<!-- ppks-state: (.+?) -->', texts.get(name,''))
            if len(matches) != 1:
                issues.append('Missing or duplicate state metadata: ' + name)
                continue
            state = json.loads(matches[0]); states.append(state)
            if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', state.get('baseline_date','')) or not re.fullmatch(r'[0-9a-f]{40}', state.get('baseline_commit','')):
                issues.append('Invalid baseline metadata: ' + name)
            if type(state.get('phase')) is not int or state['phase'] not in range(12) or state.get('status') not in {'PENDING_EXTERNAL_VALIDATION','PENDING_HARDENING_VALIDATION','ACCEPTED'}:
                issues.append('Invalid phase/status: ' + name)
        if len(states)==2 and states[0]!=states[1]:
            issues.append('Current state/handoff metadata mismatch')
        sources = load('history/SOURCE_CATALOG.json')
        if sources:
            if sources.get('schema') != 'ppks_source_catalog/1.0':
                issues.append('Invalid source catalog schema')
            assets = sources['roadmap_assets']
            if not isinstance(assets, list) or not all(isinstance(a, dict) for a in assets):
                raise ValueError('Invalid roadmap asset records')
            if len(assets)!=5 or len({a['file'] for a in assets})!=5:
                issues.append('Expected five unique roadmap assets')
            for asset in assets:
                p = internal(asset['file'])
                if p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()!=asset['sha256']:
                    issues.append('Roadmap hash mismatch: ' + asset['file'])
            historical = sources['historical_first34']
            expected_path = 'data/review/corpus/scientific_qc_review_v0_1/PSK_TMD_Scientific_QC_Review_Matrix_First34_Adjudicated.xlsx'
            expected_hash = 'f8ac96e9d1ea1b397ead0a3c97474767219e9da768d910fd4f68e081b694edf1'
            if historical['path'] != expected_path or historical['sha256'] != expected_hash:
                issues.append('Historical identity mismatch')
            status = historical['status']
            if status == 'HISTORICAL_ARTIFACT_RECOVERED':
                if not historical.get('recovery_evidence') or not historical.get('researcher_approval_reference'):
                    issues.append('Recovery requires evidence and researcher approval')
                recovered = root / expected_path
                if not recovered.is_file() or hashlib.sha256(recovered.read_bytes()).hexdigest() != expected_hash:
                    issues.append('Recovered historical hash not verified')
            elif status != 'HISTORICAL_ARTIFACT_UNAVAILABLE':
                issues.append('Invalid historical lifecycle status')
            # Private scientific sources and conversation exports are references,
            # not mandatory installed knowledge inputs.
            for key in ('final_qc','historical_first34'):
                if not sources[key].get('path') or not re.fullmatch(r'[0-9a-f]{64}', sources[key].get('sha256','')):
                    issues.append('Malformed private source identity: ' + key)
        prompts = load('history/PROMPT_CATALOG.json')
        if prompts:
            records = prompts['records']
            if not isinstance(records, list) or not all(isinstance(r, dict) for r in records):
                raise ValueError('Invalid prompt records')
            if type(prompts['count']) is not int or prompts['count'] < 0:
                issues.append('Invalid prompt count metadata')
            if prompts.get('schema') != 'ppks_prompt_catalog/1.0' or prompts['count']!=len(records) or len({r['id'] for r in records})!=len(records):
                issues.append('Invalid prompt catalog count/schema/IDs')
            for r in records:
                if not re.fullmatch(r'PROMPT-\d+', str(r.get('id',''))) or r.get('archive_file') != 'private_prompt_archive/'+str(r.get('id'))+'.md' or r.get('status')!='HISTORICAL_PROMPT_CANDIDATE_NOT_EXECUTION_AUTHORIZATION' or not re.fullmatch(r'[0-9a-f]{64}',r.get('body_sha256','')) or not re.fullmatch(r'private_prompt_archive/PROMPT-\d+\.md',r.get('archive_file','')):
                    issues.append('Malformed external prompt record: ' + str(r.get('id')))
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
        issues.append('Malformed knowledge structure: ' + str(exc))
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    issues = validate(args.root)
    print(json.dumps({'issues': issues, 'scope': 'knowledge structure only'}, indent=2))
    return 1 if issues else 0


if __name__ == '__main__':
    raise SystemExit(main())

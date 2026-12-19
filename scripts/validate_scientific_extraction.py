"""Offline structural QC for Task16 and Task17 pilots; not scientific approval."""
import argparse
import hashlib
import json
import math
import re
from collections import Counter
from pathlib import Path
from psk_tmd.corpus.extraction.derived_validation import validate_derivation
from psk_tmd.corpus.extraction.scientific_validation import consume, historical, parents


def recognize_hydrogen_unit(unit):
    """Recognize bounded molar-unit spellings, without converting any values.

    Returns the explicit amount scale and denominator, not evidence that a
    normalization is scientifically justified. The source string is untouched.
    """
    if not isinstance(unit, str):
        return None
    spelling = ' '.join(unit.strip().translate(str.maketrans(
        {'μ': 'u', 'µ': 'u', '⁻': '-', '−': '-', '¹': '1', '²': '2'})).split())
    separator = r'(?: | ?[·⋅] ?)'
    match = re.fullmatch(
        r'(?P<amount>mol|mmol|umol)(?P<denominator>'
        rf'/h|{separator}h\^?-1|/g|{separator}g\^?-1|/g/h|/h/g|'
        rf'{separator}g\^?-1{separator}h\^?-1|{separator}h\^?-1{separator}g\^?-1|'
        rf'/cm\^?2/h|/h/cm\^?2|{separator}cm\^?-2{separator}h\^?-1|'
        rf'{separator}h\^?-1{separator}cm\^?-2)?', spelling)
    if not match:
        return None
    denominator = (match['denominator'] or '').replace('^', '')
    denominator = re.sub(r' ?[·⋅] ?', ' ', denominator)
    dimension, basis = {
        '': ('amount', None),
        '/h': ('absolute_rate', None), ' h-1': ('absolute_rate', None),
        '/g': ('mass_normalized_amount', 'g'),
        ' g-1': ('mass_normalized_amount', 'g'),
        '/g/h': ('mass_normalized_rate', 'g'),
        '/h/g': ('mass_normalized_rate', 'g'),
        ' g-1 h-1': ('mass_normalized_rate', 'g'),
        ' h-1 g-1': ('mass_normalized_rate', 'g'),
        '/cm2/h': ('area_normalized_rate', 'cm2'),
        '/h/cm2': ('area_normalized_rate', 'cm2'),
        ' cm-2 h-1': ('area_normalized_rate', 'cm2'),
        ' h-1 cm-2': ('area_normalized_rate', 'cm2'),
    }[denominator]
    return dict(amount_unit=match['amount'], dimension=dimension,
                normalization_basis=basis, time_unit='h' if dimension.endswith('_rate') else None)

def recognize_scientific_unit(unit):
    """Bounded vocabulary only; no metric acceptance or numerical conversion."""
    if not isinstance(unit, str):
        return None
    hydrogen = recognize_hydrogen_unit(unit)
    if hydrogen:
        return dict(original_unit=unit, category='molar', **hydrogen)
    spelling = ' '.join(unit.strip().translate(str.maketrans(
        {'μ': 'u', 'µ': 'u', '⁻': '-', '−': '-', '¹': '1', '₀': '0'})).split())
    current = spelling.replace('–', '-').replace('²', '2').replace('·', ' ')
    if re.fullmatch(r'(?:uA|microA|mA)(?:/cm\^?2| cm\^?-2)|A/m2', current):
        return dict(original_unit=unit, category='current_density', dimension='current_per_area')
    match = re.fullmatch(r'(min|h)\^?-1', spelling)
    if match:
        return dict(original_unit=unit, category='inverse_time', dimension='inverse_time', time_unit=match[1])
    vocabulary = {
        'ppm': ('concentration', 'reported_ppm_basis_unspecified'),
        'mg/L': ('concentration', 'mass_per_volume'),
        'g/L': ('concentration', 'mass_per_volume'),
        'ug/L': ('concentration', 'mass_per_volume'),
        'dimensionless': ('dimensionless', 'dimensionless'),
        '1': ('dimensionless', 'dimensionless'),
        'C/C0': ('concentration_ratio', 'dimensionless'),
        'COD/COD0': ('COD_ratio', 'dimensionless'),
        '%': ('percent', 'dimensionless'),
        'wt.%': ('weight_percent', 'mass_fraction'),
        'wt%': ('weight_percent', 'mass_fraction'),
        'wt.% ': ('weight_percent', 'mass_fraction'),
    }
    if spelling not in vocabulary:
        return None
    category, dimension = vocabulary[spelling]
    return dict(original_unit=unit, category=category, dimension=dimension)


def metric_unit_compatibility(quantity, unit):
    """Return True/False/None (compatible/incompatible/not assessable).

    Recognition is not approval. No range assumptions or conversions are made.
    """
    q = str(quantity).lower()
    u = recognize_scientific_unit(unit)
    category = u['category'] if u else None
    dimension = u['dimension'] if u else None
    if q in {'fit_r2', 'r_squared', 'r2', 'concentration_ratio', 'c/c0', 'cod_ratio', 'cod/cod0'}:
        return category in {'dimensionless', 'concentration_ratio', 'COD_ratio'} if u else None
    if q.endswith('rate_constant'):
        return category == 'inverse_time' or unit == '10^-2 min^-1' if u or unit == '10^-2 min^-1' else None
    if q in {'toc_concentration', 'final_cod'}:
        return category == 'concentration' if u else None
    if q in {'nominal_mass_fraction', 'nominal_component_mass_fraction', 'nominal_weight_percent'}:
        return category in {'weight_percent', 'dimensionless'} if u else None
    if q in {'photocurrent_density', 'piezocurrent_density', 'piezoelectric_current_density', 'short_circuit_current_density'}:
        return category == 'current_density' if u else None
    if q in {'cumulative_h2', 'cumulative_hydrogen', 'h2_amount', 'hydrogen_amount'}:
        return dimension == 'amount' if u else None
    if q == 'mass_normalized_h2_amount':
        return dimension == 'mass_normalized_amount' if u else None
    if q in {'hydrogen_evolution_rate', 'h2_evolution_rate', 'mass_normalized_h2_evolution_rate', 'area_normalized_h2_evolution_rate'}:
        allowed = {'absolute_rate', 'mass_normalized_rate', 'area_normalized_rate'}
        if q.startswith('mass_'): allowed = {'mass_normalized_rate'}
        if q.startswith('area_'): allowed = {'area_normalized_rate'}
        return dimension in allowed if u else None
    percent_metrics = {
        'cod_removal', 'cod_reduction_percent', 'toc_removal', 'toc_reduction_percent',
        'dye_removal', 'dye_degradation', 'removal_percentage', 'degradation_efficiency',
        'pollutant_removal', 'dye_conversion', 'reported_toc_percent', 'tc_toc_removal',
        'rhb_removal', 'mb_removal', 'mo_removal', 'indole_removal',
        'rhb_decolorization', 'industrial_effluent_decolorization',
        'dye_degradation_efficiency', 'pollutant_degradation_efficiency',
        'rhb_removal_efficiency', 'mo_removal_efficiency', 'mb_degradation_efficiency',
        'tc_removal_efficiency', 'pollutant_removal_efficiency',
    }
    if q in percent_metrics:
        return category == 'percent' if u else None
    return None


PRIMARY = {
    'papers': 'paper_id', 'samples': 'sample_id', 'sample_series': 'series_id',
    'material_components': 'component_id', 'sample_components': 'sample_component_id',
    'synthesis_records': 'synthesis_id', 'conditions': 'condition_id', 'tests': 'test_id',
    'test_stimuli': 'stimulus_id', 'test_additives': 'additive_id', 'controls': 'control_id',
    'measurements': 'measurement_id', 'characterization_evidence': 'characterization_id',
    'mechanism_claims': 'claim_id', 'mechanism_evidence': 'evidence_id',
    'provenance': 'provenance_id', 'pending_reviews': 'review_id',
}
SINGULAR = {v: k for k, v in PRIMARY.items()}
SINGULAR.update(parent_sample_id='samples', control_test_id='tests')
PLURAL = dict(sample_ids='samples', candidate_sample_ids='samples', test_ids='tests',
              compared_test_ids='tests', provenance_ids='provenance',
              characterization_ids='characterization_evidence', evidence_items='mechanism_evidence',
              physical_run_provenance_ids='provenance', replicate_provenance_ids='provenance',
              shared_group_provenance_ids='provenance', attribution_provenance_ids='provenance')
LABELS = {'type_i', 'type_ii', 'type_iii', 'z_scheme', 's_scheme', 'schottky', 'p_n', 'other', 'unknown'}


def _validate_structure(container, root, check_hashes=False):
    """Return hard errors and review warnings; never infer missing scientific values."""
    x = container.get('complex_paper_extraction', container)
    errors, warnings = [], []
    def require(ok, message):
        if not ok:
            errors.append(message)
    indexes = {}
    for table, key in PRIMARY.items():
        rows = x.get(table, [])
        ids = [r.get(key) for r in rows]
        require(None not in ids and len(ids) == len(set(ids)), 'Invalid/duplicate IDs: ' + table)
        indexes[table] = {r.get(key): r for r in rows}
    def walk(value):
        if isinstance(value, dict):
            for key, v in value.items():
                if key in SINGULAR and v is not None:
                    require(v in indexes[SINGULAR[key]], 'Missing FK: ' + str((key, v)))
                if key in PLURAL:
                    require(isinstance(v, list), 'Expected FK list: ' + key)
                    if isinstance(v, list):
                        for item in v:
                            require(item in indexes[PLURAL[key]], 'Missing FK: ' + str((key, item)))
                walk(v)
        elif isinstance(value, list):
            for item in value:
                walk(item)
    # Do not treat historical audit references as new extraction foreign keys.
    for table in PRIMARY:
        walk(x.get(table, []))
    for table in PRIMARY:
        if table != 'provenance':
            for row in x.get(table, []):
                require(bool(row.get('provenance_ids')), 'Missing provenance: ' + str(row.get(PRIMARY[table])))
    papers = indexes['papers']
    require(bool(papers), 'No extracted papers')
    for table, rows in indexes.items():
        for row in rows.values():
            if row.get('paper_id') is not None:
                require(row['paper_id'] in papers, 'Unknown paper in ' + table)
    for pr in x.get('provenance', []):
        p = papers.get(pr.get('paper_id'), {})
        require(pr.get('document_id') == p.get('document_id'), 'Document mismatch in provenance')
        require(pr.get('pdf_sha256') == p.get('sha256'), 'PDF hash mismatch in provenance')
        require(bool(pr.get('pdf_file_pages')) and all(isinstance(n, int) and n > 0 for n in pr.get('pdf_file_pages', [])), 'Missing/invalid PDF page')
    signatures = set()
    for m in x.get('measurements', []):
        t = indexes['tests'].get(m.get('test_id'), {})
        s = indexes['samples'].get(m.get('sample_id'), {})
        require(m.get('sample_id') is not None and m.get('sample_id') == t.get('sample_id'), 'Measurement/sample mismatch')
        require(m.get('paper_id') == s.get('paper_id') == t.get('paper_id'), 'Measurement/paper mismatch')
        require(m.get('value') is not None and bool(m.get('original_unit')), 'Missing measurement value/unit')
        if m.get('status') == 'conflicting_source_assertion':
            require(bool(m.get('conflict_group')) and m.get('not_independent_replicate') is True, 'Unlinked conflicting assertion')
            warnings.append('Conflicting assertion: ' + m['measurement_id'])
        sig = json.dumps([m.get(k) for k in ('test_id', 'sample_id', 'quantity_type', 'value', 'original_unit', 'time', 'provenance_ids')], sort_keys=True)
        require(sig not in signatures, 'Duplicate measurement assertion')
        signatures.add(sig)
    for t in x.get('tests', []):
        if t.get('sample_id') in indexes['samples']:
            require(indexes['samples'][t['sample_id']]['paper_id'] == t['paper_id'], 'Test/paper mismatch')
        condition = indexes['conditions'].get(t.get('condition_id'), {})
        require(condition.get('paper_id') == t.get('paper_id'), 'Condition/paper mismatch')
        if t.get('sample_id') is None:
            require(t.get('sample_attribution_status') in ('unresolved', 'no_catalyst_control'), 'Unexplained null test sample')
        require(any(s.get('test_id') == t['test_id'] for s in x.get('test_stimuli', [])), 'Missing test stimulus context')
        if not t.get('record_semantics'):
            warnings.append('Legacy test lacks run/group semantics: ' + t['test_id'])
    for s in x.get('test_stimuli', []):
        if not s.get('purpose') or not s.get('timing_relation'):
            warnings.append('NOT_ASSESSABLE stimulus role/timing: ' + s['stimulus_id'])
        if s.get('timing_relation') == 'concurrent':
            require(bool(s.get('concurrent_group')), 'Missing concurrent stimulus group')
        if s.get('purpose') == 'pretreatment_only':
            require(s.get('timing_relation') != 'concurrent', 'Pretreatment misrepresented as concurrent catalysis')
    for a in x.get('test_additives', []):
        require(bool(a.get('role')), 'Missing additive role')
    for c in x.get('mechanism_claims', []):
        require(c.get('reviewed_mechanism_label') in LABELS, 'Invalid mechanism label')
        approval = c.get('ML_class_approval') or {}
        require(c.get('ChargeTransferClass') is None or
                (approval.get('status') == 'researcher_approved' and bool(approval.get('reference'))),
                'Unauthorized pilot ML class')
        require(bool(c.get('author_mechanism_claim')), 'Missing separate author claim')
    if check_hashes:
        for source in container.get('source_manifest', []):
            p = (Path(root) / source['path']).resolve()
            require(p.is_relative_to(Path(root).resolve()), 'Source outside repository')
            require(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == source['sha256'], 'Source hash mismatch: ' + source['path'])
            if source['path'].endswith('paper_document_registry_v0_1/registry_snapshot.json'):
                registry = json.loads(p.read_text(encoding='utf-8'))
                mappings = {m['paper_id']: m for m in registry['document_mappings']}
                for paper in papers.values():
                    mapping = mappings.get(paper['paper_id'], {})
                    require(mapping.get('document_id') == paper.get('document_id') and mapping.get('mapping_status') == 'accepted', 'Canonical document mapping mismatch')
    warnings.append('Structural QC cannot certify source truth, experimental independence, or ML eligibility.')
    return {'errors': errors, 'warnings': warnings, 'counts': {k: len(x.get(k, [])) for k in PRIMARY}}


CODE_DEPENDENCIES = {
    'scripts/validate_scientific_extraction.py',
    'tests/corpus/extraction/test_scientific_snapshot_validation.py',
}
ML_CLASSES = {'mediated_recombination', 'type_i', 'type_ii', 'type_iii', 'pn', 'schottky'}
SOURCE_STATUSES = {'SOURCE_CONFIRMED', 'SOURCE_CONFLICT', 'ATTRIBUTION_UNCERTAIN',
                   'CONDITION_INCOMPLETE', 'GRAPH_REVIEW_REQUIRED', 'NOT_PRIMARY_ML_TARGET'}
REUSE = ('PROVISIONALLY_USABLE', 'CONDITIONALLY_USABLE', 'WITHHOLD_PENDING_REVIEW', 'NOT_A_PRIMARY_TARGET')
CONDITION_SCOPES = {'direct_test', 'explicit_shared_group', 'paper_general', 'inferred', 'unreported', 'conflicting'}


def validate(container, root, check_hashes=True, artifact='<memory>', review_context=None,
             allow_validator_code_drift=False, *, overlay=None):
    """Advisory QC, without mutation or scientific inference.

    Future records can supply condition_scope, field_assertions, identity_status,
    physical_run_provenance_ids and replicate_provenance_ids. Missing legacy
    fields yield NOT_ASSESSABLE warnings, not invented runs or source verification.
    review_context optionally supplies an immutable, separately reviewed audit.
    SOURCE_CONFIRMED means a stored checked-source assertion, not a PDF re-review.
    """
    x = container.get('complex_paper_extraction', container)
    base = _validate_structure(container, root, False)
    idx = {t: {r.get(k): r for r in x.get(t, [])} for t, k in PRIMARY.items()}
    records = {identifier: row for table in idx.values() for identifier, row in table.items()}
    findings = []

    def emit(severity, rule, row, explanation, action='Review the source and retain unresolved values.'):
        rid = next((row.get(k) for k in PRIMARY.values()
                    if k != 'paper_id' and records.get(row.get(k)) is row), None)
        paper = row.get('paper_id')
        if not paper and row.get('test_id') in idx['tests']:
            paper = idx['tests'][row['test_id']].get('paper_id')
        findings.append(dict(severity=severity, rule_id=rule, source_artifact=str(artifact),
                             paper_id=paper, record_id=rid, explanation=explanation,
                             recommended_researcher_action=action))

    for severity, messages in [('ERROR', base['errors']), ('WARNING', base['warnings'])]:
        for message in messages:
            row = next((r for key, r in records.items() if key and key in message), {})
            emit(severity, 'STRUCTURE' if severity == 'ERROR' else 'LEGACY_COMPLETENESS', row, message)
    all_ids = [r.get(key) for table, key in PRIMARY.items() for r in x.get(table, [])]
    if len(set(all_ids)) != len(all_ids):
        emit('ERROR', 'GLOBAL_ID_UNIQUENESS', {}, 'Primary IDs collide across tables.')
    for table, rows in idx.items():
        for row in rows.values():
            for ref in row.get('provenance_ids', []):
                pr = idx['provenance'].get(ref, {})
                paper = row.get('paper_id') or idx['tests'].get(row.get('test_id'), {}).get('paper_id')
                if paper and pr.get('paper_id') != paper:
                    emit('ERROR', 'PROVENANCE_PAPER', row, 'Linked provenance belongs to another paper.')

    audit = (review_context or container).get('task16_audit', {})
    if review_context and check_hashes and Path(artifact).is_file():
        if audit.get('expected_hash') != hashlib.sha256(Path(artifact).read_bytes()).hexdigest():
            emit('ERROR', 'REVIEW_SNAPSHOT_MISMATCH', {}, 'Accepted review does not reference this exact snapshot hash.')
    numeric_audit = {a['measurement_id']: a for a in audit.get('numerical_audit', [])}
    reviews = audit.get('pending_review_triage', []) + audit.get('structural_findings', [])
    review_priorities = {r.get('review_id'): r.get('risk_category') for r in reviews if r.get('review_id')}
    blockers = set()
    for review in reviews:
        severity = review.get('risk_category', review.get('severity', ''))
        if severity.startswith(('P0_', 'P1_')):
            blockers.update(review.get('affected_record_ids', []))
        for rid in review.get('affected_record_ids', []):
            if rid in records:
                emit('WARNING', 'ACCEPTED_REVIEW', records[rid],
                     review.get('original_issue', review.get('issue', severity)),
                     review.get('recommended_resolution', review.get('proposed_instruction', 'Review accepted audit.')))

    condition_risks = set()
    condition_blocks = set()
    for c in x.get('conditions', []):
        scope = c.get('condition_scope')
        if scope not in CONDITION_SCOPES:
            condition_risks.add(c['condition_id'])
            emit('WARNING', 'CONDITION_SCOPE_NOT_ASSESSABLE', c,
                 'No typed applicability scope; prose/general methods do not prove test-specific conditions.')
        elif scope in {'paper_general', 'inferred', 'unreported', 'conflicting'}:
            condition_risks.add(c['condition_id'])
        for field, assertion in c.get('field_assertions', {}).items():
            if assertion.get('scope') not in CONDITION_SCOPES or not assertion.get('provenance_ids'):
                condition_risks.add(c['condition_id'])
                emit('WARNING', 'FIELD_SCOPE_NOT_ASSESSABLE', c, 'Unverified applicability for ' + field)
            if assertion.get('scope') == 'conflicting':
                condition_blocks.add(c['condition_id'])
            for ref in assertion.get('provenance_ids', []):
                if ref not in idx['provenance']:
                    emit('ERROR', 'FIELD_PROVENANCE', c, 'Missing field provenance: ' + ref)
        # Explicit recorded conflict only; no numerical plausibility repair.
        if any(isinstance(v, dict) and v.get('conflict') for v in c.values()):
            condition_blocks.add(c['condition_id'])
            emit('WARNING', 'CONDITION_SOURCE_CONFLICT', c, 'Condition contains an unresolved source conflict.')
        volume = c.get('solution_volume', {}) or {}
        if isinstance(volume, dict) and volume.get('basis') == 'reactor_capacity':
            condition_blocks.add(c['condition_id'])
            emit('ERROR', 'VOLUME_BASIS', c, 'Reactor capacity was assigned as reaction volume.')
        if c.get('propagated_from_test_id') and not c.get('shared_group_provenance_ids'):
            condition_risks.add(c['condition_id'])
            emit('WARNING', 'CONDITION_PROPAGATION_NOT_ASSESSABLE', c,
                 'Inherited conditions lack evidence of a shared experimental group.')

    run_ids = set()
    unresolved_runs = 0
    for t in x.get('tests', []):
        semantics = t.get('record_semantics')
        run = t.get('physical_run_id')
        refs = t.get('physical_run_provenance_ids', [])
        if run and semantics == 'physical_run' and refs and all(r in idx['provenance'] for r in refs):
            run_ids.add(run)
        else:
            unresolved_runs += 1
            emit('WARNING', 'PHYSICAL_RUN_NOT_ASSESSABLE', t,
                 'Independent physical-run identity/count is not source-established; do not count this row as a run.')
        if run and (not refs or semantics != 'physical_run'):
            emit('ERROR', 'UNSUPPORTED_RUN_ID', t, 'Physical-run identity lacks explicit semantics/evidence.')
        if t.get('independent_replicate_count') is not None and not t.get('replicate_provenance_ids'):
            emit('ERROR', 'UNSUPPORTED_REPLICATES', t, 'Replicate count lacks specific source evidence.')
        c = idx['conditions'].get(t.get('condition_id'), {})
        mass = c.get('catalyst_mass')
        if t.get('sample_attribution_status') == 'no_catalyst_control' and mass is not None:
            if not isinstance(mass, dict) or mass.get('value') != 0:
                emit('ERROR', 'BLANK_CATALYST_MASS', t, 'No-catalyst control carries nonzero/ambiguous catalyst mass.')
        if semantics not in (None, 'reported_condition_group', 'physical_run', 'supporting_characterization'):
            emit('WARNING', 'TEST_SEMANTICS_NOT_ASSESSABLE', t, 'Unrecognized test semantics; no run count inferred.')

    for s in x.get('test_stimuli', []):
        missing = [k for k in ('stimulus_type', 'purpose', 'timing_relation', 'source', 'duration') if s.get(k) is None]
        if missing:
            emit('WARNING', 'STIMULUS_COMPLETENESS', s, 'Unreported: ' + ', '.join(missing))
        if s.get('stage') in {'synthesis', 'cleaning', 'dispersion', 'preparation'} and s.get('purpose') in {'catalysis', 'piezocatalysis'}:
            emit('ERROR', 'PREPARATION_AS_CATALYSIS', s, 'Preparation-only stimulus assigned as catalytic excitation.')
        irradiance = s.get('irradiance') or {}
        if isinstance(irradiance, dict) and (irradiance.get('basis') in {'lamp_rating', 'electrical_rating'} or irradiance.get('unit') == 'W'):
            emit('ERROR', 'POWER_AS_IRRADIANCE', s, 'Lamp power is not measured optical irradiance.')
        if s.get('rated_power') and not s['rated_power'].get('basis'):
            emit('WARNING', 'POWER_BASIS_NOT_ASSESSABLE', s, 'Power basis is unreported.')
        if s.get('timing_relation') == 'concurrent':
            peers = [p for p in x.get('test_stimuli', []) if p.get('test_id') == s.get('test_id') and p.get('concurrent_group') == s.get('concurrent_group')]
            if len(peers) < 2 or any(p.get('timing_relation') != 'concurrent' for p in peers):
                emit('ERROR', 'CONCURRENCY', s, 'Concurrency requires at least two consistently linked stimuli.')
        if s.get('timing_relation') == 'sequential' and s.get('sequence_order') is None:
            emit('WARNING', 'SEQUENCE_NOT_ASSESSABLE', s, 'Sequential stimulus lacks ordering information.')

    environment_roles = {'sacrificial_electron_donor', 'pollutant_reactant', 'solvent', 'electrolyte',
                         'electron_scavenger', 'hole_scavenger', 'superoxide_scavenger', 'hydroxyl_scavenger', 'oxidant'}
    for a in x.get('test_additives', []):
        structural = a.get('structural_component', a.get('part_of_synthesized_material'))
        if a.get('role') in environment_roles and structural is True:
            emit('ERROR', 'ADDITIVE_AS_COMPONENT', a, 'Environmental reagent was asserted as a structural component.')
        if structural is None or not any(a.get(k) for k in ('introduced_when', 'introduced_at')):
            emit('WARNING', 'ADDITIVE_ROLE_NOT_ASSESSABLE', a, 'Membership or introduction timing is not established.')
    for c in x.get('material_components', []):
        if c.get('phase_basis') == 'formula_only' or c.get('defect_basis') == 'formula_only':
            emit('ERROR', 'FORMULA_INFERENCE', c, 'Phase/defect identity cannot be established from formula alone.')
    for s in x.get('samples', []):
        if s.get('measured_loading') is not None and s.get('loading_basis') in {'precursor_ratio', 'nominal'}:
            emit('ERROR', 'NOMINAL_AS_MEASURED', s, 'Nominal precursor ratio asserted as measured loading.')
    for link in x.get('sample_components', []):
        component = idx['material_components'].get(link.get('component_id'), {})
        if component.get('role') in {'support', 'electrode_substrate', 'electrode_binder'} and link.get('role') == 'active_semiconductor':
            emit('ERROR', 'SUPPORT_AS_SEMICONDUCTOR', link, 'Structural support incorrectly assigned semiconductor role.')

    assessments = []
    potential_duplicates = {}
    # Keep raw source diagnostics independently reproducible. Operations have
    # a second, stricter boundary, including the approved historical overlay.
    if overlay is None and any(historical(r) for table in ('measurements','mechanism_claims')
                               for r in x.get(table, [])):
        from psk_tmd.corpus.extraction.qc_overlay import build_overlay
        try:
            overlay = build_overlay(Path(root))
        except (OSError, ValueError, KeyError, ImportError) as error:
            emit('WARNING','QC_OVERLAY_UNAVAILABLE',{},str(error))

    def bind(row):
        test = idx['tests'].get(row.get('test_id'), {})
        sample = idx['samples'].get(row.get('sample_id'), {})
        condition = idx['conditions'].get(test.get('condition_id'), {})
        bound = dict(row)
        if ({row.get('measurement_id'),row.get('test_id'),row.get('sample_id'),
             test.get('condition_id')} & blockers or test.get('condition_id') in condition_blocks):
            bound['restriction'] = 'linked_review_or_condition'
        if sample.get('identity_status') in ('ambiguous','unresolved'):
            bound['restriction'] = 'unresolved_sample_identity'
        if not historical(row) and not (overlay and overlay.contains_record(row.get('measurement_id'))):
            bound.update(test=test, sample=sample, condition=condition)
            bound.setdefault('condition_id',test.get('condition_id'))
            bound.setdefault('conditions',condition)
            if isinstance(bound['conditions'],dict) and any(
                    k in condition and condition[k]!=v for k,v in bound['conditions'].items()):
                bound['conditions'] = dict(bound['conditions'],conflicts=['condition record differs'])
            bound.setdefault('material_id',sample.get('material_id'))
            bound.setdefault('sample_attribution_status',test.get('sample_attribution_status'))
            if test.get('sample_attribution_status') != 'explicit':
                bound['attribution'] = 'unresolved'
        return bound

    def operational(row):
        operands = parents(row)
        derived = isinstance(row.get('derivation'),dict)
        inputs = [bind(idx['measurements'].get(key, {'measurement_id':key,
                  'paper_id':row.get('paper_id')})) for key in operands]
        result = consume('derive' if derived else 'assess',bind(row),*inputs,overlay=overlay)
        return dict(operation=result['operation'], compatibility=result['technical_compatibility'],
                    reasons=result['reasons'], dependencies=sorted(result['qc_dependencies']),
                    quantitative_use=result['quantitative_use'], ml_eligible=False)

    for m in x.get('measurements', []):
        t = idx['tests'].get(m.get('test_id'), {})
        sample = idx['samples'].get(m.get('sample_id'), {})
        c = idx['conditions'].get(t.get('condition_id'), {})
        refs = [idx['provenance'].get(r, {}) for r in m.get('provenance_ids', [])]
        flags = set(numeric_audit.get(m['measurement_id'], {}).get('statuses', [])) & SOURCE_STATUSES
        reasons, blocking, incomplete, unassessable = [], False, False, False
        traceable = bool(refs) and all(r.get('pdf_file_pages') and r.get('document_id') and r.get('pdf_sha256') for r in refs)
        if traceable and (m.get('status') in {'reported', 'conflicting_source_assertion'} or 'SOURCE_CONFIRMED' in flags):
            flags.add('SOURCE_CONFIRMED')
        else:
            blocking = True; reasons.append('Source observation is not sufficiently traceable/checked.')
        attribution = t.get('sample_attribution_status') == 'explicit' and m.get('sample_id') == t.get('sample_id') and bool(sample)
        if sample.get('identity_status') in {'ambiguous', 'unresolved'} or m.get('attribution_status') == 'unresolved':
            attribution = False
        if not attribution:
            flags.add('ATTRIBUTION_UNCERTAIN'); blocking = True; reasons.append('Sample/test attribution requires review.')
        if m.get('value_origin') == 'unassigned_source_observation' and not m.get('attribution_provenance_ids'):
            flags.add('ATTRIBUTION_UNCERTAIN'); blocking = True
            emit('ERROR', 'UNSUPPORTED_OBSERVATION_ASSIGNMENT', m,
                 'An unassigned source observation was promoted without attribution evidence.')
        related = {m.get('measurement_id'), m.get('sample_id'), m.get('test_id'), t.get('condition_id')}
        if related & blockers:
            blocking = True; reasons.append('Accepted P0/P1 review applies to this record relationship.')
        if m.get('status') == 'conflicting_source_assertion' or c.get('condition_id') in condition_blocks or 'SOURCE_CONFLICT' in flags:
            flags.add('SOURCE_CONFLICT'); blocking = True; reasons.append('Unresolved source conflict; no preferred value chosen.')
        if m.get('status') == 'conflicting_source_assertion' and (m.get('is_replicate') or m.get('replicate_id')):
            emit('ERROR', 'CONFLICT_AS_REPLICATE', m, 'Conflicting assertions cannot be independent replicates.')
        quantity, unit = m.get('quantity_type'), m.get('original_unit')
        fit = m.get('fit_R2')
        if fit is not None:
            if not isinstance(fit, (int, float)) or isinstance(fit, bool) or not math.isfinite(fit):
                emit('WARNING', 'EMBEDDED_R2_NOT_ASSESSABLE', m, 'Embedded fit_R2 is not a finite scalar; retain for review.')
            # Never inherit the parent kinetic measurement's original_unit.
            fit_unit = m.get('fit_R2_unit')
            if fit_unit is not None and fit_unit not in {'1', 'dimensionless'}:
                emit('WARNING', 'EMBEDDED_R2_UNIT_ANNOTATION', m, 'Explicit R2 unit annotation requires source review; parent unit is not reassigned.')
            if m.get('fit_R2_is_primary_performance') is True:
                emit('WARNING', 'EMBEDDED_R2_ROLE_CONFLICT', m, 'Embedded R2 remains fit metadata, not a separate primary target.')
        value = m.get('value')
        if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value):
            emit('ERROR', 'NUMERIC_VALUE', m, 'Expected finite numeric assertion.'); blocking = True
        known_units = {'%', 'mmol/h', 'umol/h', 'μmol/h', 'µmol/h', 'mmol/g/h', 'umol/g/h', 'μmol/g/h',
                       'min^-1', 'min−1', '10^-2 min^-1', 'h^-1', 'mol/h', 'microA/cm2', 'mA/cm2', 'A/m2'}
        unit_recognition = recognize_hydrogen_unit(unit)
        scientific_unit = recognize_scientific_unit(unit)
        if (unit not in known_units and scientific_unit is None) or not quantity:
            emit('WARNING', 'UNIT_OR_QUANTITY_NOT_ASSESSABLE', m, 'Unit/quantity is missing or outside bounded recognized vocabulary; no repair attempted.')
            blocking = True; unassessable = True; reasons.append('Unit/quantity needs verification.')
        compatibility = metric_unit_compatibility(quantity, unit)
        if compatibility is False:
            emit('ERROR', 'METRIC_UNIT_INCOMPATIBLE', m, 'Quantity and unit meaning disagree; no repair or conversion attempted.')
            blocking = True; reasons.append('Metric/unit incompatibility.')
        if compatibility is None or (quantity == 'TOC_concentration' and unit == 'ppm'):
            emit('WARNING', 'METRIC_COMPATIBILITY_NOT_ASSESSED', m, 'Unsupported metric or concentration basis requires review; recognition is not scientific approval.')
            incomplete = True; unassessable = True
            reasons.append('Recognized unit does not establish metric compatibility.')
        # Explicit quantity names only: recognition never supplies duration/mass/area.
        hydrogen_quantity = str(quantity).lower()
        hydrogen_rates = {'hydrogen_evolution_rate', 'h2_evolution_rate',
                          'mass_normalized_h2_evolution_rate', 'area_normalized_h2_evolution_rate'}
        hydrogen_amounts = {'cumulative_h2', 'cumulative_hydrogen', 'h2_amount', 'hydrogen_amount'}
        mass_amounts = {'mass_normalized_h2_amount'}
        if hydrogen_quantity in hydrogen_rates | hydrogen_amounts | mass_amounts:
            dimension = unit_recognition['dimension'] if unit_recognition else None
            mismatch = (dimension is not None and
                        ((hydrogen_quantity in hydrogen_rates and dimension not in
                          {'absolute_rate', 'mass_normalized_rate', 'area_normalized_rate'}) or
                         (hydrogen_quantity in hydrogen_amounts and dimension != 'amount') or
                         (hydrogen_quantity in mass_amounts and dimension != 'mass_normalized_amount') or
                         (hydrogen_quantity == 'mass_normalized_h2_evolution_rate' and dimension != 'mass_normalized_rate') or
                         (hydrogen_quantity == 'area_normalized_h2_evolution_rate' and dimension != 'area_normalized_rate')))
            if mismatch or (unit_recognition is None and unit in known_units):
                emit('ERROR', 'UNIT_DIMENSION', m, 'Hydrogen quantity and explicit unit dimension disagree; no conversion inferred.')
                blocking = True; reasons.append('Hydrogen quantity/unit dimension mismatch.')
        if quantity and ('rate_constant' in quantity or quantity == 'hydrogen_evolution_rate') and unit == '%':
            emit('ERROR', 'UNIT_DIMENSION', m, 'Rate quantity incorrectly uses a percentage unit.'); blocking = True
        if m.get('derived') or isinstance(m.get('derivation'), dict):
            derivation_qc = validate_derivation(m, x.get('measurements', []))
            if derivation_qc['status'] != 'CONDITIONALLY_VALID':
                emit('WARNING', 'DERIVATION_NOT_ASSESSABLE', m, '; '.join(derivation_qc['findings']))
                blocking = True; unassessable = True
                reasons.append('Derived assertion requires traceable compatible operands and arithmetic.')
            else:
                incomplete = True
                reasons.append('Arithmetic/context validated conditionally; no scientific approval inferred.')
        if not m.get('measurement_basis'):
            incomplete = True; reasons.append('Measurement basis is not explicit.')
        if 'graph' in str(m.get('value_origin', '')).lower() and not m.get('digitization_provenance'):
            flags.add('GRAPH_REVIEW_REQUIRED'); blocking = True; reasons.append('Graph estimate lacks reproducible extraction evidence.')
        if 'GRAPH_REVIEW_REQUIRED' in flags:
            blocking = True
        if c.get('condition_id') in condition_risks:
            incomplete = True; unassessable = True; reasons.append('Condition applicability is not test-specific/typed.')
        if m.get('blocking_missing_fields'):
            incomplete = True; blocking = True; reasons.append('Explicit blocking missing fields: ' + ', '.join(m['blocking_missing_fields']))
        # Absence of pH/temperature/replicate counts alone is not a universal blocker.
        ancillary = [k for k in ('pH', 'temperature', 'replicate_count', 'irradiance') if c.get(k) is None]
        if ancillary or 'CONDITION_INCOMPLETE' in flags:
            incomplete = True
        local_reviews = [r for r in x.get('pending_reviews', []) if not r.get('affected_record_ids') and set(r.get('provenance_ids', [])) & set(m.get('provenance_ids', []))]
        if local_reviews:
            unassessable = True; incomplete = True; reasons.append('Unscoped source review shares provenance; exact applicability is NOT_ASSESSABLE.')
            if any(review_priorities.get(r.get('review_id')) not in
                   {'P2_NONBLOCKING_SCIENTIFIC_REVIEW', 'P3_OPTIONAL_ENRICHMENT'} for r in local_reviews):
                blocking = True
                reasons.append('Unscoped unresolved review may affect this assertion; withhold until review scope is established.')
        if incomplete:
            flags.add('CONDITION_INCOMPLETE')
        nonprimary = (m.get('is_primary_performance') is False or t.get('test_role') in {'supporting_characterization', 'mechanism_control', 'blank'} or
                      str(quantity).lower() in {'fit_r2', 'r_squared', 'r2'} or
                      any(q in str(quantity).lower() for q in ('photocurrent', 'impedance', 'scavenger', 'band_gap')))
        gate = operational(m)
        if blocking:
            gate['compatibility'] = 'RESTRICTED'
            gate['reasons'].append(dict(code='validator_veto',field='measurement_id',
                input_index=0,scope={'measurement_id':m['measurement_id']},
                references=m.get('provenance_ids',[])))
        # Legacy completeness ratings describe source evidence only. A typed
        # operation or reviewed dependency also vetoes the reuse recommendation.
        if gate['compatibility']=='RESTRICTED' and (historical(m) or gate['dependencies'] or
                'conditions' in m or 'attribution' in m or
                any(r['code'].startswith(('overlay_', 'unverified_overlay', 'dependency_',
                    'existing_restriction','isolated_assertion')) for r in gate['reasons'])):
            blocking = True
            reasons.append('Scientific operation restricted. See operation_guard for scope.')
        if nonprimary:
            flags.add('NOT_PRIMARY_ML_TARGET')
            recommendation = 'NOT_A_PRIMARY_TARGET'
            if m.get('is_primary_performance') is True:
                emit('WARNING', 'TARGET_ROLE_CONFLICT', m, 'Characterization/control was marked primary; advisory assessment excludes it.')
        elif blocking:
            recommendation = 'WITHHOLD_PENDING_REVIEW'
        elif incomplete or unassessable:
            recommendation = 'CONDITIONALLY_USABLE'
        else:
            recommendation = 'PROVISIONALLY_USABLE'
        sig = json.dumps([m.get(k) for k in ('sample_id', 'test_id', 'quantity_type', 'value', 'original_unit', 'time')], sort_keys=True)
        if sig in potential_duplicates:
            gate['compatibility'] = 'RESTRICTED'
            gate['reasons'].append(dict(code='potential_duplicate',field='measurement_id',
                input_index=0,scope={'measurement_id':m['measurement_id']},
                references=m.get('provenance_ids',[])))
            emit('WARNING', 'POTENTIAL_DUPLICATE', m, 'Same observation signature appears with different evidence; do not count mentions as replicates.')
            recommendation = 'NOT_A_PRIMARY_TARGET' if nonprimary else 'WITHHOLD_PENDING_REVIEW'
        potential_duplicates[sig] = m['measurement_id']
        assessment = dict(measurement_id=m['measurement_id'], paper_id=m.get('paper_id'), source_quality=sorted(flags),
                          quantitative_reuse=recommendation, reasons=reasons, nonblocking_missing_fields=ancillary,
                          not_assessable=unassessable, researcher_approved=False,
                          unit_recognition=unit_recognition, operation_guard=gate)
        assessments.append(assessment)
        emit('INFO' if recommendation in {'PROVISIONALLY_USABLE', 'NOT_A_PRIMARY_TARGET'} else 'WARNING',
             'QUANTITATIVE_REUSE', m, recommendation + ': ' + '; '.join(reasons),
             'Advisory only; preserve raw assertion and obtain researcher acceptance before training.')

    for observation in x.get('pending_reviews', []):
        if any(k.startswith('unassigned_source_observation') for k in observation):
            emit('INFO', 'UNASSIGNED_OBSERVATION_RETAINED', observation,
                 'Source observation remains outside assigned measurement targets; no sample or test invented.')

    mechanism_guards = []
    for claim in x.get('mechanism_claims', []):
        gate = consume('mechanism',claim,overlay=overlay)
        mechanism_guards.append(dict(claim_id=claim.get('claim_id'), reasons=gate['reasons'],
                                     compatibility=gate['technical_compatibility'],ml_eligible=False))
        if claim.get('ChargeTransferClass') is not None and claim['ChargeTransferClass'] not in ML_CLASSES:
            emit('ERROR', 'ML_ENUM', claim, 'Invalid ML class; unknown is not an ML class.')
        if claim.get('reviewed_mechanism_label') != 'unknown' and claim.get('confidence') not in {'high', 'medium', 'low'}:
            emit('ERROR', 'MECHANISM_CONFIDENCE', claim, 'Positive reviewed recommendation requires calibrated confidence.')
        if claim.get('review_status') is None:
            emit('WARNING', 'MECHANISM_APPROVAL_NOT_ASSESSABLE', claim, 'Review status unreported; no final label inferred.')

    if check_hashes:
        root = Path(root).resolve()
        for source in container.get('source_manifest', []):
            p = (root / source['path']).resolve()
            if not p.is_relative_to(root) or not p.is_file():
                emit('ERROR', 'SOURCE_PATH', {}, 'Missing/outside repository source: ' + source['path']); continue
            actual = hashlib.sha256(p.read_bytes()).hexdigest()
            if actual != source['sha256']:
                drift = allow_validator_code_drift and source['path'] in CODE_DEPENDENCIES
                emit('WARNING' if drift else 'ERROR', 'HISTORICAL_CODE_DRIFT' if drift else 'SOURCE_HASH', {},
                     'Source hash mismatch: ' + source['path'] + '; expected=' + source['sha256'] + '; actual=' + actual,
                     'Retain historical manifest; version current validator separately.' if drift else 'Stop and verify protected source integrity.')
            if source['path'].endswith('paper_document_registry_v0_1/registry_snapshot.json'):
                registry = json.loads(p.read_text(encoding='utf-8'))
                mappings = {r['paper_id']: r for r in registry['document_mappings']}
                for paper in x.get('papers', []):
                    m = mappings.get(paper['paper_id'], {})
                    if m.get('document_id') != paper.get('document_id') or m.get('mapping_status') != 'accepted':
                        emit('ERROR', 'CANONICAL_MAPPING', paper, 'Canonical document mapping mismatch.')
        for paper in x.get('papers', []):
            if paper.get('pdf_path'):
                entry = next((s for s in container.get('source_manifest', []) if s['path'] == paper['pdf_path']), None)
                if entry is None or entry['sha256'] != paper.get('sha256'):
                    emit('ERROR', 'PDF_MANIFEST', paper, 'Paper PDF/hash lacks a matching manifest entry.')

    inventories = {}
    for paper in idx['papers']:
        subset = [a for a in assessments if a['paper_id'] == paper]
        inventories[paper] = dict(total_numeric_assertions=len(subset),
            **{k: sum(a['quantitative_reuse'] == k for a in subset) for k in REUSE},
            source_conflicts=sum('SOURCE_CONFLICT' in a['source_quality'] for a in subset),
            uncertain_attribution=sum('ATTRIBUTION_UNCERTAIN' in a['source_quality'] for a in subset),
            not_assessable_cases=sum(a['not_assessable'] for a in subset))
    return dict(errors=[f['explanation'] for f in findings if f['severity'] == 'ERROR'],
                warnings=[f['explanation'] for f in findings if f['severity'] == 'WARNING'],
                findings=findings, counts=base['counts'], quantitative_assessments=assessments,
                mechanism_guards=mechanism_guards,
                quantitative_inventory=inventories, known_evidenced_physical_runs=len(run_ids),
                physical_run_total=None if unresolved_runs else len(run_ids),
                test_rows_with_unestablished_run_identity=unresolved_runs,
                scope='Advisory QC only; no source mutation, scientific adjudication, or training approval.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('artifact', type=Path)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    parser.add_argument('--review-artifact', type=Path, help='Read-only accepted audit supplying measurement/review restrictions.')
    parser.add_argument('--allow-validator-code-drift', action='store_true', help='Warn instead of fail ONLY for historical hashes of this validator and its focused test file.')
    parser.add_argument('--summary', action='store_true', help='Print compact counts; findings remain available without this flag.')
    args = parser.parse_args()
    review = json.loads(args.review_artifact.read_text(encoding='utf-8')) if args.review_artifact else None
    result = validate(json.loads(args.artifact.read_text(encoding='utf-8')), args.root, artifact=args.artifact,
                      review_context=review, allow_validator_code_drift=args.allow_validator_code_drift)
    display = result if not args.summary else {k: result[k] for k in ('errors', 'counts', 'quantitative_inventory', 'known_evidenced_physical_runs', 'physical_run_total', 'test_rows_with_unestablished_run_identity')}
    if args.summary:
        display['finding_counts'] = dict(Counter(f['severity'] for f in result['findings']))
        display['warning_rules'] = dict(Counter(f['rule_id'] for f in result['findings'] if f['severity'] == 'WARNING'))
    print(json.dumps(display, ensure_ascii=False))
    raise SystemExit(bool(result['errors']))

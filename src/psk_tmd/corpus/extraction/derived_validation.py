"""Four bounded formula checks; mathematical validity never grants approval.

Consumes existing measurement dictionaries. EvidenceObservation dictionaries
may use observation_id/numeric_value/metric_type with explicit context supplied
by an adapter; context is never inferred from candidate links.
"""
import math

FORMULAS = {
    'concentration_removal': ({'removal_percentage', 'dye_removal'}, 1),
    'cod_reduction': ({'COD_removal', 'COD_reduction_percent'}, 1),
    'toc_reduction': ({'TOC_removal', 'TOC_reduction_percent'}, 2),
    'relative_cycling_loss': ({'relative_loss_percent'}, 2),
}


def validate_derivation(output, observations):
    """Return a read-only advisory. Parents are ordered ratio or initial, final.

    derivation: formula_id, version='1', parent_ids, assumptions (nonempty list),
    decimal_places (0..6), review_status. Context requires paper_id, sample_id,
    test_id, assay_id, normalization_basis on output and every operand.
    """
    errors = []
    result = dict(status='NOT_ASSESSABLE', findings=errors, calculated_value=None,
                  researcher_approved=False, ml_eligible=False)
    d = output.get('derivation')
    if not isinstance(d, dict):
        errors.append('Legacy/missing free-text derivation has no verifiable operands')
        return result
    formula = d.get('formula_id')
    if formula not in FORMULAS or d.get('version') != '1':
        errors.append('Unsupported formula/version'); return result
    quantities, count = FORMULAS[formula]
    q = lambda r: r.get('quantity_type', r.get('metric_type'))
    value = lambda r: r.get('value', r.get('numeric_value'))
    ident = lambda r: r.get('measurement_id', r.get('observation_id'))
    index = {ident(r): r for r in observations}
    if None in index or len(index) != len(observations):
        errors.append('Missing/duplicate operand identity'); return result
    ids = d.get('parent_ids')
    if not isinstance(ids, list) or len(ids) != count or len(set(ids)) != count or any(i not in index for i in ids):
        errors.append('Missing/invalid parent observation IDs'); return result
    parents = [index[i] for i in ids]
    if ident(output) in ids:
        errors.append('Self-referential derivation')
    # Derived parents require independent validation; never trust chains or cycles.
    if any(p.get('derived') or p.get('evidence_kind') == 'derived_calculation' or p.get('derivation') for p in parents):
        errors.append('Derived parent lineage requires separate review; chains/cycles unsupported')
    for p in [output] + parents:
        if not isinstance(value(p), (int, float)) or isinstance(value(p), bool) or not math.isfinite(value(p)):
            errors.append('Missing/nonfinite numeric value')
        if not p.get('provenance_ids') and not p.get('source'):
            errors.append('Missing source provenance')
        if p.get('status') == 'conflicting_source_assertion' or p.get('conflicts') or p.get('blocking_missing_fields'):
            errors.append('Unresolved source conflict or blocking evidence')
    for key in ['paper_id', 'sample_id', 'test_id', 'assay_id', 'normalization_basis']:
        if output.get(key) is None or any(p.get(key) is None or p[key] != output[key] for p in parents):
            errors.append('Missing/mismatched context: '+key)
    if not isinstance(d.get('assumptions'), list) or not d['assumptions'] or any(not isinstance(a,str) or not a.strip() for a in d['assumptions']):
        errors.append('Explicit interpretation assumptions required')
    if d.get('review_status') not in {'pending', 'conditional', 'researcher_reviewed'}:
        errors.append('Missing review status')
    digits = d.get('decimal_places')
    if type(digits) is not int or not 0 <= digits <= 6:
        errors.append('Explicit bounded decimal rounding policy required')
    if q(output) not in quantities or output.get('original_unit') != '%':
        errors.append('Wrong output quantity/unit')
    if formula in {'concentration_removal', 'cod_reduction'}:
        expected = {'concentration_ratio', 'C/C0'} if formula == 'concentration_removal' else {'COD_ratio', 'COD/COD0'}
        if q(parents[0]) not in expected or parents[0].get('original_unit') not in {'1','dimensionless','C/C0','COD/COD0'}:
            errors.append('Wrong ratio operand quantity/unit')
    else:
        if parents[0].get('original_unit') != parents[1].get('original_unit') or not parents[0].get('original_unit'):
            errors.append('Incompatible operand units; no conversions inferred')
        if formula == 'toc_reduction' and (any(q(p) != 'TOC_concentration' for p in parents) or parents[0].get('original_unit') not in {'ppm','mg/L','g/L','µg/L'}):
            errors.append('TOC concentration operands required')
        if formula == 'relative_cycling_loss' and q(parents[0]) != q(parents[1]):
            errors.append('Cycling metrics differ')
        if isinstance(value(parents[0]), (int,float)) and value(parents[0]) <= 0:
            errors.append('Nonpositive initial denominator')
    if errors:
        result['status']='WITHHOLD_PENDING_REVIEW'; return result
    calculated = 100*(1-value(parents[0])) if count == 1 else 100*(value(parents[0])-value(parents[1]))/value(parents[0])
    result['calculated_value'] = calculated
    if not math.isfinite(calculated) or abs(value(output)-round(calculated,digits)) > 1e-9:
        errors.append('Result differs from declared rounded arithmetic')
        result['status']='WITHHOLD_PENDING_REVIEW'
    else:
        result['status']='CONDITIONALLY_VALID'
    return result

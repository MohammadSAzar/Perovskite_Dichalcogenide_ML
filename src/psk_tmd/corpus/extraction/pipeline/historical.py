"""H-only port. No overlay imports on the development route."""
from .operations import abstain
from .resolution import identity


def _closure(overlay, refs):
    """Follow both old and effective identifiers, including transitive parents."""
    manifest, active, vetoes = {}, set(), set()

    def visit(paper, key):
        if key in active:
            vetoes.add("dependency_cycle")
            return
        if key in manifest:
            return
        if len(active) >= 64 or len(manifest) >= 1024:
            vetoes.add("incomplete_closure")
            return
        try:
            view = overlay.effective(paper, key)
        except (ValueError, KeyError, TypeError):
            vetoes.add("missing_dependency")
            return
        manifest[key] = view
        active.add(key)
        if (view["restriction"] or view["isolated_assertions"] or
                view["quantitative_use"] == "WITHHELD" or view["batch07_blockers"]):
            vetoes.add("overlay_restriction")
        for row in (view["original"], view["effective"]):
            if (row.get("paper_id", paper) != paper or row.get("conflicts")
                    or row.get("blocking_missing_fields") or row.get("conflict_group")
                    or row.get("identity_status") in {"ambiguous", "conflicting", "unresolved"}
                    or row.get("sample_attribution_status") not in {None, "explicit"}):
                vetoes.add("unresolved_dependency")
            for field in ("sample_id", "test_id", "condition_id", "component_id", "sample_component_id"):
                linked = row.get(field)
                if linked and linked != key:
                    visit(paper, linked)
            direct = row.get("parent_observation_ids") or []
            formula = row.get("derivation")
            ordered = formula.get("parent_ids", []) if isinstance(formula, dict) else []
            if direct and ordered and direct != ordered:
                vetoes.add("inconsistent_parent_order")
            for parents in (direct, ordered):
                if not isinstance(parents, list) or not all(isinstance(p, str) for p in parents):
                    vetoes.add("invalid_parents")
                    continue
                for parent in parents:
                    visit(paper, parent)
        active.remove(key)

    for pair in refs:
        visit(*pair)
    return manifest, sorted(vetoes)


def historical_view(refs, revision, *, profile, operation="assess", target_unit=None):
    """Pin exact paper and measurement or mechanism claim pairs before requesting use.

    With revision=None, return only inspection evidence and a fresh revision.
    The scientific boundary always receives IDs, never projected values.
    """
    if profile != "historical":
        raise PermissionError("historical capability required")
    from ..qc_overlay import build_overlay
    overlay = build_overlay()
    final = overlay.final_dispositions()
    if not final["receipt"] or final["pending"]:
        raise PermissionError("incomplete approval")
    if not refs or len(set(refs)) != len(refs) or len({p for p, k in refs}) != 1:
        raise ValueError("one paper and unique references required")
    manifest, vetoes = _closure(overlay, refs)
    if any(k not in manifest for p, k in refs):
        return dict(guard=abstain("missing_dependency"), closure=manifest, release=False)
    views = [manifest[k] for p, k in refs]
    field = "claim_id" if operation == "mechanism" else "measurement_id"
    if any(v["effective"].get(field) != k for v, (_, k) in zip(views, refs)):
        raise ValueError(f"{field} references required")
    if operation not in {"assess", "convert", "compare", "aggregate", "derive", "mechanism"}:
        raise ValueError("unsupported operation")
    rows = [{"paper_id": p, field: k} for p, k in refs]
    current = identity(final["receipt"], refs, manifest, operation, target_unit)
    if revision != current:
        guard = abstain("unbound_revision" if revision is None else "stale_revision")
    elif vetoes:
        guard = abstain(vetoes[0])
    else:
        guard = overlay.validate_operation(operation, *rows, target_unit=target_unit)
    return dict(revision=current, views=views, receipt=final["receipt"], guard=guard,
                closure=manifest, vetoes=vetoes, release=False)

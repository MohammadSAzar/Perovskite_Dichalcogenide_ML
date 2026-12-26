"""Confirmed PDF grids. Each physical owner appears once, including empty cells."""
import re

from ..evidence import CandidateLink
from ..pdf_evidence import _observation, discover_tables, normalized, parse_number, region_text


def grid(page, spec):
    xs, ys = spec["x"], spec["y"]
    height, width = len(ys)-1, len(xs)-1
    if (not 0 < spec["headers"] < height or width < 2 or height*width > 256
            or any(sorted(set(v)) != list(v) for v in (xs, ys))):
        raise ValueError("invalid grid")
    spans = {}
    owners = {}
    for r, c, h, w in spec.get("spans", []):
        if not (0 <= r < r+h <= height and 0 <= c < c+w <= width):
            raise ValueError("invalid span")
        if r < spec["headers"] < r+h:
            raise ValueError("header crosses body")
        for i in range(r, r+h):
            for j in range(c, c+w):
                if (i, j) in owners:
                    raise ValueError("overlapping spans")
                owners[i, j] = (r, c)
        spans[r, c] = h, w
    cells = {}
    for r in range(height):
        for c in range(width):
            owner = owners.setdefault((r, c), (r, c))
            if owner != (r, c):
                continue
            h, w = spans.get(owner, (1, 1))
            cells[owner] = dict(row=r, column=c, span=[h, w],
                                **region_text(page, [xs[c], ys[r], xs[c+w], ys[r+h]]))
    return cells, owners


UNIT = re.compile(r"(?:[µμm]?mol(?:/[a-zA-Z0-9]+)+|%|min-1|h-1)(?![\w/])")


def read(page, source, spec, key, chains):
    table = spec["table"]
    caption = region_text(page, spec["caption"])
    notes = [region_text(page, box) for box in spec.get("notes", [])]
    if spec["strategy"] not in {"lines", "text"}:
        return dict(caption=caption, footnotes=notes), [], ["unsupported_layout"]
    discovery = discover_tables(source, strategy=spec["strategy"])
    data = dict(caption=caption, footnotes=notes, automatic=discovery)
    if not spec.get("confirmation"):
        return data, [], ["layout_confirmation_required"]
    cells, owners = grid(page, spec)
    data["cells"] = list(cells.values())
    n = spec["headers"]
    paths = [[cells[o] for o in dict.fromkeys(owners[r, c] for r in range(n))]
             for c in range(len(spec["x"])-1)]
    headers = [[f["text"] for f in path] for path in paths]
    data["header_paths"] = paths
    previous = chains.get(table)
    continuation = "continued" in caption["text"].lower()
    if (not re.fullmatch(re.escape(table) + r"(?: \(continued\))?", caption["text"])
            or caption["issues"] or any(not f["text"] or f["issues"] for p in paths for f in p)):
        return data, [], ["unverified_caption_or_header"]
    if continuation or previous:
        if (not previous or not continuation or previous["headers"] != headers
                or previous["page"] + 1 != source.pdf_file_page
                or previous["notes"] != [f["text"] for f in notes]):
            return data, [], ["ambiguous_continuation"]
        data["previous"] = previous["key"]
    chains[table] = dict(headers=headers, page=source.pdf_file_page, key=key,
                         notes=[f["text"] for f in notes])
    source = source.model_copy(update=dict(table_id=table, caption_reference=caption["text"],
                                          footnote_references=[f["text"] for f in notes]))
    roles = {"Sample", "Test", "Condition", "Material", "Reference"}
    labels = [p[-1] for p in headers]
    if any(labels.count(k) > 1 for k in roles):
        return data, [], ["ambiguous_roles"]
    results, issues = [], []
    for (r, c), cell in cells.items():
        if r < n:
            continue
        if cell["issues"] or cell["span"] != [1, 1]:
            issues.append(f"review_body_span_or_geometry_{r}_{c}")
            continue
        if labels[c] in roles:
            continue
        row = {label: cells[r, j]["text"] for j, label in enumerate(labels)
               if label in roles and (r, j) in cells and not cells[r, j]["issues"]
               and cells[r, j]["span"] == [1, 1]}
        scope = row.get("Reference", "")
        current = scope.casefold() == "present work"
        scope = "current" if current else ("literature" if re.fullmatch(r"\[\d+\]", scope) else "unknown")
        problems = []
        if not current or not all(row.get(k) for k in roles):
            problems.append("unverified_owner_or_context")
        display = cell["text"]
        marker = display.endswith("*")
        related = [f for f in notes if f["text"].startswith("*")] if marker else []
        if marker and (len(related) != 1 or related[0]["issues"]):
            problems.append("ambiguous_footnote")
        units = set(UNIT.findall(" ".join(headers[c] + [display] + [f["text"] for f in related])))
        unit = next(iter(units)) if len(units) == 1 else None
        if not unit:
            problems.append("missing_or_conflicting_unit")
        value = normalized(display.removesuffix("*")).strip()
        qualifier = value[:1] if value.startswith(("<", ">", "~", "≤", "≥")) else ""
        scalar = value[len(qualifier):].strip()
        if unit and scalar.endswith(unit):
            scalar = scalar[:-len(unit)].strip()
        parts = scalar.split("±")
        number = parse_number(parts[0]) if len(parts) <= 2 else None
        error = parse_number(parts[1]) if len(parts) == 2 else None
        if number is None or qualifier or (len(parts) == 2 and (error is None or error < 0)):
            problems.append("missing_or_qualified_value")
        links = [CandidateLink(entity_type=k.lower(), entity_id=row[k], status="candidate",
                               evidence_reference=f"{key}:row:{r}")
                 for k in ("Sample", "Test", "Condition") if row.get(k) and current]
        obs = _observation(source, f"{key}:{r}:{c}", display, unit, number, labels[c],
                           headers=headers[c], row=row.get("Sample"), links=links,
                           conflicts=problems, basis=None)
        if error is not None:
            obs = obs.model_copy(update=dict(uncertainty_description=display))
        results.append(dict(kind="table_cell", row=r, column=c, labels=row, scope=scope,
                            qualifier=qualifier, missing=display in ("", "-", "NA"), review=problems,
                            uncertainty=error, notes=related, observation=obs))
        issues.extend(problems)
    return data, results, sorted(set(issues))

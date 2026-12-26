"""Development acquisition. A reader cannot publish an effective measurement."""
from xml.etree.ElementTree import ParseError

import pymupdf

from .. import scientific_rules
from ..evidence import SourceLocation
from ..pdf_evidence import region_text
from . import figures, supplements, tables
from .contracts import LIMITS, digest
from .operations import abstain
from .store import encode, partition
from .text import discover as native_discovery, native_mentions


def discover(path):
    if path.suffix == ".csv":
        return supplements.csv_units(path)
    return native_discovery(path)


def read(path, record, unit, spec, key, chains):
    mode = spec["reader"]
    if mode == "csv" and path.suffix == ".csv":
        items, issues = supplements.cells(unit["regions"])
        return dict(rows=[r["id"] for r in unit["regions"]]), items, issues
    if mode == "native_text" and path.suffix in {".xml", ".pdf"}:
        parts, items = [], []
        for f in unit["regions"]:
            fragment = dict(f)
            for item in native_mentions(fragment):
                items.append(dict(item, candidate_kind="mention", fragment=f["id"]))
            parts.append(fragment)
        issues = sorted({reason for item in items for reason in item.get("review", [])})
        if not parts and path.suffix == ".pdf":
            with pymupdf.open(path) as pdf:
                page = pdf[unit["unit"]-1]
                images = figures.raster_regions(page)
                if images:
                    evidence = dict(fragments=[], raster_regions=images, page=unit["unit"])
                    if page.rect.get_area() <= 2000000 and not page.rotation:
                        evidence.update(render=digest(page.get_pixmap().tobytes("png")),
                                        transform="full page, 1 pixel/point, origin upper left")
                    return evidence, [], ["unsupported_raster_only"]
                return dict(fragments=[]), [], ["unsupported_no_native_text"]
        return dict(fragments=parts), items, issues if parts else ["unsupported_scan"]
    if path.suffix != ".pdf" or mode not in {
            "table", "caption", "prose", "printed", "plot", "characterization", "columns"}:
        return {}, [], ["unsupported_reader"]
    doc = record["identity"]
    source = SourceLocation(paper_id=doc["paper_id"], document_id=doc["document_id"],
                            document_version=doc["source_version"], pdf_path=str(path),
                            pdf_sha256=doc["sha256"], pdf_file_page=unit["unit"], section=None,
                            table_id=None, figure_id=None, panel_id=None, caption_reference=None,
                            footnote_references=[], source_description=key)
    with pymupdf.open(path) as pdf:
        page = pdf[unit["unit"]-1]
        if page.rotation:
            return {}, [], ["unsupported_rotation"]
        if mode == "columns":
            parts = [region_text(page, b) for b in spec["boxes"]]
            words = [tuple(w[:5]) for w in page.get_text("words")]
            if (not spec.get("confirmation") or not words or any(p["issues"] for p in parts)
                    or sorted(words) != sorted(tuple(w) for p in parts for w in p["words"])):
                return dict(parts=parts), [], ["ambiguous_reading_order"]
            items = []
            for i, part in enumerate(parts):
                part["raw"] = part["text"]
                items.extend(dict(c, candidate_kind="mention", part=i) for c in native_mentions(part))
            issues = sorted({reason for item in items for reason in item.get("review", [])})
            return dict(parts=parts), items, issues
        if mode == "table":
            return tables.read(page, source, spec, key, chains)
        return figures.read(page, source, spec, key)


def append_candidate(record, key, i, item, issues):
    obs = item.pop("observation", None)
    if obs is None:
        route = "companion"
        guard = abstain("existing_restriction" if record["withheld"] else "native_candidate_only")
    else:
        # Keep uncertain links as candidates. Rebase the artifact locator for replay.
        obs = obs.model_copy(update={"source": obs.source.model_copy(
            update={"pdf_path": record["name"]})})
        context = dict(provenance_ids=[key], attribution="unresolved")
        if record["withheld"]:
            context["quantitative_use"] = "WITHHELD"
        guard = scientific_rules.evaluate_evidence(
            "assess", [obs], {obs.observation_id: context})
        if guard["technical_compatibility"] != "RESTRICTED":
            raise RuntimeError("unresolved acquisition cannot authorize numeric use")
        item["observation"] = obs.model_dump(mode="json")
        route = "native-compatible"
    review = bool(item.get("review", issues))
    item.update(id=f"{key}:candidate:{i}", route="quarantined" if review else route)
    record["assertions"].append(dict(region_ref=key, candidate=item,
                                     binding=dict(status="AMBIGUOUS" if review else "CANDIDATE"),
                                     operation_guard=guard))


def terminal(record, attempts, task, status, issues, count=0):
    detection = "candidates_present" if count else ("none_detected" if status == "complete" else "unknown")
    task.update(terminal=status, detection=detection, issues=issues, candidates=count,
                review_required=bool(issues))
    record["tasks"].append(task)
    attempts.append(dict(stage=task["reader"], key=task["key"], action=status))


def unavailable(record, request, attempts, status, reason):
    record.update(status=status, reason=reason, discovered_units=0)
    for i, spec in enumerate(request.get("tasks") or [{"reader": "discovery"}]):
        terminal(record, attempts, dict(reader=spec["reader"], scope=spec,
                 key=f"{record['name']}:{i}"), status, [reason])
    return record


def acquire(path, record, request, root, config, attempts):
    record.update(request=request, role=request["role"])
    if path.suffix not in {".pdf", ".xml", ".csv"}:
        return unavailable(record, request, attempts, "unsupported", "unsupported_format")
    if not path.stat().st_size:
        return unavailable(record, request, attempts, "inaccessible", "empty_source")
    if len(request.get("tasks", [])) > LIMITS["regions"]:
        raise ValueError("reader task budget")
    key = digest(encode(["native/0.1", record["revision"], config]))
    try:
        (units, info), action = partition(root, key, lambda: discover(path))
    except (ParseError, ValueError, RuntimeError, RecursionError, pymupdf.FileDataError) as exc:
        if (root / "commits" / (key + ".json")).exists():
            raise
        record["diagnostic"] = dict(type=type(exc).__name__, message=str(exc))
        return unavailable(record, request, attempts, "failed", "discovery_failed")
    attempts.append(dict(stage="discovery", key=key, action=action))
    record.update(discovery_commit=key, reader=info, discovered_units=len(units))
    for i in range(max(len(units), record["expected_units"])):
        parts = units[i] if i < len(units) else dict(regions=[])
        status = "missing" if i >= len(units) else ("discovered" if parts["regions"] else "no_native_text")
        for j, part in enumerate(parts["regions"]):
            part["id"] = f"{record['revision']}:{i+1}:{j}"
        record["units"].append(dict(parts, status=status, unit=i+1, tasks=[]))
    specs = list(request.get("tasks", []))
    for unit in record["units"]:
        if not any(t.get("unit", 1) == unit["unit"] for t in specs):
            specs.append(dict(unit=unit["unit"], reader="csv" if path.suffix == ".csv" else "native_text"))
    chains = {}
    seen = set()
    for spec in specs:
        index = spec.get("unit", 1)
        ref = digest(encode([record["revision"], spec]))
        if ref in seen:
            raise ValueError("duplicate requested task")
        seen.add(ref)
        confirmed = spec.get("confirmation")
        configured = spec["reader"] not in {"native_text", "csv"}
        task = dict(key=ref, reader=spec["reader"], scope=spec,
                    layout_origin="configured" if configured else "native",
                    automation="deterministic", assistance="manual_layout" if configured else "none",
                    confirmation=confirmed)
        if 1 <= index <= len(record["units"]):
            record["units"][index-1]["tasks"].append(ref)
        if not 1 <= index <= len(units):
            terminal(record, attempts, task, "inaccessible", ["missing_unit"])
            continue
        unit = record["units"][index-1]
        try:
            data, items, issues = read(path, record, unit, spec, ref, chains)
        except (ValueError, KeyError, IndexError) as exc:
            terminal(record, attempts, task, "failed", [str(exc)])
            continue
        task["evidence"] = data
        for j, item in enumerate(items):
            append_candidate(record, ref, j, item, issues)
        status = ("complete" if not issues else "partial" if items else
                  "unsupported" if issues[0].startswith("unsupported") else "abstained")
        terminal(record, attempts, task, status, issues, len(items))
    statuses = {t["terminal"] for t in record["tasks"]}
    record["status"] = (next(iter(statuses)) if len(statuses) == 1 else "partial")
    if len(units) != record["expected_units"] and record["status"] == "complete":
        record["status"] = "partial"
    return record

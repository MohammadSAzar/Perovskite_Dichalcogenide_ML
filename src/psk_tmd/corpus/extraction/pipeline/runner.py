"""One source at a time. Only synthetic development input is admitted."""
from collections import Counter
from pathlib import Path
import platform
from time import perf_counter
from uuid import uuid4
from xml.etree.ElementTree import ParseError

import pymupdf

from .contracts import LIMITS, VERSION, digest, register
from .operations import abstain, request_operation
from . import regions, supplements
from .integration import integrate
from .store import encode, partition, publish
from .text import bind_explicit, discover, read_text


def versions():
    here = Path(__file__).parent
    dependencies = [here / (n + ".py") for n in
                    ("contracts", "runner", "text", "operations", "store",
                     "regions", "tables", "figures", "supplements", "fixtures",
                     "resolution", "context", "review", "integration")]
    dependencies += [here.parent / (n + ".py") for n in
                     ("scientific_rules", "scientific_validation", "evidence",
                      "quantitative_qc", "derived_validation", "passages", "pdf_evidence", "mechanism")]
    dependencies.append(here.parents[1] / "band_material_assignment.py")
    dependencies += [here.parents[1] / "documents" / (n + ".py")
                     for n in ("pdf_text", "xml_text", "identity", "document", "sections")]
    return dict(python=platform.python_version(), pdf=pymupdf.VersionBind,
                modules={p.stem: digest(p.read_bytes()) for p in dependencies})


def process(slot, root, config, attempts):
    record = dict(name=slot.name, expected_units=slot.expected_units,
                  supplied_digest=digest(slot.data),
                  requested_digest=slot.digest, units=[], tasks=[], assertions=[],
                  withheld=slot.withheld)
    try:
        doc = register(slot)
    except ValueError as exc:
        if slot.acquisition is not None:
            return regions.unavailable(record, slot.acquisition, attempts, "failed", str(exc))
        return dict(record, status="failed", reason=str(exc))
    revision = digest(encode(doc.model_dump(mode="json")))
    source = root / "sources" / revision / doc.local_path
    publish(source, slot.data)
    record.update(identity=doc.model_dump(mode="json"), revision=revision)
    if slot.acquisition is not None:
        return regions.acquire(source, record, slot.acquisition, root, config, attempts)
    if source.suffix not in {".pdf", ".xml"}:
        return dict(record, status="unsupported", reason="unsupported_format")
    key = digest(encode([revision, config]))
    try:
        (units, info), action = partition(root, key, lambda: discover(source))
    except ParseError as exc:
        attempts.append(dict(stage="discovery", key=key, action="failed", reason="malformed_xml"))
        line, column = exc.position
        return dict(record, status="failed", reason="malformed_xml",
                    diagnostic=dict(type="ParseError", code=exc.code, message=str(exc),
                                    line=line, column=column))
    except (ValueError, RuntimeError, RecursionError) as exc:
        # Integrity errors must abort publication, unlike malformed fixture content.
        if (root / "commits" / (key + ".json")).exists():
            raise
        return dict(record, status="failed", reason="discovery_failed",
                    diagnostic=type(exc).__name__)
    attempts.append(dict(stage="discovery", key=key, action=action))
    record.update(discovery_commit=key, reader=info, discovered_units=len(units))
    incomplete = len(units) != slot.expected_units
    for index in range(max(len(units), slot.expected_units)):
        unit = units[index] if index < len(units) else dict(regions=[])
        status = ("missing" if index >= len(units) else
                  "discovered" if unit["regions"] else "no_native_text")
        incomplete |= status != "discovered"
        record["units"].append(dict(unit=index + 1, status=status, **unit))
        for number, region in enumerate(unit["regions"], 1):
            ref = f"{revision}:{index + 1}:{number}"
            region["id"] = ref
            candidates = read_text(region)
            record["tasks"].append(dict(key=ref, reader="native_text", terminal="complete",
                                        detection="candidates_present" if candidates else "none_detected"))
            attempts.append(dict(stage="text", key=ref, action="processed"))
            for ordinal, candidate in enumerate(candidates, 1):
                candidate["id"] = f"{ref}:{ordinal}"
                binding = bind_explicit(candidate, region)
                record["assertions"].append(dict(region_ref=ref, candidate=candidate,
                                                 binding=binding))
    regions_by_id = {r["id"]: r for u in record["units"] for r in u["regions"]}
    multiple = len(record["assertions"]) > 1
    for item in record["assertions"]:
        if multiple or incomplete:
            reason = "multiple_assertions" if multiple else "incomplete_discovery"
            item["binding"] = dict(status="ABSTAINED", reason=reason,
                                   alternative=item["binding"])
            guard = abstain(reason)
        else:
            guard = request_operation("convert", (
                slot, doc, regions_by_id[item["region_ref"]], item["candidate"],
                item["binding"]), "development")
        item["operation_guard"] = guard
    record["status"] = ("partial" if record["tasks"] else "failed") if incomplete else "complete"
    return record


def run(plan, *, replay_receipts=()):
    if plan.profile != "development" or not 1 <= len(plan.slots) <= LIMITS["sources"]:
        raise ValueError("development profile and bounded source count required")
    if len({s.name for s in plan.slots}) != len(plan.slots):
        raise ValueError("duplicate document identity")
    start = perf_counter()
    config = dict(version=VERSION, profile=plan.profile, limits=LIMITS.copy(),
                  implementations=versions(), target_unit="µmol/h")
    root = Path(plan.output) / "synthetic-slice-v1"
    attempts = []
    records = []
    for slot in sorted(plan.slots, key=lambda s: s.name):
        t = perf_counter()
        record = process(slot, root, config, attempts)
        records.append(record)
        attempts.append(dict(stage="source", name=slot.name, bytes=len(slot.data),
                             seconds=perf_counter() - t, status=record["status"]))
    if any(s.acquisition is not None for s in plan.slots):
        for record, slot in zip(records, sorted(plan.slots, key=lambda s: s.name)):
            record.setdefault("role", (slot.acquisition or {}).get("role", "main"))
            record["availability"] = ("unavailable" if not slot.data else
                                      "verified" if "revision" in record else "unverified")
        supplements.link(records, attempts)
    tasks = [t for r in records for t in r["tasks"]]
    claims = [a for r in records for a in r["assertions"]]
    coverage = dict(requested_sources=len(records),
                    source_status=dict(Counter(r["status"] for r in records)),
                    requested_units=sum(s.expected_units for s in plan.slots),
                    discovered_units=sum(r.get("discovered_units", 0) for r in records),
                    requested_text_tasks=sum(t["reader"] == "native_text" for t in tasks),
                    unit_status=dict(Counter(u["status"] for r in records for u in r["units"])),
                    terminals=dict(Counter(t["terminal"] for t in tasks)),
                    candidates=len(claims),
                    resolution=dict(Counter(a["binding"]["status"] for a in claims)),
                    guards=dict(Counter(a["operation_guard"]["technical_compatibility"]
                                        for a in claims)),
                    scientific_recall="NOT_ASSESSED")
    report = dict(config=config, sources=records, coverage=coverage,
                  mechanism_guards=[], preparation="NOT_APPLICABLE",
                  later_scope=["tables", "graphs", "OCR", "models", "historical review",
                               "cross-source resolution", "mechanisms", "benchmark", "release"])
    if any(s.acquisition is not None for s in plan.slots):
        report["acquisition_version"] = "native/0.1"
        report["later_scope"][:2] = ["automatic complex layouts", "advanced graphs"]
        coverage.update(requested_tasks=len(tasks),
                        availability={role: dict(Counter(r["availability"] for r in records
                                                         if r["role"] == role))
                                      for role in ("main", "supplement")},
                        native_regions=sum(len(u["regions"]) for r in records for u in r["units"]),
                        review_tasks=sum(bool(t.get("review_required")) for t in tasks),
                        routes=dict(Counter(a["candidate"].get("route", "slice") for a in claims)),
                        readers=dict(Counter(t["reader"] for t in tasks)))
    ledger = report["scientific_resolution"] = integrate(records, replay_receipts)
    report["mechanism_guards"] = [c["mechanism_guard"] for w in ledger["works"].values()
                                  for c in w["claims"].values()]
    if ledger["works"]:
        report["preparation"] = "explicit_lineage_only"
        report["later_scope"] = ["general resolution", "OCR", "models", "historical review",
                                 "mechanism adjudication", "benchmark", "release"]
    data = encode(report)
    ref = digest(data)
    publish(root / "reports" / (ref + ".json"), data)
    manifest = dict(schema=VERSION, semantic_sha256=ref,
                    report=f"reports/{ref}.json", coverage=coverage)
    publish(root / "runs" / (ref + ".json"), encode(manifest))
    publish(root / "attempts" / (uuid4().hex + ".json"),
            encode(dict(run=ref, attempts=attempts, seconds=perf_counter() - start,
                        report_bytes=len(data), peak_memory="NOT_MEASURED")))
    return manifest


def run_historical(refs, revision, *, profile, operation="assess", target_unit=None):
    """Separate H capability. Development and blind plans cannot load this port."""
    if profile != "historical":
        raise PermissionError("historical capability required")
    from .historical import historical_view
    return historical_view(refs, revision, profile=profile, operation=operation,
                           target_unit=target_unit)

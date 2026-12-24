"""Independent synthetic oracles for the development slice. No corpus access."""
from dataclasses import replace
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import runpy
import sys

import pymupdf
import pytest

from psk_tmd.corpus.documents.identity import DocumentIdentity
from psk_tmd.corpus.extraction import scientific_validation
from psk_tmd.corpus.extraction.evidence import EvidenceObservation
from psk_tmd.corpus.extraction.pipeline.contracts import (
    EXAMPLE, Plan, demo, fixture, pdf_bytes,
)
from psk_tmd.corpus.extraction.pipeline.runner import run
from psk_tmd.corpus.extraction.pipeline.operations import request_operation


def execute(root, *slots):
    result = run(Plan(root, slots) if slots else demo(root))
    data = (root / "synthetic-slice-v1" / result["report"]).read_bytes()
    assert hashlib.sha256(data).hexdigest() == result["semantic_sha256"]
    return json.loads(data)


def single(root, text, **opts):
    slot = fixture("synthetic-experiment.pdf", pdf_bytes(text), **opts)
    return execute(root, slot)["sources"][0]["assertions"][0]


def test_pdf_guard_contract(tmp_path, monkeypatch):
    calls = []
    original = scientific_validation.consume

    def trace(operation, primary, **kwargs):
        calls.append((operation, primary["sample_id"]))
        return original(operation, primary, **kwargs)

    monkeypatch.setattr(scientific_validation, "consume", trace)
    item = single(tmp_path, EXAMPLE)
    assert calls == [("convert", "A-2")]
    guard = item["operation_guard"]
    assert guard["technical_compatibility"] == "SUPPORTED"
    assert Decimal(guard["converted"]["value"]) == 2000
    assert guard["converted"]["unit"] == "µmol/h"
    assert guard["quantitative_use"] == "NO_RELEASE_GRANTED"
    assert not guard["ml_eligible"] and not guard["publication"]
    row = guard["submitted_evidence"][0]
    assert row["measurement_id"] == item["candidate"]["id"]
    assert row["material_id"] == "SrTiO3/MoS2"
    assert row["test_id"] == "T1" and row["condition_id"] == "C1"
    assert "normalizing_mass_g" not in row["conditions"]
    obs = EvidenceObservation.model_validate({k: row[k] for k in EvidenceObservation.model_fields})
    assert obs.source.pdf_file_page == 1
    assert (obs.original_displayed_value, obs.original_unit) == ("2", "mmol/h")
    assert obs.metric_type == "H2_evolution_rate"
    assert {link.evidence_reference for link in obs.candidate_links} == {item["region_ref"]}


def test_default_plan_and_native_anchors(tmp_path):
    result = execute(tmp_path)
    assert result["coverage"]["source_status"] == {"complete": 3}
    assert result["coverage"]["guards"] == {"SUPPORTED": 1, "RESTRICTED": 2}
    assert result["coverage"]["scientific_recall"] == "NOT_ASSESSED"
    xml, pdf, missing = result["sources"]
    native = xml["units"][0]["regions"][0]
    assert "page" not in native and "bbox" not in native
    assert native["raw"] == EXAMPLE
    assert native["nodes"][1]["path"].endswith("/sub[1]")
    for node in native["nodes"]:
        assert native["raw"][slice(*node["span"])] == node["text"]
    assert xml["assertions"][0]["operation_guard"]["reasons"][0]["code"] == "native_xml_companion_only"
    identity = DocumentIdentity.model_validate(pdf["identity"])
    path = tmp_path / "synthetic-slice-v1" / "sources" / pdf["revision"] / identity.local_path
    assert hashlib.sha256(path.read_bytes()).hexdigest() == identity.sha256
    with pymupdf.open(path) as doc:
        blocks = doc[0].get_text("blocks")
        for region in pdf["units"][0]["regions"]:
            assert blocks[region["block"] - 1][4] == region["raw"]
    veto = missing["assertions"][0]["operation_guard"]
    assert "converted" not in veto
    assert any(r["field"] == "normalization_basis" for r in veto["reasons"])
    assert veto["submitted_evidence"][0]["original_unit"] == "mmol/g/h"
    assert veto["technical_compatibility"] == "RESTRICTED"
    reasons = [(r["code"], r["field"]) for r in veto["reasons"]]
    assert reasons.count(("missing_context", "normalization_basis")) == 1
    assert all(code != "missing_or_invalid_value" for code, _ in reasons)
    assert ("rate_or_basis_dimension", "original_unit") in reasons
    assert ("unsupported_conversion", "target_unit") in reasons
    row = veto["submitted_evidence"][0]
    assert row["original_displayed_value"] == "2"
    assert row["numeric_value"] == row["value"] == 2.0
    assert row["normalization_basis"] is None
    assert row["missingness"] == ["normalization_basis"]
    assert veto["quantitative_use"] == "NO_RELEASE_GRANTED"
    assert not veto["ml_eligible"] and not veto["publication"]


@pytest.mark.parametrize("change,reason", [
    ("H2 production rate: 3 mmol/h.", "missing_sample"),
    ("Sample B and sample C gave 3 mmol/h.", "ambiguous_sample"),
    ("Sample B did not produce 3 mmol/h.", "negated_assertion"),
    (EXAMPLE.replace("pH 7, ", ""), "unsupported_or_incomplete_context"),
    (EXAMPLE.replace("2 mmol/h", "2 mmol/h or mol/h"), "unsupported_or_incomplete_context"),
])
def test_unresolved_assertions(tmp_path, change, reason):
    item = single(tmp_path, change)
    assert item["binding"]["reason"] == reason
    assert item["candidate"]["displayed"]
    assert "converted" not in item["operation_guard"]


@pytest.mark.parametrize("unit", ["mmol", "mmol/g/h", "mmol/cm2/h", "mystery"])
def test_wrong_dimensions(tmp_path, unit):
    item = single(tmp_path, EXAMPLE.replace("mmol/h", unit))
    assert "converted" not in item["operation_guard"]
    assert item["candidate"]["unit"] == unit


def test_withholding_survives_discovery_reuse(tmp_path):
    assert "converted" in single(tmp_path, EXAMPLE)["operation_guard"]
    guard = single(tmp_path, EXAMPLE, withheld=True)["operation_guard"]
    assert any(r["code"] == "existing_restriction" for r in guard["reasons"])
    assert "converted" not in guard


def test_detached_fragment_cannot_replace_source(tmp_path):
    slot = fixture("synthetic-original.pdf", pdf_bytes(EXAMPLE))
    record = execute(tmp_path, slot)["sources"][0]
    item = record["assertions"][0]
    region = next(r for r in record["units"][0]["regions"] if r["id"] == item["region_ref"])
    region["raw"] = region["raw"].replace("A-2", "A-3")
    guard = request_operation("convert", (
        slot, DocumentIdentity.model_validate(record["identity"]), region,
        item["candidate"], item["binding"]), "development")
    assert guard["reasons"] == [{"code": "fragment_mismatch"}]
    assert "converted" not in guard


def test_zero_and_uncertainty(tmp_path):
    text = EXAMPLE.replace("2 mmol/h", "0.0 ± 0.1 SD mmol/h")
    guard = single(tmp_path, text)["operation_guard"]
    assert guard["submitted_evidence"][0]["original_displayed_value"] == "0.0"
    assert Decimal(guard["converted"]["value"]) == 0
    assert Decimal(guard["converted"]["uncertainty"]["plus_minus"]) == 100
    assert "converted" not in single(tmp_path, text.replace(" SD", ""))["operation_guard"]


def test_distinct_source_revisions_and_bad_digest(tmp_path):
    first = fixture("synthetic-lab.pdf", pdf_bytes(EXAMPLE))
    second = fixture(first.name, pdf_bytes(EXAMPLE.replace("A-2", "Z-9")))
    one, two = [execute(tmp_path, s)["sources"][0] for s in (first, second)]
    assert one["revision"] != two["revision"]
    assert two["assertions"][0]["binding"]["fields"]["sample"] == "Z-9"
    failed = execute(tmp_path, replace(second, digest=first.digest))["sources"][0]
    assert failed["status"] == "failed" and not failed["assertions"]


def test_blank_missing_unsupported_and_malformed(tmp_path):
    result = execute(tmp_path,
        fixture("synthetic-empty.pdf", pdf_bytes(EXAMPLE, blank_page=True), expected_units=2),
        fixture("synthetic-missing.pdf", pdf_bytes(EXAMPLE), expected_units=2),
        fixture("synthetic-broken.xml", b"<article>"),
        fixture("synthetic-scan.png", b"unsupported"))
    broken = next(r for r in result["sources"] if r["name"] == "synthetic-broken.xml")
    assert (broken["status"], broken["reason"]) == ("failed", "malformed_xml")
    detail = broken["diagnostic"]
    assert (detail["type"], detail["line"], detail["column"]) == ("ParseError", 1, 9)
    assert not (broken["units"] or broken["tasks"] or broken["assertions"])
    assert "discovery_commit" not in broken
    root = tmp_path / "synthetic-slice-v1"
    assert (root / "sources" / broken["revision"] / broken["identity"]["local_path"]).read_bytes() == b"<article>"
    log = json.loads(next((root / "attempts").iterdir()).read_bytes())
    failure = next(a for a in log["attempts"] if a.get("reason") == "malformed_xml")
    assert not (root / "commits" / (failure["key"] + ".json")).exists()
    assert result["coverage"]["source_status"] == {"partial": 2, "unsupported": 1, "failed": 1}
    assert result["coverage"]["unit_status"] == {"discovered": 2, "missing": 1, "no_native_text": 1}
    assert "SUPPORTED" not in result["coverage"]["guards"]
    tasks = [t for r in result["sources"] for t in r["tasks"]]
    assert len({t["key"] for t in tasks}) == len(tasks)


def test_two_columns_keep_alternatives(tmp_path):
    with pymupdf.open() as doc:
        page = doc.new_page()
        page.insert_text((30, 30), "Synthetic results across columns")
        page.insert_text((320, 100), "Sample R gave 5 mmol/h.")
        page.insert_text((30, 80), "Sample L gave 7 mmol/h.")
        data = doc.tobytes(no_new_id=True)
    record = execute(tmp_path, fixture("synthetic-columns.pdf", data))["sources"][0]
    assert [a["candidate"]["value"] for a in record["assertions"]] == ["7", "5"]
    assert all(a["binding"]["reason"] == "multiple_assertions" for a in record["assertions"])


def test_restart_and_corruption(tmp_path):
    plan = demo(tmp_path)
    first = run(plan)
    assert run(demo(tmp_path)) == first
    root = tmp_path / "synthetic-slice-v1"
    logs = [json.loads(f.read_bytes()) for f in (root / "attempts").iterdir()]
    assert len(logs) == 2
    assert sum(a["action"] == "reused" for log in logs for a in log["attempts"]
               if a["stage"] == "discovery") == 3
    next((root / "objects").iterdir()).write_bytes(b"{}")
    with pytest.raises(ValueError, match="corrupt discovery"):
        run(plan)


def test_profile_and_duplicate_denial(tmp_path):
    plan = demo(tmp_path)
    with pytest.raises(ValueError):
        run(replace(plan, profile="blind"))
    with pytest.raises(ValueError):
        run(replace(plan, slots=plan.slots * 2))
    assert not list(tmp_path.iterdir())


def test_cli_development(tmp_path, monkeypatch, capsys):
    script = Path(__file__).parents[3] / "scripts/run_scientific_pipeline.py"
    monkeypatch.setattr(sys, "argv", [str(script), "--profile", "development",
                                     "--plan", "synthetic", "--output", str(tmp_path)])
    monkeypatch.setattr(sys, "path", sys.path.copy())
    assert runpy.run_path(str(script))["main"]() == 0
    assert json.loads(capsys.readouterr().out)["coverage"]["requested_sources"] == 3

"""Independent development expectations for F1–8 and S8/S15."""
from dataclasses import replace
from decimal import Decimal
import hashlib
import json

import pytest

from psk_tmd.corpus.extraction.pipeline.contracts import Plan, fixture, pdf_bytes
from psk_tmd.corpus.extraction.pipeline.fixtures import (
    attachments, columns, graph_source, multimodal, panel_source, table_source,
)
from psk_tmd.corpus.extraction.pipeline.runner import run


def execute(root, *slots):
    result = run(Plan(root, slots) if slots else multimodal(root))
    folder = root / "synthetic-slice-v1"
    raw = (folder / result["report"]).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == result["semantic_sha256"]
    report = json.loads(raw)
    for record in report["sources"]:
        if "revision" in record:
            data = (folder / "sources" / record["revision"] / record["name"]).read_bytes()
            assert hashlib.sha256(data).hexdigest() == record["requested_digest"]
    return report


def one(root, slot):
    return execute(root, slot)["sources"][0]


def test_mixed_replay_and_authority(tmp_path):
    report = execute(tmp_path)
    assert execute(tmp_path) == report
    counts = report["coverage"]
    assert counts["requested_sources"] == 8
    assert counts["discovered_units"] == 9
    assert counts["scientific_recall"] == "NOT_ASSESSED"
    keys = [t["key"] for s in report["sources"] for t in s["tasks"]]
    assert len(set(keys)) == len(keys) == counts["requested_tasks"] == sum(counts["terminals"].values())
    assert len(list((tmp_path / "synthetic-slice-v1" / "attempts").glob("*.json"))) == 2
    for s in report["sources"]:
        for a in s["assertions"]:
            guard = a["operation_guard"]
            assert guard["quantitative_use"] == "NO_RELEASE_GRANTED"
            assert not guard["ml_eligible"] and not guard["publication"]
            if s["name"] == "synthetic-rate.pdf":
                assert Decimal(guard["converted"]["value"]) == 2000
            else:
                assert guard["technical_compatibility"] == "RESTRICTED"
                assert not guard.get("converted")
    assert counts["guards"]["SUPPORTED"] == 1


def test_identity_and_missing_page(tmp_path):
    slot = columns()
    bad = one(tmp_path, replace(slot, digest="0"*64))
    assert bad["status"] == "failed" and not bad["assertions"]
    page = one(tmp_path, replace(slot, expected_units=2))
    assert page["units"][1]["status"] == "missing"
    assert page["tasks"][1]["terminal"] == "inaccessible"
    assert page["tasks"][1]["detection"] == "unknown"


def test_columns_zero_uncertainty_and_unpaired_control(tmp_path):
    record = one(tmp_path, columns())
    parts = record["tasks"][0]["evidence"]["parts"]
    assert [p["text"] for p in parts] == [
        "Synthetic sample results", "A-2 gave 0.0 ± 0.1 mmol/h", "Control not improved"]
    c = next(a["candidate"] for a in record["assertions"] if a["candidate"].get("value") is not None)
    a, b = c["raw_span"]
    assert parts[1]["raw"][a:b] == "0.0 ± 0.1 mmol/h"
    assert (c["value"], c["error"], c["kind"]) == ("0.0", "0.1", None)
    assert all(a["binding"]["status"] != "RESOLVED" for a in record["assertions"])


def test_incomplete_column_order_and_scan(tmp_path):
    slot = columns()
    slot.acquisition["tasks"][0]["boxes"].pop()
    assert one(tmp_path, slot)["tasks"][0]["terminal"] == "abstained"
    scan = fixture("synthetic-pages.pdf", pdf_bytes("Text", blank_page=True),
                   expected_units=2, acquisition=dict(role="main"))
    assert one(tmp_path, scan)["tasks"][1]["terminal"] == "unsupported"


def test_grid_lineage_and_literature(tmp_path):
    record = one(tmp_path, table_source())
    first, second = record["tasks"]
    assert second["evidence"]["previous"] == first["key"]
    assert first["evidence"]["header_paths"][6][0]["span"] == [1, 2]
    assert first["evidence"]["cells"][0]["bbox"] == [20, 50, 85, 75]
    items = [a["candidate"] for a in record["assertions"]]
    assert len(items) == 8
    obs = items[0]["observation"]
    assert obs["column_header_path"] == ["H2 (mmol/h)", "Rate"]
    assert obs["numeric_value"] == 0 and items[0]["uncertainty"] == 0.1
    assert {l["entity_id"] for l in obs["candidate_links"]} == {"A-1", "T1", "C1"}
    assert items[1]["missing"] and items[1]["observation"]["numeric_value"] is None
    assert items[2]["scope"] == "literature" and items[2]["qualifier"] == "<"
    assert not items[2]["observation"]["candidate_links"]
    assert items[3]["missing"] and items[4]["observation"]["source"]["pdf_file_page"] == 2
    assert items[4]["notes"][0]["text"] == "* mmol/h"


def test_conflicting_continuation(tmp_path):
    record = one(tmp_path, table_source(changed=True))
    assert record["tasks"][1]["issues"] == ["ambiguous_continuation"]
    assert len(record["assertions"]) == 4
    assert record["tasks"][1]["evidence"]["cells"]


def test_footnote_conflict_and_hold(tmp_path):
    record = one(tmp_path, replace(table_source(conflict=True), withheld=True))
    a = record["assertions"][4]
    assert a["candidate"]["observation"]["original_unit"] is None
    assert "missing_or_conflicting_unit" in a["candidate"]["review"]
    assert "existing_restriction" in {r["code"] for r in a["operation_guard"]["reasons"]}


def test_overlapping_grid(tmp_path):
    slot = table_source()
    slot.acquisition["tasks"][0]["spans"].append([0, 6, 1, 1])
    record = one(tmp_path, slot)
    assert record["tasks"][0]["terminal"] == "failed" and not record["assertions"]


def test_panel_paths_and_assisted_point(tmp_path):
    record = one(tmp_path, panel_source())
    caption, printed, prose, peak, scale, arrow, point = [a["candidate"] for a in record["assertions"]]
    assert caption["panel"] == "Figure 2 (b)" and "21 %" in prose["displayed"]
    assert prose["numbers"][0]["value"] == 21
    label = printed["observation"]
    assert label["evidence_kind"] == "figure_label_numeric" and label["numeric_value"] == 0.12
    assert label["graph_reading"] is None and label["source"]["panel_id"] == "b"
    assert peak["value"] == 420 and scale["value"] == 5 and arrow["ml_class"] is None
    obs = point["observation"]
    assert obs["original_displayed_value"] is None and obs["numeric_value"] == 20
    assert obs["evidence_kind"] == "graph_digitized_estimate"
    evidence = record["tasks"][-1]["evidence"]
    assert evidence["render"] == obs["graph_reading"]["image_sha256"]
    coords = evidence["coordinates"][0]
    assert (coords["x"], coords["y"], coords["y_uncertainty"]) == (5, 20, 1)
    assert point["experimental_uncertainty"] is None


@pytest.mark.parametrize("case", ["log", "degenerate", "overlap", "multiple", "bar",
                                  "fitted", "stale", "legend", "empty", "S15"])
def test_plot_denial(tmp_path, case):
    slot = panel_source()
    spec = slot.acquisition["tasks"][-1]
    if case in {"log", "S15"}:
        spec["axes"][1]["scale"] = "logarithmic"
    if case == "degenerate":
        spec["axes"][0]["pixels"] = [60, 60]
    if case == "S15":
        spec.update(object="bar", overlap=True, series_count=2, point=None)
    spec.update({"overlap": dict(overlap=True), "multiple": dict(series_count=2),
                 "bar": dict(object="bar"), "fitted": dict(object="line"),
                 "stale": dict(image="0"*64), "legend": dict(legend=[300, 10, 390, 40]),
                 "empty": dict(point=[100, 50])}.get(case, {}))
    record = one(tmp_path, slot)
    task = record["tasks"][-1]
    assert task["terminal"] in {"unsupported", "abstained"} and task["issues"]
    assert not any(a["candidate"]["kind"] == "estimate" for a in record["assertions"])


def test_native_supplements(tmp_path):
    main, csv, pdf, xml = attachments()
    records = {r["name"]: r for r in execute(tmp_path, main, csv, pdf, xml)["sources"]}
    refs = records[main.name]["tasks"][1:]
    assert [t["edge"]["target"] for t in refs] == [records[s.name]["revision"] for s in (csv, pdf, xml)]
    row = records[csv.name]["units"][0]["regions"][1]
    assert row["lines"] == [2, 3] and row["fields"][0] == "A,\r\n2"
    assert records[csv.name]["assertions"][0]["candidate"]["numeric_value"] == 0
    fragment = records[xml.name]["tasks"][0]["evidence"]["fragments"][0]
    assert "bbox" not in fragment and fragment["nodes"][1]["path"].endswith("/sub[1]")
    assert any(t["raw"] == "MoS2" for t in fragment["mentions"])
    assert records[pdf.name]["units"][0]["regions"][0]["bbox"]


@pytest.mark.parametrize("case", ["missing", "duplicate", "version", "owner"])
def test_unresolved_supplement(tmp_path, case):
    main, csv, *_ = attachments()
    slots = [main] if case == "missing" else [main, csv]
    if case == "duplicate":
        slots.append(replace(csv, name="synthetic-edition.csv"))
    if case == "version":
        main.acquisition["references"][0]["version"] = "manuscript"
    if case == "owner":
        csv.acquisition["principal"] = "wrong"
    task = next(r for r in execute(tmp_path, *slots)["sources"] if r["name"] == main.name)["tasks"][1]
    assert task["terminal"] == "abstained" and "target" not in task["edge"]


@pytest.mark.parametrize("ext", ["html", "docx", "xlsx", "png"])
def test_unsupported_format(tmp_path, ext):
    slot = fixture("synthetic-supplement."+ext, b"unsupported", acquisition=dict(role="supplement"))
    record = one(tmp_path, slot)
    assert record["tasks"][0]["terminal"] == "unsupported" and not record["assertions"]


def test_unresolved_prose_and_malformed_si(tmp_path):
    a = fixture("synthetic-conflict.xml", b"<p>Sample A or Sample B did not give 3 mmol/h^-1</p>",
                acquisition=dict(role="main"))
    b = fixture("synthetic-broken.xml", b"<p>", acquisition=dict(role="supplement"))
    broken, conflict = execute(tmp_path, a, b)["sources"]
    assert broken["status"] == "failed" and "discovery_commit" not in broken
    item = conflict["assertions"][0]
    assert item["candidate"]["value"] is None
    assert "ambiguous_expression" in item["candidate"]["review"]
    assert item["operation_guard"]["technical_compatibility"] == "RESTRICTED"


def test_panel_mismatch_and_unreadable_print(tmp_path):
    slot = panel_source()
    tasks = slot.acquisition["tasks"]
    tasks[0]["panel"] = "a"
    tasks[1]["box"] = [300, 10, 390, 40]
    record = one(tmp_path, slot)
    assert record["tasks"][0]["issues"] == ["ambiguous_panel"]
    assert record["tasks"][1]["terminal"] == "abstained"
    assert not any(a["candidate"]["kind"] == "printed" for a in record["assertions"])


@pytest.mark.parametrize("case,labels", [
    ("comparison", ["Sample ZnO control", "Sample H heterostructure"]),
    ("loading", ["Sample H loading 1%", "Sample H loading 5%"]),
    ("conditions", ["Sample H condition UV", "Sample H condition VIS"]),
])
def test_assisted_series_and_timepoints(tmp_path, case, labels):
    record = one(tmp_path, graph_source(case))
    items = [a["candidate"] for a in record["assertions"]]
    assert [c["series"] for c in items] == [labels[0], labels[1], labels[0]]
    assert [c["observation"]["numeric_value"] for c in items] == [20, 40, 25]
    assert all(c["independence"] == "NOT_ASSESSED" for c in items)
    assert all(c["experimental_uncertainty"] is None for c in items)
    assert len({c["observation"]["observation_id"] for c in items}) == 3
    coords = [t["evidence"]["coordinates"][0] for t in record["tasks"]]
    assert [c["x"] for c in coords] == [2, 6, 8]
    assert all(c["y_uncertainty"] == 1 for c in coords)
    if case == "conditions":
        assert items[0]["relationship_candidates"] == [
            {"role": "Sample", "label": "H"}, {"role": "condition", "label": "UV"}]
    if case == "loading":
        assert items[1]["relationship_candidates"][-1] == {"role": "loading", "label": "5%"}


def test_wrong_assisted_series(tmp_path):
    slot = graph_source()
    slot.acquisition["tasks"][0]["series"] = "Sample H heterostructure"
    record = one(tmp_path, slot)
    assert record["tasks"][0]["issues"] == ["series_marker_mismatch"]
    assert [a["candidate"]["observation"]["numeric_value"] for a in record["assertions"]] == [40, 25]


def test_coincident_source_markers_are_local(tmp_path):
    record = one(tmp_path, graph_source("overlap"))
    first = record["tasks"][0]
    assert first["terminal"] == "abstained" and first["issues"] == ["ambiguous_overlap"]
    assert len(first["evidence"]["point_markers"]) == 2
    assert [o["label"]["text"] for o in first["evidence"]["series_options"]] == [
        "Sample ZnO control", "Sample H heterostructure"]
    assert [a["candidate"]["series"] for a in record["assertions"]] == [
        "Sample H heterostructure", "Sample ZnO control"]


def test_log_source_preserved(tmp_path):
    slot = graph_source("log")
    record = one(tmp_path, slot)
    assert not record["assertions"]
    task = record["tasks"][0]
    assert task["issues"] == ["unsupported_logarithmic_scale"]
    evidence = task["evidence"]
    axis = evidence["axes"][1]
    assert [t["text"] for t in axis["ticks"]] == ["1", "100", "10"]
    assert axis["ticks"][2]["bbox"] == [15, 80, 49, 100]
    assert axis["unit"] == "%" and axis["source_scale"]["text"] == "log10"
    assert evidence["render"] == slot.acquisition["tasks"][0]["image"]
    assert "coordinates" not in evidence
    # A caller cannot turn the printed logarithmic label into a linear scale.
    slot.acquisition["tasks"][0]["axes"][1]["scale"] = "linear"
    assert not one(tmp_path, slot)["assertions"]


@pytest.mark.parametrize("case", ["conflict", "omitted", "no_basis"])
def test_scale_confirmation_and_residuals(tmp_path, case):
    slot = graph_source("comparison" if case == "no_basis" else "conflict")
    axes = slot.acquisition["tasks"][0]["axes"]
    if case == "omitted":
        axes[1]["ticks"].pop()
        axes[1]["pixels"].pop()
    if case == "no_basis":
        axes[0].pop("linear_confirmation")
    record = one(tmp_path, slot)
    assert not record["assertions"]
    expected = {"conflict": "contradictory_tick", "omitted": "unbound_tick",
                "no_basis": "missing_scale_basis"}
    assert record["tasks"][0]["issues"] == [expected[case]]


@pytest.mark.parametrize("case", ["grouped", "stacked", "truncated"])
def test_bar_evidence_without_numbers(tmp_path, case):
    record = one(tmp_path, graph_source(case))
    assert not record["assertions"]
    task = record["tasks"][0]
    assert task["terminal"] == "unsupported" and "unsupported_bar_numerics" in task["issues"]
    a, b = task["evidence"]["bars"]
    assert a["geometry"] == [80, 95, 100, 140] and a["group"]["text"] == "Group A"
    assert b["label"]["text"] == "Sample H heterostructure"
    assert a["label_candidates"][0]["text"] == "Sample ZnO control"
    assert all(bar["ownership"] == "unresolved" and "height" not in bar
               and "value" not in bar for bar in (a, b))
    if case == "grouped":
        assert b["geometry"] == [110, 75, 130, 140]
        assert a["baseline"] == [60, 140, 210, 140]
        assert a["tip"] == [80, 95, 100, 95]
    elif case == "stacked":
        assert a["stacking"] == b["stacking"] == "possible_stack"
        assert a["tip"] is None and b["tip"] is None
    else:
        assert all(bar["baseline"] is None and bar["tip"] is None for bar in (a, b))


def test_raster_evidence_distinct_from_blank(tmp_path):
    task = one(tmp_path, graph_source("raster"))["tasks"][0]
    assert task["terminal"] == "unsupported" and task["issues"] == ["unsupported_raster_only"]
    assert task["evidence"]["raster_regions"][0]["bbox"] == [0, 0, 420, 230]
    assert len(task["evidence"]["render"]) == 64 and task["candidates"] == 0
    blank = fixture("synthetic-blank.pdf", pdf_bytes("Text", blank_page=True),
                    expected_units=2, acquisition=dict(role="main"))
    assert one(tmp_path, blank)["tasks"][1]["issues"] == ["unsupported_no_native_text"]


def test_graph_replay_and_guard(tmp_path):
    slot = replace(graph_source(), withheld=True)
    report = execute(tmp_path, slot)
    assert execute(tmp_path, slot) == report
    record = report["sources"][0]
    assert len({t["key"] for t in record["tasks"]}) == report["coverage"]["requested_tasks"] == 3
    assert report["coverage"]["scientific_recall"] == "NOT_ASSESSED"
    assert len(record["assertions"]) == 3
    for task, assertion in zip(record["tasks"], record["assertions"]):
        assert task["review_required"] and task["candidates"] == 1
        assert [a["basis"] for a in task["evidence"]["axes"]] == ["assisted", "printed_scale"]
        guard = assertion["operation_guard"]
        assert {"estimate_limit", "existing_restriction"} <= {r["code"] for r in guard["reasons"]}
        assert guard["technical_compatibility"] == "RESTRICTED"
        assert guard["quantitative_use"] == "NO_RELEASE_GRANTED"
        assert not guard["ml_eligible"] and not guard["publication"] and not guard.get("converted")
        assert assertion["binding"]["status"] != "RESOLVED"

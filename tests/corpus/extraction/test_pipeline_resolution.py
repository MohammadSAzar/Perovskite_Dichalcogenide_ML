"""Independent development oracles. No corpus files or reviewed answers."""
from dataclasses import replace
from decimal import Decimal
import json

import pytest

from psk_tmd.corpus.extraction.pipeline.contracts import Plan
from psk_tmd.corpus.extraction.pipeline.fixtures import experiment, resolution_plan
from psk_tmd.corpus.extraction.pipeline.runner import run, run_historical


def report(plan, receipts=()):
    manifest = run(plan, replay_receipts=receipts)
    return json.loads((plan.output / "synthetic-slice-v1" / manifest["report"]).read_bytes())


def study(plan, receipts=()):
    works = report(plan, receipts)["scientific_resolution"]["works"]
    assert len(works) == 1
    return next(iter(works.values()))


def source(root, *extra, **options):
    return Plan(root, experiment(extra, **options))


def reading(**changes):
    fields = dict(event="end", sample="H", test="T", run="R1", minute=60,
                  metric="removal_percentage", unit="%", basis="light-on", signal="absorbance",
                  value=60, origin="direct")
    fields.update(changes)
    return " ".join(f"{k}={v}" for k, v in fields.items())


def guard(work, key):
    return work["operations"][key]["guard"]


def test_controls_composition_and_parallel_preparation(tmp_path):
    w = study(source(tmp_path))
    control, h, j = (w["samples"][k] for k in ("C", "H", "J"))
    assert control["role"] == "control" and control["pair_id"] is None
    assert control["formula"] == "ZnO" and "tmd" not in control
    assert h["id"] != j["id"] and h["formula_clue"] == j["formula_clue"]
    assert h["lineage"] == ["wash", "oxide", "sulfide", "mix", "low"]
    assert j["lineage"][-1] == "high"
    steps = w["facts"]["step"]
    assert [steps[k]["temperature_C"] for k in ("low", "high")] == ["400", "600"]
    assert steps["oxide"]["after"] == steps["sulfide"]["after"] == "wash"
    amounts = w["facts"]["composition"]
    assert {amounts[k]["stage"]: amounts[k]["value"] for k in h["composition"]} == {
        "feed": "5", "nominal": "5", "theoretical": "4", "measured": "3"}
    assert j["composition"] == ["other"] and amounts["other"]["value"] == "7"


@pytest.mark.parametrize("field,alias", [("sample", "A"), ("test", "trial")])
def test_no_alias_bridge(tmp_path, field, alias):
    w = study(source(tmp_path, ("reading", "amb", reading(**{field: alias}))))
    link = w["links"]["amb"]
    assert link[field]["status"] == "AMBIGUOUS" and len(link[field]["alternatives"]) == 2
    assert "event_key" not in link
    assert any(r["targets"] == ["amb"] for r in w["reviews"].values())
    assert guard(w, "pool")["technical_compatibility"] == "SUPPORTED"


def test_named_exception_and_conflict(tmp_path):
    w = study(source(tmp_path))
    assert [w["contexts"][k]["fields"]["pH"] for k in ("T", "B")] == [7, 5]
    assert w["contexts"]["B"]["replaced"] == ["shared-pH"]
    w = study(source(tmp_path, ("setting", "unexpected", "tests=B field=pH value=8"),
                     ("reading", "acidic", reading(sample="J", test="B", run="R3"))))
    assert "conflicting_setting:pH" in w["links"]["acidic"]["errors"]
    assert guard(w, "calculate")["technical_compatibility"] == "SUPPORTED"


def test_independence_and_repeated_events(tmp_path):
    points = [("reading", f"cycle{i}", reading(cycle=i)) for i in range(1, 5)]
    w = study(source(tmp_path, *points, ("reading", "early", reading(minute=20)),
                     ("reading", "repeat", reading()),
                     ("operation", "wrong", "action=aggregate inputs=first,early")))
    links = w["links"]
    assert len({links[k]["independence_key"][1] for k in
                ["first", "repeat", "early", "cycle1", "cycle2", "cycle3", "cycle4"]}) == 1
    assert links["repeat"]["event_key"] == links["first"]["event_key"]
    assert links["first"]["event_key"] != links["second"]["event_key"]
    assert links["cycle1"]["event_key"] != links["cycle2"]["event_key"]
    assert guard(w, "pool")["technical_compatibility"] == "SUPPORTED"
    assert guard(w, "wrong")["technical_compatibility"] == "RESTRICTED"


def test_native_table_restatement_and_conflict(tmp_path):
    w = study(source(tmp_path))
    event = w["events"][w["links"]["first"]["event_key"]]
    assert event["relation"] == "CORROBORATING" and event["members"] == ["first", "quote"]
    assert w["anchors"]["quote"]["supplement"] != w["revision"]
    w = study(source(tmp_path, ("figure", "plot", reading(origin="estimate", uncertainty=2)),
                     table="80"))
    group = w["events"][w["links"]["first"]["event_key"]]
    assert group["relation"] == "CONFLICTING"
    assert [a["value"] for a in group["assertions"]] == [60, 60, 80]
    assert group["assertions"][1]["uncertainty"] == "2"
    assert guard(w, "compare")["technical_compatibility"] == "RESTRICTED"
    assert guard(w, "calculate")["technical_compatibility"] == "SUPPORTED"


def test_missing_and_duplicate_si(tmp_path):
    main, si = experiment()
    for slots in [(main,), (main, si, replace(si, name="synthetic-edition.csv"))]:
        w = study(Plan(tmp_path, slots))
        assert w["references"][0]["status"] == "UNRESOLVED"
        assert guard(w, "pool")["technical_compatibility"] == "RESTRICTED"
        assert "quote" not in w["observations"]


@pytest.mark.parametrize("change", [dict(basis="area"), dict(unit="mg/L"),
                                    dict(metric="conversion"), dict(signal="COD")])
def test_incompatible_comparisons(tmp_path, change):
    w = study(source(tmp_path, ("reading", "otherReading", reading(run="R2", event="other", **change)),
                     ("operation", "bad", "action=compare inputs=first,otherReading")))
    assert guard(w, "bad")["technical_compatibility"] == "RESTRICTED"
    assert guard(w, "compare")["technical_compatibility"] == "SUPPORTED"


def test_guarded_derivation_and_transitive_hold(tmp_path):
    w = study(source(tmp_path))
    assert guard(w, "calculate")["arithmetic"]["calculated_value"] == pytest.approx(72)
    assert w["observations"]["ratio"]["value"] == "0.28"
    w = study(source(tmp_path, ("hold", "stop", "target=ratio reason=isolated"),
                     ("operation", "alias", "action=derive inputs=calculate"),
                     ("operation", "cached", "action=convert inputs=alias target=mol/h")))
    for k in ("calculate", "alias", "cached"):
        assert "ratio" in w["operations"][k]["closure"]
        assert "existing_restriction" in {r["code"] for r in guard(w, k)["reasons"]}
        assert not guard(w, k).get("converted")
    assert guard(w, "pool")["technical_compatibility"] == "SUPPORTED"


def test_missing_and_cyclic_dependencies(tmp_path):
    w = study(source(tmp_path, ("operation", "loop", "action=derive inputs=loop"),
                     ("operation", "lost", "action=derive inputs=absent"), withheld=True))
    for k in ("loop", "lost", "pool"):
        assert guard(w, k)["technical_compatibility"] == "RESTRICTED"
    assert guard(w, "calculate")["technical_compatibility"] == "SUPPORTED"


def test_mechanism_separation(tmp_path):
    w = study(source(tmp_path, ("evidence", "contra",
                               "claim=path sample=H test=T relation=oppose method=EPR text=contrary"),
                     ("evidence", "foreign", "claim=path sample=J test=B relation=support method=PL text=PL")))
    claim = w["claims"]["path"]
    assert claim["author_label_candidate"] == "s_scheme"
    assert len(claim["evidence"]["support"]) == 2
    assert len(claim["evidence"]["oppose"]) == len(claim["evidence"]["unresolved"]) == 1
    assert claim["researcher_decision"] is claim["ml_class"] is None
    assert not claim["mechanism_guard"]["ml_eligible"]


def test_scoped_replay_and_staleness(tmp_path):
    plan = source(tmp_path, ("erratum", "fix", "reading=second before=60 after=62"))
    w = study(plan)
    review = next(r for r in w["reviews"].values() if r["reason"] == "source_correction")
    receipt = dict(review=review["id"], target="second", revision=w["revision"],
                   field="value", before="60", after="62", purpose="synthetic_replay",
                   reason="fixture erratum", reviewer="synthetic", predecessor=None)
    updated = study(plan, [receipt, receipt])
    assert len(updated["effective"]["history"]) == 1
    assert updated["observations"]["second"]["numeric"] == 60
    assert updated["effective"]["observations"]["first"]["numeric"] == 60
    assert updated["effective"]["operations"]["compare"]["guard"]["evidence"][1]["value"] == 62
    for change in (dict(target="first"), dict(revision="stale"), dict(field="unit"),
                   dict(after="90"), dict(predecessor="absent")):
        with pytest.raises(ValueError):
            study(plan, [dict(receipt, **change)])


def test_integrated_run_and_denied_profiles(tmp_path):
    plan = resolution_plan(tmp_path)
    r = report(plan)
    assert report(plan) == r
    ledger = r["scientific_resolution"]
    work, = ledger["works"].values()
    group = work["events"][work["links"]["first"]["event_key"]]
    assert group["relation"] == "CORROBORATING"
    assert set(group["members"]) == {"first", "quote", "printed"}
    assert len(ledger["candidates"]) == r["coverage"]["candidates"]
    assert len(ledger["characterization"]) == 3
    assert r["mechanism_guards"] and r["coverage"]["scientific_recall"] == "NOT_ASSESSED"
    good = [a for s in r["sources"] for a in s["assertions"] if a["operation_guard"].get("converted")]
    assert Decimal(good[0]["operation_guard"]["converted"]["value"]) == 2000
    with pytest.raises(ValueError):
        run(replace(plan, profile="blind"))
    with pytest.raises(PermissionError):
        run_historical([], None, profile="development")


def test_historical_revision_and_grandparent_veto(monkeypatch):
    from psk_tmd.corpus.extraction import qc_overlay

    records = {k: dict(paper="lab", source="measurements", snapshot="synthetic",
                      original=dict(paper_id="lab", measurement_id=k, parent_observation_ids=parents))
               for k, parents in [("raw", []), ("mid", ["raw"]), ("result", ["mid"])]}
    overlay = qc_overlay.Overlay(records, {}, {"raw": "synthetic hold"}, [], [])
    monkeypatch.setattr(overlay, "final_dispositions", lambda: dict(receipt="simulation", pending=[]))
    monkeypatch.setattr(qc_overlay, "build_overlay", lambda: overlay)
    refs = [("lab", "result")]
    initial = run_historical(refs, None, profile="historical")
    assert set(initial["closure"]) == {"raw", "mid", "result"}
    bound = run_historical(refs, initial["revision"], profile="historical")
    assert bound["guard"]["reasons"] == [{"code": "overlay_restriction"}]
    assert not bound["release"]
    records["raw"]["original"]["value"] = 42
    stale = run_historical(refs, initial["revision"], profile="historical")
    assert stale["guard"]["reasons"] == [{"code": "stale_revision"}]


def test_restatement_cannot_become_operand(tmp_path):
    w = study(source(tmp_path, ("operation", "reuse", "action=compare inputs=first,quote")))
    assert {"code": "preservation_only"} in guard(w, "reuse")["reasons"]
    assert guard(w, "pool")["technical_compatibility"] == "SUPPORTED"

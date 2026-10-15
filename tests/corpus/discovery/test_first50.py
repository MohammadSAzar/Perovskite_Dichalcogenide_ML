"""Synthetic, offline tests; no provider access or research files."""

import json
from copy import deepcopy
from urllib.error import HTTPError

import pytest

from psk_tmd.corpus.discovery.first50 import (
    FIRST50_APPLICATION_TERMS, build_first50_queries, run_first50_discovery,
)
from psk_tmd.corpus.discovery.material_signals import (
    APPROVED_TMD_FORMULAS, APPROVED_TMD_METALS, detect_material_signals,
)
from psk_tmd.corpus.discovery.models import DiscoveryRecord
from psk_tmd.corpus.discovery.query_strategy import SEED_PEROVSKITE_TERMS, build_query_family
from psk_tmd.corpus.discovery.screening import DiscoveryScreeningStatus, screen_discovery_record


EXPECTED_METALS = tuple("Ti Zr Hf V Nb Ta Cr Mo W Mn Tc Re Fe Ru Os Co Rh Ir Ni Pd Pt".split())
EXPECTED_FORMULAS = tuple(f"{metal}{anion}2" for metal in EXPECTED_METALS for anion in ("S", "Se", "Te"))


@pytest.mark.parametrize("formula", EXPECTED_FORMULAS)
def test_approved_mx2_is_discovery_signal(formula, tmp_path):
    title = f"SrTiO3/{formula} photocatalysis"
    signal = detect_material_signals(title)
    assert signal.has_tmd_signal
    assert formula.lower() in signal.matched_tmd_terms
    if not formula.startswith(("Mo", "W")):
        assert signal.requires_tmd_identity_review
    record = DiscoveryRecord(discovery_id="test", source="test", title=title)
    screening = screen_discovery_record(record)
    expected = (DiscoveryScreeningStatus.PASS if formula.startswith(("Mo", "W"))
                else DiscoveryScreeningStatus.REVIEW)
    assert screening.status == expected
    # All formula hits remain uncertain in the calibration output; legacy
    # PASS is a metadata screening result, not experimental phase certainty.
    run_first50_discovery(
        tmp_path / "run", queries=queries(), sources=("crossref",), delay_seconds=0,
        raw_fetchers={"crossref": lambda q, n: [{"title": [title]}]},
    )
    row = read_json(tmp_path / "run" / "first50_review_queue.json")[0]
    assert row["preliminary_decision"] == "uncertain"
    assert row["manual_review_required"]


@pytest.mark.parametrize("text", ["PtS₂", "PdSe₂", "2H-MoS₂", "1T-WS₂", "RuTe₂", "RuSe₂", "IrTe₂", "MoS₂"])
def test_unicode_formula_signals(text):
    assert detect_material_signals(text).has_tmd_signal


@pytest.mark.parametrize("text", [
    "PtS", "PtS3", "PtS20", "PtS2.5", "XPdSe2", "PdSe2X", "CuS2",
    "Pt S 2", "RuSe", "MoS20", "αPtS2", "PtS2α", "x_PtS2", "PtS₂₀",
])
def test_non_basket_or_embedded_text_is_not_mx2(text):
    assert not detect_material_signals(text).has_tmd_signal


@pytest.mark.parametrize("text", ["pts2", "PTSE2", "pdse2"])
def test_formula_case_ambiguity_requires_review(text):
    signal = detect_material_signals(text)
    assert signal.has_tmd_signal
    assert signal.requires_tmd_identity_review
    assert signal.matched_tmd_terms == (f"possible:{text}",)


def test_generic_phrase_and_janus_regression():
    for text in ("transition metal dichalcogenides", "MoSSe", "WSSe", "mos2"):
        assert detect_material_signals(text).has_tmd_signal


@pytest.mark.parametrize("title", [
    "CsPbBr3/PtS2 photocatalysis", "MAPbI₃/PdSe₂ photocatalysis",
    "FAPbI3/RuTe2 photocatalysis", "halide perovskite/IrS2 photocatalysis",
])
def test_expanded_halide_only_rejected(title):
    record = DiscoveryRecord(discovery_id="test", source="test", title=title)
    assert screen_discovery_record(record).status == DiscoveryScreeningStatus.REJECT


@pytest.mark.parametrize("title", [
    "SrTiO3/PtS2 photocatalytic hydrogen evolution",
    "oxide perovskite/PdSe2 photocatalysis", "ABO3/RuTe2 photocatalysis",
    "FeTiO3/IrS2 photocatalysis", "SrTiO3/pts2 photocatalysis",
    "SrTiO3 and CsPbBr3/PtS2 photocatalysis",
])
def test_possible_phase_is_review_not_assertion(title):
    record = DiscoveryRecord(discovery_id="test", source="test", title=title)
    assert screen_discovery_record(record).status == DiscoveryScreeningStatus.REVIEW


def test_query_plan_covers_basket_seeds_and_applications_without_mechanisms():
    queries = build_first50_queries()
    assert len(queries) == 518
    assert len({q.query_id for q in queries}) == len(queries)
    assert len({q.query_text for q in queries}) == len(queries)
    assert {q.tmd_term for q in queries if q.family == "expanded_mx2"} == set(APPROVED_TMD_FORMULAS)
    assert len(APPROVED_TMD_FORMULAS) == 63
    assert APPROVED_TMD_METALS == EXPECTED_METALS
    assert len(set(APPROVED_TMD_METALS)) == 21
    assert APPROVED_TMD_FORMULAS == EXPECTED_FORMULAS
    assert len(set(APPROVED_TMD_FORMULAS)) == 63
    assert {q.perovskite_term for q in queries if q.family == "named_abo3"} == set(SEED_PEROVSKITE_TERMS)
    assert {q.perovskite_term for q in queries if q.family == "generic_oxide"} == {
        "oxide perovskite", "perovskite oxide", "ABO3",
    }
    assert {q.photo_term for q in queries} == set(FIRST50_APPLICATION_TERMS)
    assert any(q.tmd_term == "transition metal dichalcogenide" for q in queries)
    assert not any(term in q.query_text.lower() for q in queries
                   for term in ("z-scheme", "s-scheme", "type-ii", "halide", "degradation"))
    assert queries == build_first50_queries()
    assert {family: sum(q.family == family for q in queries) for family in
            ("generic_oxide", "named_abo3", "expanded_mx2")} == {
                "generic_oxide": 21, "named_abo3": 56, "expanded_mx2": 441,
            }


def test_every_mx2_receives_identical_independent_application_coverage():
    explicit = [q for q in build_first50_queries() if q.family == "expanded_mx2"]
    expected_contexts = (
        "photocatalysis", "photocatalytic", "water splitting",
        "hydrogen evolution", "oxygen evolution",
        "photoelectrocatalysis", "photoelectrochemical",
    )
    for formula in EXPECTED_FORMULAS:
        chemistry_queries = [q for q in explicit if q.tmd_term == formula]
        assert len(chemistry_queries) == 7
        assert tuple(q.photo_term for q in chemistry_queries) == expected_contexts
        assert {q.perovskite_term for q in chemistry_queries} == {"perovskite oxide"}
        assert [q.query_text for q in chemistry_queries] == [
            f"perovskite oxide {formula} {context}" for context in expected_contexts
        ]
    assert [(q.tmd_term, q.photo_term) for q in explicit] == [
        (formula, context) for formula in EXPECTED_FORMULAS for context in expected_contexts
    ]


def queries():
    return build_query_family(family="synthetic", perovskite_terms=("oxide perovskite",),
                              tmd_terms=("PtS2",), photo_terms=("photocatalysis",))


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_existing_output_stops_before_fetch_and_preserves_files(tmp_path):
    output = tmp_path / "first50_v0_1"
    output.mkdir()
    sentinel = output / "keep.txt"
    sentinel.write_text("unchanged", encoding="utf-8")
    def forbidden(*args):
        pytest.fail("must not fetch")
    with pytest.raises(FileExistsError):
        run_first50_discovery(output, queries=queries(), sources=("crossref",),
                              raw_fetchers={"crossref": forbidden})
    assert sentinel.read_text(encoding="utf-8") == "unchanged"
    assert list(output.iterdir()) == [sentinel]


def test_frozen_pilot_path_is_forbidden(tmp_path):
    with pytest.raises(ValueError, match="frozen"):
        run_first50_discovery(tmp_path / "pilot_v0_1", queries=queries())
    assert not (tmp_path / "pilot_v0_1").exists()


def test_raw_metadata_provenance_and_existing_dedup_preserved(tmp_path):
    crossref_items = [{
        "DOI": "10.1234/EXAMPLE", "title": [" SrTiO3/PtS2   photocatalysis "],
        "abstract": "<jats:p>H₂ evolution &amp; water splitting.</jats:p>",
        "author": [{"given": "A", "family": "Researcher"}],
        "unknown_provider_field": {"unchanged": [1, None, "  spaced  "]},
    }, {"DOI": "10.1234/missing-title"}]
    openalex_items = [{
        "id": "https://openalex.org/W123", "doi": "https://doi.org/10.1234/example",
        "title": "SrTiO3/PtS2 photocatalysis", "publication_year": 2025,
        "abstract_inverted_index": {"water": [0], "splitting": [1]},
    }]
    before = deepcopy((crossref_items, openalex_items))
    output = tmp_path / "first50_v0_1"
    summary = run_first50_discovery(
        output, queries=queries(), delay_seconds=0,
        raw_fetchers={"crossref": lambda q, n: crossref_items,
                      "openalex": lambda q, n: openalex_items},
    )
    assert (crossref_items, openalex_items) == before
    raw_cr = read_json(output / "raw_crossref_items.jsonl")
    raw_oa = read_json(output / "raw_openalex_items.jsonl")
    assert raw_cr["items"] == before[0]
    assert raw_oa["items"] == before[1]
    for envelope in (raw_cr, raw_oa):
        assert envelope["query_text"] == queries()[0].query_text
        assert envelope["family"] == "synthetic"
        assert envelope["retrieved_at_utc"]
    normalized = read_json(output / "normalized_records.json")
    assert len(normalized) == 2
    assert normalized[0]["record"]["abstract"] == "H₂ evolution & water splitting."
    assert normalized[0]["raw_item_rank"] == 1
    assert normalized[0]["call_id"] == raw_cr["call_id"]
    candidates = read_json(output / "deduplicated_candidates.json")
    assert len(candidates) == 1
    assert set(candidates[0]["discovery_ids"]) == {"DSC-000001", "DSC-000002"}
    assert set(candidates[0]["sources"]) == {"crossref", "openalex"}
    assert candidates[0]["source_ranks"] == [
        {"source": "crossref", "best_rank": 1}, {"source": "openalex", "best_rank": 1},
    ]
    assert normalized[0]["record"]["source_id"] == "10.1234/example"
    assert normalized[1]["record"]["source_id"] == "https://openalex.org/W123"
    assert candidates[0]["query_ids"] == [queries()[0].query_id]
    assert candidates[0]["query_texts"] == [queries()[0].query_text]
    assert candidates[0]["families"] == ["synthetic"]
    assert read_json(output / "screening_results.json")[0]["preliminary_decision"] == "uncertain"
    assert summary["status"] == "complete"
    assert summary["raw_item_count"] == 3
    assert summary["calls"][0]["invalid_item_ranks"] == [2]
    assert summary["unique_candidate_count"] == 1
    assert not summary["target_met"]
    assert "title only" in summary["deduplication"]
    assert {p.name for p in output.iterdir()} == {
        "queries.json", "raw_crossref_items.jsonl", "raw_openalex_items.jsonl",
        "normalized_records.json", "deduplicated_candidates.json", "screening_results.json", "run_summary.json",
        "first50_review_queue.json",
    }


def test_unrecognized_materials_stay_uncertain_in_calibration(tmp_path):
    items = [{"title": ["Doped oxide perovskite with unspecified dichalcogenide for water splitting"]},
             {"title": ["CsPbBr3/PtS2 photocatalysis"]}]
    run_first50_discovery(tmp_path / "run", queries=queries(), sources=("crossref",),
                          delay_seconds=0, raw_fetchers={"crossref": lambda q, n: items})
    rows = read_json(tmp_path / "run" / "screening_results.json")
    assert sorted(row["preliminary_decision"] for row in rows) == ["exclude", "uncertain"]
    excluded = next(row for row in rows if row["preliminary_decision"] == "exclude")
    assert excluded["preliminary_exclusion_reason"] == "halide_perovskite"


def test_provider_refusal_stops_without_retry_or_secret_logging(tmp_path):
    calls = []
    def refusal(query, limit):
        calls.append(query)
        raise HTTPError("https://example.invalid/?api_key=synthetic-secret", 403, "denied", {}, None)
    def forbidden(*args):
        pytest.fail("must stop after refusal")
    summary = run_first50_discovery(tmp_path / "run", queries=queries(), delay_seconds=0,
                                    raw_fetchers={"crossref": refusal, "openalex": forbidden})
    assert len(calls) == 1
    assert summary["status"] == "incomplete"
    assert summary["failure"] == {"type": "HTTPError", "http_status": 403}
    assert "synthetic-secret" not in (tmp_path / "run" / "run_summary.json").read_text()


def test_doi_less_title_fallback_links_all_raw_records(tmp_path):
    items = [{"title": ["Test: oxide/PtS2"]}, {"title": ["Test oxide PtS2"]}]
    run_first50_discovery(tmp_path / "run", queries=queries(), sources=("crossref",),
                          delay_seconds=0, raw_fetchers={"crossref": lambda q, n: items})
    candidates = read_json(tmp_path / "run" / "deduplicated_candidates.json")
    assert len(candidates) == 1
    assert len(candidates[0]["discovery_ids"]) == 2


@pytest.mark.parametrize("kwargs", [
    {"result_limit": 0}, {"result_limit": 101}, {"delay_seconds": -1},
    {"delay_seconds": float("nan")}, {"sources": ("unknown",)}, {"queries": []},
])
def test_invalid_run_configuration_does_not_create_output(tmp_path, kwargs):
    with pytest.raises(ValueError):
        run_first50_discovery(tmp_path / "run", **kwargs)
    assert not (tmp_path / "run").exists()


def test_existing_clients_used_without_early_target_truncation(tmp_path, monkeypatch):
    from psk_tmd.corpus.discovery import first50
    calls = []
    def fake_crossref(query, *, rows):
        calls.append((query, rows))
        return [{"DOI": f"10.1234/{index}", "title": [f"Synthetic paper {index}"]}
                for index in range(51)]
    def fake_openalex(query, *, per_page, api_key):
        calls.append((query, per_page))
        return []
    monkeypatch.setattr(first50.crossref, "fetch_crossref_items", fake_crossref)
    monkeypatch.setattr(first50.openalex, "fetch_openalex_result", fake_openalex)
    summary = run_first50_discovery(tmp_path / "run", queries=queries(),
                                    result_limit=100, delay_seconds=0)
    assert len(calls) == 2
    assert summary["target_met"]
    assert summary["unique_candidate_count"] == 51
    assert len(read_json(tmp_path / "run" / "screening_results.json")) == 51
    assert len(read_json(tmp_path / "run" / "first50_review_queue.json")) == 50


def test_parser_cannot_mutate_archived_or_original_raw_items(tmp_path, monkeypatch):
    from psk_tmd.corpus.discovery import first50
    original = {"title": ["Original title"], "nested": {"values": [1]}}
    def mutating_parser(item, *, discovery_id):
        item["nested"]["values"].append(2)
        return DiscoveryRecord(discovery_id=discovery_id, title="Normalized title", source="crossref")
    monkeypatch.setattr(first50.crossref, "build_crossref_discovery_record", mutating_parser)
    run_first50_discovery(tmp_path / "run", queries=queries(), sources=("crossref",),
                          delay_seconds=0, raw_fetchers={"crossref": lambda q, n: [original]})
    assert original["nested"]["values"] == [1]
    assert read_json(tmp_path / "run" / "raw_crossref_items.jsonl")["items"] == [original]


@pytest.mark.parametrize("composition", [
    "La1-xSrxBO3", "La0.9Sr0.1Fe0.8Co0.2O3", "ABO3-delta", "ABO3-xNx",
])
@pytest.mark.parametrize("tmd", ["MoS2", "PtSe2"])
def test_doped_perovskite_stays_reviewable_without_parent_replacement(tmp_path, composition, tmd):
    title = f"{composition} perovskite/{tmd} for photocatalytic water splitting"
    abstract = "Substituted oxide perovskite; oxygen remains the principal anion."
    record = DiscoveryRecord(discovery_id="test", source="test", title=title)
    before = record.model_dump()
    assert screen_discovery_record(record).status == DiscoveryScreeningStatus.REVIEW
    assert record.model_dump() == before
    raw = {"title": [title], "abstract": abstract}
    run_first50_discovery(
        tmp_path / "run", queries=queries(), sources=("crossref",), delay_seconds=0,
        raw_fetchers={"crossref": lambda q, n: [raw]},
    )
    queue = read_json(tmp_path / "run" / "first50_review_queue.json")
    assert queue[0]["preliminary_decision"] == "uncertain"
    assert queue[0]["record"]["title"] == title
    assert queue[0]["record"]["abstract"] == abstract
    assert read_json(tmp_path / "run" / "raw_crossref_items.jsonl")["items"] == [raw]


@pytest.mark.parametrize("title, status", [
    ("SrTiO3/MoS2 photocatalysis", DiscoveryScreeningStatus.PASS),
    ("SrTiO3/PtSe2 photocatalysis", DiscoveryScreeningStatus.REVIEW),
    ("perovskite/PdS2 photocatalysis", DiscoveryScreeningStatus.REVIEW),
    ("CsPbBr3/PtSe2 photocatalysis", DiscoveryScreeningStatus.REJECT),
    ("SrTiO3 photocatalysis", DiscoveryScreeningStatus.REJECT),
    ("SrTiO3/PtSe2 battery", DiscoveryScreeningStatus.REJECT),
    ("SrTiO3 and CsPbBr3/MoS2 photocatalysis", DiscoveryScreeningStatus.REVIEW),
])
def test_screening_invariants_without_mechanism_terms(title, status):
    record = DiscoveryRecord(discovery_id="test", source="test", title=title)
    assert screen_discovery_record(record).status == status


def test_review_queue_is_deterministic_unique_balanced_and_not_destructive(tmp_path):
    plan = []
    for index, family in enumerate(("alpha", "beta", "gamma"), start=1):
        plan.extend(build_query_family(
            family=family, perovskite_terms=(family,), tmd_terms=("PtS2",),
            photo_terms=("photocatalysis",), start_index=index,
        ))
    def fake(query, limit):
        family = query.split()[0]
        return [
            {"DOI": f"10.1234/{'shared' if rank < 5 else family}-{rank}",
             "title": [f"SrTiO3/PtS2 photocatalysis synthetic {family} {rank}"]}
            for rank in range(22)
        ]
    for name in ("one", "two"):
        summary = run_first50_discovery(
            tmp_path / name, queries=plan, sources=("crossref",), delay_seconds=0,
            raw_fetchers={"crossref": fake},
        )
        assert summary["raw_item_count"] == 66
        assert summary["unique_candidate_count"] == 56
        assert summary["review_queue_count"] == 50
    queue = read_json(tmp_path / "one" / "first50_review_queue.json")
    assert queue == read_json(tmp_path / "two" / "first50_review_queue.json")
    assert len({row["candidate_id"] for row in queue}) == 50
    assert [row["selection_family"] for row in queue[:3]] == ["alpha", "beta", "gamma"]
    assert [row["review_rank"] for row in queue] == list(range(1, 51))
    full = read_json(tmp_path / "one" / "deduplicated_candidates.json")
    assert len(full) == 56
    full_by_id = {row["candidate_id"]: row for row in full}
    for row in queue:
        for key, value in full_by_id[row["candidate_id"]].items():
            assert row[key] == value


def test_empty_results_produce_empty_review_queue(tmp_path):
    summary = run_first50_discovery(
        tmp_path / "run", queries=queries(), sources=("crossref",), delay_seconds=0,
        raw_fetchers={"crossref": lambda q, n: []},
    )
    assert summary["review_queue_count"] == 0
    assert read_json(tmp_path / "run" / "first50_review_queue.json") == []


def test_unexpected_parser_failure_is_checkpointed_and_not_swallowed(tmp_path, monkeypatch):
    from psk_tmd.corpus.discovery import first50
    def broken(*args, **kwargs):
        raise TypeError("synthetic-sensitive-error")
    monkeypatch.setattr(first50.crossref, "build_crossref_discovery_record", broken)
    with pytest.raises(RuntimeError, match="sanitized"):
        run_first50_discovery(
            tmp_path / "run", queries=queries(), sources=("crossref",), delay_seconds=0,
            raw_fetchers={"crossref": lambda q, n: [{"title": ["Synthetic"]}]},
        )
    summary = read_json(tmp_path / "run" / "run_summary.json")
    assert summary["status"] == "incomplete"
    assert summary["failure"] == {"type": "TypeError"}
    assert "synthetic-sensitive-error" not in json.dumps(summary)


def test_existing_file_output_is_not_overwritten(tmp_path):
    output = tmp_path / "run"
    output.write_text("sentinel", encoding="utf-8")
    with pytest.raises(FileExistsError):
        run_first50_discovery(output, queries=queries())
    assert output.read_text(encoding="utf-8") == "sentinel"


def test_frozen_pilot_case_variant_is_forbidden(tmp_path):
    with pytest.raises(ValueError, match="frozen"):
        run_first50_discovery(tmp_path / "PILOT_V0_1", queries=queries())
    assert not (tmp_path / "PILOT_V0_1").exists()




def resume_queries(count=4):
    return build_query_family(family="synthetic", perovskite_terms=("oxide perovskite",),
                              tmd_terms=("PtS2",), photo_terms=tuple(f"photo {i}" for i in range(count)))


def synthetic_item(query):
    return {"id": "https://openalex.org/W1", "doi": "https://doi.org/10.1234/shared",
            "title": "SrTiO3/PtS2 photocatalysis", "raw_query": query}


def incomplete_run(output, count=4, prefix=2):
    plan = resume_queries(count)
    attempted = []
    def fetch(query, limit):
        attempted.append(query)
        if len(attempted) > prefix:
            raise HTTPError("https://invalid/?api_key=synthetic-secret", 429, "secret", {}, None)
        return [synthetic_item(query)]
    run_first50_discovery(output, queries=plan, sources=("openalex",), delay_seconds=0,
                          raw_fetchers={"openalex": fetch})
    return plan


def resume_synthetic(output, plan, fetch, **kwargs):
    return run_first50_discovery(output, queries=plan, sources=("openalex",), delay_seconds=0,
                                 resume=True, raw_fetchers={"openalex": fetch}, **kwargs)


@pytest.mark.parametrize("prefix", [0, 2, 115])
def test_resume_appends_reconstructs_and_never_repeats_success(tmp_path, prefix):
    output = tmp_path / "run"
    plan = incomplete_run(output, count=prefix + 3, prefix=prefix)
    raw = output / "raw_openalex_items.jsonl"
    original = raw.read_bytes()
    old_summary = read_json(output / "run_summary.json")
    # Derived artifacts are deliberately stale, malformed or absent.
    (output / "normalized_records.json").write_text("malformed")
    (output / "deduplicated_candidates.json").write_text("[]")
    (output / "screening_results.json").unlink()
    attempted = []
    def fetch(query, limit):
        attempted.append(query)
        return [synthetic_item(query)]
    summary = resume_synthetic(output, plan, fetch, openalex_api_key="synthetic-secret")
    assert attempted == [q.query_text for q in plan[prefix:]]
    assert raw.read_bytes().startswith(original)
    envelopes = [json.loads(line) for line in raw.read_text().splitlines()]
    assert len(envelopes) == len(plan)
    assert len({e["call_id"] for e in envelopes}) == len(plan)
    assert summary["status"] == "complete"
    assert summary["total_successful_calls"] == len(plan)
    assert summary["started_at_utc"] == old_summary["started_at_utc"]
    assert summary["normalized_hit_count"] == len(plan)
    assert summary["unique_candidate_count"] == 1
    assert read_json(output / "first50_review_queue.json")[0]["hit_count"] == len(plan)
    assert len(read_json(output / "deduplicated_candidates.json")[0]["discovery_ids"]) == len(plan)
    history = summary["resume_history"][0]
    assert history["prior_successful_calls"] == prefix
    assert history["attempted_calls_this_resume"] == 3
    assert history["successful_calls_this_resume"] == 3
    assert history["openalex_api_key_configured"] is True
    assert history["prior_terminal_failure"]["http_status"] == 429
    assert history["terminal_failure"] is None
    assert not list(output.glob("*.tmp"))
    for path in output.iterdir():
        assert "synthetic-secret" not in path.read_text()


@pytest.mark.parametrize("damage", [
    "queries-json", "query_text", "query_id", "family", "providers", "raw-json",
    "missing-envelope", "duplicate-envelope", "prefix", "nonterminal-failure",
    "two-failures", "raw-count", "raw-query", "raw-provider", "complete",
    "result-limit", "missing-raw", "torn-raw", "raw-order", "normalized-count",
])
def test_corrupt_resume_stops_before_fetch_without_repair(tmp_path, damage):
    output = tmp_path / "run"
    plan = incomplete_run(output)
    query_path = output / "queries.json"
    summary_path = output / "run_summary.json"
    raw_path = output / "raw_openalex_items.jsonl"
    qp, summary = read_json(query_path), read_json(summary_path)
    lines = raw_path.read_text().splitlines()
    if damage in ("query_text", "query_id", "family"):
        qp[0][damage] = "tampered"
    elif damage == "providers":
        qp[0]["sources"] = ["crossref"]
    elif damage == "prefix":
        summary["calls"][0]["query_id"] = "QRY-000002"
    elif damage == "nonterminal-failure":
        summary["calls"][0]["status"] = "failed"
        summary["calls"][-1]["status"] = "complete"
    elif damage == "two-failures":
        summary["calls"][0]["status"] = "failed"
    elif damage == "raw-count":
        summary["calls"][0]["raw_item_count"] = 99
    elif damage == "complete":
        summary["status"] = "complete"
    elif damage == "result-limit":
        summary["result_limit"] = 1
    elif damage == "normalized-count":
        summary["normalized_hit_count"] = 999
    elif damage in ("raw-query", "raw-provider"):
        envelope = json.loads(lines[0])
        envelope["query_text" if damage == "raw-query" else "provider"] = "tampered"
        lines[0] = json.dumps(envelope)
    elif damage == "missing-envelope":
        lines.pop()
    elif damage == "duplicate-envelope":
        lines.append(lines[0])
    elif damage == "raw-order":
        lines.reverse()
    query_path.write_text("{" if damage == "queries-json" else json.dumps(qp))
    summary_path.write_text(json.dumps(summary))
    raw_path.write_text("{" if damage == "raw-json" else "\n".join(lines) + ("" if damage == "torn-raw" else "\n"))
    if damage == "missing-raw":
        raw_path.unlink()
    before = {p.name: p.read_bytes() for p in output.iterdir()}
    def forbidden(*a):
        pytest.fail("fetch before validation")
    with pytest.raises(ValueError, match="inconsistent"):
        resume_synthetic(output, plan, forbidden)
    assert before == {p.name: p.read_bytes() for p in output.iterdir()}


@pytest.mark.parametrize("name", ["missing", "pilot_v0_1"])
def test_resume_missing_or_frozen_rejected(tmp_path, name):
    with pytest.raises(ValueError):
        resume_synthetic(tmp_path / name, resume_queries(), lambda *a: pytest.fail("fetch"))


def test_resume_new_429_stops_once_and_retains_history(tmp_path):
    output = tmp_path / "run"
    plan = incomplete_run(output)
    raw = (output / "raw_openalex_items.jsonl").read_bytes()
    attempts = []
    def fail(query, limit):
        attempts.append(query)
        raise HTTPError("https://invalid/secret", 429, "secret", {"X-RateLimit-Remaining": "0"}, None)
    for index in range(2):
        summary = resume_synthetic(output, plan, fail)
        assert summary["status"] == "incomplete"
        assert summary["total_successful_calls"] == 2
        assert len(summary["resume_history"]) == index + 1
        assert summary["resume_history"][-1]["attempted_calls_this_resume"] == 1
    assert attempts == [plan[2].query_text] * 2
    assert summary["failure"]["rate_limit"] == {"remaining": "0"}
    assert (output / "raw_openalex_items.jsonl").read_bytes() == raw


def test_resume_atomic_failure_preserves_raw_and_old_json(tmp_path, monkeypatch):
    from psk_tmd.corpus.discovery import first50
    output = tmp_path / "run"
    plan = incomplete_run(output)
    raw = (output / "raw_openalex_items.jsonl").read_bytes()
    old = (output / "normalized_records.json").read_bytes()
    def fail(*a):
        raise OSError("synthetic replacement failure")
    monkeypatch.setattr(first50.os, "replace", fail)
    with pytest.raises(OSError):
        resume_synthetic(output, plan, lambda q, n: [synthetic_item(q)])
    assert (output / "raw_openalex_items.jsonl").read_bytes().startswith(raw)
    assert (output / "normalized_records.json").read_bytes() == old
    assert not list(output.glob("*.tmp"))


def test_resumed_candidates_equal_uninterrupted_grouped_evidence(tmp_path, monkeypatch):
    from psk_tmd.corpus.discovery import first50
    plan = incomplete_run(tmp_path / "resumed")
    grouped = first50.group_discovery_hits
    seen = []
    def spy(hits):
        seen.append(len(hits))
        return grouped(hits)
    monkeypatch.setattr(first50, "group_discovery_hits", spy)
    resume_synthetic(tmp_path / "resumed", plan, lambda q, n: [synthetic_item(q)])
    assert seen == [4]
    run_first50_discovery(tmp_path / "fresh", queries=plan, sources=("openalex",), delay_seconds=0,
                          raw_fetchers={"openalex": lambda q, n: [synthetic_item(q)]})
    for name in ("deduplicated_candidates.json", "screening_results.json", "first50_review_queue.json"):
        assert read_json(tmp_path / "resumed" / name) == read_json(tmp_path / "fresh" / name)


@pytest.mark.parametrize("key, expected", [(None, None), ("  \t", None), ("  synthetic-secret  ", "synthetic-secret")])
def test_cli_credentials_are_explicit_and_never_printed_or_persisted(tmp_path, monkeypatch, capsys, key, expected):
    import runpy
    import sys
    from pathlib import Path
    import dotenv
    from psk_tmd.common import config
    from psk_tmd.corpus.discovery import first50
    monkeypatch.setattr(config, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(first50, "build_first50_queries", queries)
    monkeypatch.setattr(dotenv, "load_dotenv", lambda *a, **k: pytest.fail("dotenv called"))
    if key is None:
        monkeypatch.delenv("OPENALEX_API_KEY", raising=False)
    else:
        monkeypatch.setenv("OPENALEX_API_KEY", key)
    received = []
    def fetch(query, *, per_page, api_key):
        received.append(api_key)
        return first50.openalex.OpenAlexFetchResult([synthetic_item(query)], {})
    monkeypatch.setattr(first50.openalex, "fetch_openalex_result", fetch)
    monkeypatch.setattr(sys, "argv", ["runner", "--sources", "openalex", "--execute", "--delay-seconds", "0"])
    script = Path(__file__).resolve().parents[3] / "scripts" / "run_first50_discovery.py"
    runpy.run_path(str(script), run_name="__main__")
    assert received == [expected]
    captured = capsys.readouterr()
    assert f"openalex_api_key_configured={str(bool(expected)).lower()}" in captured.out
    assert "synthetic-secret" not in captured.out + captured.err
    for path in tmp_path.rglob("*.json*"):
        assert "synthetic-secret" not in path.read_text()


def test_original_schema_one_checkpoint_resumes_with_new_delay(tmp_path, monkeypatch):
    from psk_tmd.corpus.discovery import first50
    output = tmp_path / "run"
    plan = incomplete_run(output)
    summary = read_json(output / "run_summary.json")
    for key in ("original_started_at_utc", "original_delay_seconds", "total_successful_calls",
                "current_terminal_failure", "resume_history", "rate_limit_last_seen", "openalex_api_key_configured"):
        summary.pop(key)
    summary["schema_version"] = 1
    (output / "run_summary.json").write_text(json.dumps(summary))
    delays = []
    monkeypatch.setattr(first50.time, "sleep", delays.append)
    result = run_first50_discovery(output, queries=plan, sources=("openalex",), delay_seconds=2,
                                  resume=True, raw_fetchers={"openalex": lambda q, n: [synthetic_item(q)]})
    assert result["status"] == "complete"
    assert result["original_delay_seconds"] == 0
    assert result["delay_seconds"] == 0
    assert result["resume_history"][0]["delay_seconds"] == 2
    assert delays == [2, 2]


def test_changed_provider_configuration_blocks_resume(tmp_path):
    output = tmp_path / "run"
    plan = incomplete_run(output)
    with pytest.raises(ValueError, match="inconsistent"):
        run_first50_discovery(output, queries=plan, sources=("crossref",), resume=True,
                              raw_fetchers={"crossref": lambda *a: pytest.fail("fetch")})


def test_failed_call_raw_envelope_rejected(tmp_path):
    output = tmp_path / "run"
    plan = incomplete_run(output)
    path = output / "raw_openalex_items.jsonl"
    summary = read_json(output / "run_summary.json")
    with path.open("a") as stream:
        stream.write(json.dumps({**summary["calls"][-1], "status": "received", "items": []}) + "\n")
    with pytest.raises(ValueError, match="inconsistent"):
        resume_synthetic(output, plan, lambda *a: pytest.fail("fetch"))


def test_multisource_resume_preserves_execution_order(tmp_path):
    output = tmp_path / "run"
    plan = resume_queries(2)
    calls = []
    def cr(query, limit):
        calls.append(("crossref", query))
        return [{"title": ["Synthetic"], "DOI": "10.1234/shared"}]
    def fail(*a):
        raise HTTPError("https://invalid", 429, "denied", {}, None)
    run_first50_discovery(output, queries=plan, delay_seconds=0,
                          raw_fetchers={"crossref": cr, "openalex": fail})
    def oa(query, limit):
        calls.append(("openalex", query))
        return [synthetic_item(query)]
    result = run_first50_discovery(output, queries=plan, delay_seconds=0, resume=True,
                                  raw_fetchers={"crossref": cr, "openalex": oa})
    assert calls == [(source, q.query_text) for q in plan for source in ("crossref", "openalex")]
    assert result["total_successful_calls"] == 4


def test_success_and_failure_transport_telemetry_persist_safely(tmp_path, monkeypatch):
    from psk_tmd.corpus.discovery import first50
    from urllib.parse import parse_qs, urlparse
    import io
    plan = resume_queries(2)
    keys = []
    class Response(io.StringIO):
        headers = {"X-RateLimit-Remaining": "1", "Authorization": "secret"}
    def fetch(request, **kwargs):
        keys.append(parse_qs(urlparse(request.full_url).query)["api_key"])
        if len(keys) == 2:
            raise HTTPError(request.full_url, 429, "synthetic-secret", {
                "X-RateLimit-Remaining": "0", "Authorization": "synthetic-secret",
            }, None)
        return Response(json.dumps({"results": [synthetic_item("query")]}))
    monkeypatch.setattr(first50.openalex, "urlopen", fetch)
    output = tmp_path / "run"
    result = run_first50_discovery(output, queries=plan, sources=("openalex",), delay_seconds=0,
                                  openalex_api_key="synthetic-secret")
    assert keys == [["synthetic-secret"]] * 2
    assert result["failure"] == {"type": "HTTPError", "http_status": 429, "rate_limit": {"remaining": "0"}}
    assert result["calls"][0]["rate_limit"] == {"remaining": "1"}
    assert result["rate_limit_last_seen"] == {"remaining": "0"}
    for path in output.iterdir():
        assert "synthetic-secret" not in path.read_text()


def test_no_terminal_failure_prefix_can_resume(tmp_path):
    output = tmp_path / "run"
    plan = incomplete_run(output)
    path = output / "run_summary.json"
    summary = read_json(path)
    summary["calls"].pop()
    summary["attempted_calls"] -= 1
    summary["failure"] = None
    summary["current_terminal_failure"] = None
    path.write_text(json.dumps(summary))
    result = resume_synthetic(output, plan, lambda q, n: [synthetic_item(q)])
    assert result["total_successful_calls"] == 4


def test_unexpected_write_failure_is_not_reported_as_provider_failure(tmp_path, monkeypatch):
    from psk_tmd.corpus.discovery import first50
    def broken(*a):
        raise OSError("synthetic-private")
    monkeypatch.setattr(first50, "_reconstruct_envelope", broken)
    with pytest.raises(RuntimeError, match="sanitized"):
        run_first50_discovery(tmp_path / "run", queries=queries(), sources=("openalex",), delay_seconds=0,
                              raw_fetchers={"openalex": lambda q, n: [synthetic_item(q)]})
    assert "synthetic-private" not in (tmp_path / "run" / "run_summary.json").read_text()


def received_unsaved_run(output, *, full_shape=False):
    """Synthetic checkpoint only; never copies real provider metadata."""
    plan = build_first50_queries() if full_shape else resume_queries(4)
    prefix = 485 if full_shape else 2
    attempted = []
    def fetch(query, limit):
        attempted.append(query)
        if len(attempted) > prefix:
            raise HTTPError('https://invalid', 429, 'synthetic', {}, None)
        count = (4 if len(attempted) <= 201 else 3) if full_shape else 1
        return [synthetic_item(query) for _ in range(count)]
    summary = run_first50_discovery(output, queries=plan, sources=('openalex',),
                                    result_limit=5, delay_seconds=0,
                                    raw_fetchers={'openalex': fetch})
    failure = {'type': 'PermissionError'}
    summary['failure'] = summary['current_terminal_failure'] = failure
    call = summary['calls'][-1]
    call['retrieved_at_utc'] = call['requested_at_utc']
    call['rate_limit'] = {'limit': '10000', 'remaining': '6286', 'credits_used': '10', 'reset': '58010'}
    summary['rate_limit_last_seen'] = dict(call['rate_limit'])
    if full_shape:
        summary['resume_history'] = [
            {'resume_id': 1, 'resumed_at_utc': summary['started_at_utc'],
             'prior_successful_calls': 115, 'prior_terminal_failure': {'type': 'HTTPError', 'http_status': 429},
             'attempted_calls_this_resume': 1, 'successful_calls_this_resume': 0,
             'terminal_failure': {'type': 'HTTPError', 'http_status': 401, 'rate_limit': {}},
             'delay_seconds': 1.0, 'openalex_api_key_configured': True},
            {'resume_id': 2, 'resumed_at_utc': summary['started_at_utc'],
             'prior_successful_calls': 115, 'prior_terminal_failure': {'type': 'HTTPError', 'http_status': 401, 'rate_limit': {}},
             'attempted_calls_this_resume': 371, 'successful_calls_this_resume': 370,
             'terminal_failure': failure, 'delay_seconds': 1.0, 'openalex_api_key_configured': True},
        ]
    (output / 'run_summary.json').write_text(json.dumps(summary), encoding='utf-8')
    return plan, summary


def test_received_unsaved_exact_485_prefix_preserves_history_and_retries_486(tmp_path):
    from psk_tmd.corpus.discovery import first50
    output = tmp_path / 'run'
    plan, old = received_unsaved_run(output, full_shape=True)
    before = {p.name: p.read_bytes() for p in output.iterdir()}
    loaded, completed, hits, normalized = first50._load_resume_state(
        output, first50.build_execution_plan(plan, sources=('openalex',)), 5,
    )
    assert len(completed) == 485
    assert len(hits) == len(normalized) == 1656
    assert loaded == old
    assert loaded['calls'][-1]['query_id'] == 'QRY-000486'
    assert loaded['calls'][-1]['query_text'] == 'perovskite oxide PdSe2 water splitting'
    assert {p.name: p.read_bytes() for p in output.iterdir()} == before
    attempted = []
    def fetch(query, limit):
        attempted.append(query)
        return [synthetic_item(query)]
    result = resume_synthetic(output, plan, fetch, result_limit=5)
    assert attempted == [q.query_text for q in plan[485:]]
    assert len(attempted) == 33
    assert result['status'] == 'complete'
    assert result['total_successful_calls'] == 518
    assert result['calls'][:485] == old['calls'][:485]
    assert result['resume_history'][:2] == old['resume_history']
    assert result['resume_history'][-1]['prior_terminal_call'] == old['calls'][-1]
    assert result['resume_history'][-1]['prior_terminal_failure'] == old['failure']
    assert (output / 'raw_openalex_items.jsonl').read_bytes().startswith(before['raw_openalex_items.jsonl'])
    raw = [json.loads(line) for line in (output / 'raw_openalex_items.jsonl').read_text().splitlines()]
    assert [r['call_id'] for r in raw] == [f'CALL-{i:06d}' for i in range(1,519)]


@pytest.mark.parametrize('damage', [
    'no-receipt', 'raw-for-failure', 'later-attempt', 'nonterminal', 'successful-status',
    'raw-count-zero', 'raw-count-positive', 'invalid-ranks', 'missing-earlier', 'duplicate',
    'unknown-failure', 'query-plan', 'provider', 'limit', 'complete', 'torn',
    'receipt-before-request', 'summary-success-count', 'http-with-receipt',
])
def test_received_unsaved_rejects_ambiguous_or_contradictory_evidence(tmp_path, damage):
    output = tmp_path / 'run'
    plan, summary = received_unsaved_run(output)
    call = summary['calls'][-1]
    raw_path = output / 'raw_openalex_items.jsonl'
    lines = raw_path.read_text().splitlines()
    kwargs = {'result_limit': 5}
    if damage == 'no-receipt':
        call.pop('retrieved_at_utc')
    elif damage == 'raw-for-failure':
        lines.append(json.dumps({**call, 'status': 'received', 'items': []}))
    elif damage == 'later-attempt':
        summary['calls'].append({**call, 'call_id': 'CALL-000004', 'query_id': 'QRY-000004'})
        summary['attempted_calls'] += 1
    elif damage == 'nonterminal':
        summary['calls'][0]['status'] = 'failed'
    elif damage == 'successful-status':
        call['status'] = 'complete'
    elif damage.startswith('raw-count'):
        call['raw_item_count'] = 0 if damage.endswith('zero') else 1
    elif damage == 'invalid-ranks':
        call['invalid_item_ranks'] = []
    elif damage == 'missing-earlier':
        lines.pop(0)
    elif damage == 'duplicate':
        lines.append(lines[0])
    elif damage == 'unknown-failure':
        summary['failure'] = summary['current_terminal_failure'] = {'type': 'RuntimeError'}
    elif damage == 'http-with-receipt':
        summary['failure'] = summary['current_terminal_failure'] = {'type': 'HTTPError', 'http_status': 429}
    elif damage == 'query-plan':
        qp = read_json(output / 'queries.json')
        qp[0]['query_text'] = 'changed'
        (output / 'queries.json').write_text(json.dumps(qp))
    elif damage == 'provider':
        call['provider'] = 'crossref'
    elif damage == 'limit':
        kwargs['result_limit'] = 6
    elif damage == 'complete':
        summary['status'] = 'complete'
    elif damage == 'receipt-before-request':
        call['retrieved_at_utc'] = '2000-01-01T00:00:00+00:00'
    elif damage == 'summary-success-count':
        summary['total_successful_calls'] += 1
    raw_path.write_text('\n'.join(lines) + ('' if damage == 'torn' else '\n'))
    (output / 'run_summary.json').write_text(json.dumps(summary))
    before = {p.name: p.read_bytes() for p in output.iterdir()}
    with pytest.raises(ValueError, match='inconsistent'):
        resume_synthetic(output, plan, lambda *a: pytest.fail('provider called'), **kwargs)
    assert before == {p.name: p.read_bytes() for p in output.iterdir()}


@pytest.mark.parametrize('status', [401, 429])
def test_permission_history_survives_subsequent_http_failure_and_resume(tmp_path, status):
    output = tmp_path / 'run'
    plan, original = received_unsaved_run(output)
    attempts = []
    def fail(query, limit):
        attempts.append(query)
        raise HTTPError('https://invalid', status, 'synthetic', {}, None)
    stopped = resume_synthetic(output, plan, fail, result_limit=5)
    assert attempts == [plan[2].query_text]
    assert stopped['failure']['http_status'] == status
    assert stopped['resume_history'][0]['prior_terminal_call'] == original['calls'][-1]
    result = resume_synthetic(output, plan, lambda q,n: [synthetic_item(q)], result_limit=5)
    assert result['status'] == 'complete'
    assert result['resume_history'][0] == stopped['resume_history'][0]


def test_permission_error_without_call_context_is_not_generically_allowed():
    from psk_tmd.corpus.discovery.first50 import _validate_safe_failure
    with pytest.raises(ValueError, match='received-but-unsaved'):
        _validate_safe_failure({'type': 'PermissionError'})

"""Metadata-only calibration workflow. No requests occur at import time."""

import json
import math
import os
import tempfile
import time
from collections import Counter, deque
from copy import deepcopy
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable
from urllib.error import HTTPError, URLError

from psk_tmd.corpus.discovery import crossref, openalex
from psk_tmd.corpus.discovery.candidates import (
    build_discovery_candidates, group_discovery_hits,
)
from psk_tmd.corpus.discovery.execution_plan import build_execution_plan
from psk_tmd.corpus.discovery.material_signals import APPROVED_TMD_FORMULAS
from psk_tmd.corpus.discovery.query_strategy import (
    DiscoveryQuery, SEED_PEROVSKITE_TERMS, build_query_family,
)
from psk_tmd.corpus.discovery.runner import DiscoveryHit
from psk_tmd.corpus.discovery.screening import screen_discovery_record


FIRST50_OXIDE_TERMS = ("oxide perovskite", "perovskite oxide", "ABO3")
FIRST50_APPLICATION_TERMS = (
    "photocatalysis", "photocatalytic", "water splitting",
    "hydrogen evolution", "oxygen evolution",
    "photoelectrocatalysis", "photoelectrochemical",
)
RawFetcher = Callable[[str, int], list[dict]]


def build_first50_queries() -> list[DiscoveryQuery]:
    """Balanced 518-query calibration, not an exhaustive Cartesian search.

    Generic chemistry: 3 oxide phrases x 7 applications; named seeds:
    8 existing seeds x 7 applications. Each of the 63 MX2 names receives
    all 7 application contexts with the same perovskite-oxide phrase.
    Avoid multiplying explicit formulas by oxide synonyms or named seeds.
    All queries run; reaching 50 candidates never truncates a family.
    """
    queries = []
    for family, terms in (
        ("generic_oxide", FIRST50_OXIDE_TERMS),
        ("named_abo3", SEED_PEROVSKITE_TERMS),
    ):
        queries.extend(build_query_family(
            family=family, perovskite_terms=terms,
            tmd_terms=("transition metal dichalcogenide",),
            photo_terms=FIRST50_APPLICATION_TERMS,
            start_index=len(queries) + 1,
        ))
    queries.extend(build_query_family(
        family="expanded_mx2",
        perovskite_terms=("perovskite oxide",),
        tmd_terms=APPROVED_TMD_FORMULAS,
        photo_terms=FIRST50_APPLICATION_TERMS,
        start_index=len(queries) + 1,
    ))
    return queries


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _write_json(path: Path, value) -> None:
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)


def _replace_json(path: Path, value) -> None:
    """Replace one derived artifact; never used for raw evidence."""
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent,
            prefix=f".{path.name}.", suffix=".tmp", delete=False,
        ) as stream:
            temporary = Path(stream.name)
            json.dump(value, stream, ensure_ascii=False, indent=2)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def _reconstruct_envelope(envelope, hits, normalized):
    source = envelope["provider"]
    builder = {"crossref": crossref.build_crossref_discovery_record,
               "openalex": openalex.build_openalex_discovery_record}[source]
    invalid = []
    for rank, raw_item in enumerate(envelope["items"], start=1):
        try:
            record = builder(deepcopy(raw_item), discovery_id=f"DSC-{len(hits) + 1:06d}")
        except ValueError:
            invalid.append(rank)
            continue
        hits.append(DiscoveryHit(
            query_id=envelope["query_id"], query_text=envelope["query_text"],
            family=envelope["family"], source=source, source_rank=rank, record=record,
        ))
        normalized.append({
            **{key: envelope[key] for key in (
                "call_id", "query_id", "query_text", "family", "provider", "retrieved_at_utc",
            )},
            "raw_item_rank": rank, "record": record.model_dump(mode="json"),
        })
    return invalid


def _validate_safe_failure(failure, *, unsaved_call=None, positions=None, position=None):
    if failure is None:
        return
    if not isinstance(failure, dict) or set(failure) - {"type", "http_status", "rate_limit"}:
        raise ValueError("Invalid failure metadata")
    if failure.get("type") == "PermissionError":
        # Not a generic operational failure. The caller must also verify the
        # successful raw prefix and absence of this call's envelope.
        if failure != {"type": "PermissionError"} or not isinstance(unsaved_call, dict):
            raise ValueError("Permission failure requires received-but-unsaved evidence")
        if type(position) is not int or not 0 <= position < len(positions):
            raise ValueError("Invalid unsaved call position")
        item, source = positions[position]
        expected = {"call_id": f"CALL-{position + 1:06d}", "query_id": item.query_id,
                    "query_text": item.query_text, "family": item.family,
                    "provider": source, "status": "failed"}
        required = set(expected) | {"requested_at_utc", "retrieved_at_utc"}
        if not required <= set(unsaved_call) or set(unsaved_call) - required - {"rate_limit"}:
            raise ValueError("Contradictory or missing unsaved call metadata")
        if any(unsaved_call[key] != value for key, value in expected.items()):
            raise ValueError("Unsaved call does not match execution plan")
        requested = datetime.fromisoformat(unsaved_call["requested_at_utc"])
        received = datetime.fromisoformat(unsaved_call["retrieved_at_utc"])
        if requested.tzinfo is None or received.tzinfo is None or received < requested:
            raise ValueError("Invalid response receipt timestamp")
        _validate_rate_limit(unsaved_call.get("rate_limit", {}))
        return
    if failure.get("type") not in ("HTTPError", "URLError", "OSError", "TimeoutError",
                                    "ConnectionError", "ConnectionResetError"):
        raise ValueError("Non-operational failure requires review")
    if "http_status" in failure and (type(failure["http_status"]) is not int
                                     or not 100 <= failure["http_status"] <= 599):
        raise ValueError("Invalid HTTP status")
    _validate_rate_limit(failure.get("rate_limit", {}))


def _validate_rate_limit(limits):
    if not isinstance(limits, dict) or set(limits) - {"limit", "remaining", "credits_used", "reset"}:
        raise ValueError("Invalid rate-limit fields")
    for value in limits.values():
        if not isinstance(value, str) or not value.replace(".", "", 1).isascii() or not value.replace(".", "", 1).isdigit():
            raise ValueError("Invalid rate-limit value")


def _load_resume_state(output_dir, plan, result_limit):
    """Validate authoritative evidence before requests; derived files are ignored.

    A torn raw append or raw/summary mismatch requires human review, never repair.
    Schema 1 is the original first50 checkpoint; schema 2 adds resume history.
    """
    try:
        for path in output_dir.iterdir():
            if path.is_symlink() or getattr(path.stat(), "st_file_attributes", 0) & 0x400:
                raise ValueError("Reparse artifact")
        expected_plan = json.loads(json.dumps([asdict(item) for item in plan]))
        stored_plan = json.loads((output_dir / "queries.json").read_text(encoding="utf-8"))
        summary = json.loads((output_dir / "run_summary.json").read_text(encoding="utf-8"))
        if stored_plan != expected_plan or summary["status"] != "incomplete":
            raise ValueError("Plan/status mismatch")
        if summary["schema_version"] not in (1, 2) or summary["result_limit"] != result_limit:
            raise ValueError("Configuration mismatch")
        for key in ("delay_seconds", "original_delay_seconds"):
            value = summary.get(key, summary["delay_seconds"])
            if not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
                raise ValueError("Invalid delay")
        datetime.fromisoformat(summary["started_at_utc"])
        positions = [(item, source) for item in plan for source in item.sources]
        calls = summary["calls"]
        if not isinstance(calls, list):
            raise ValueError("Invalid calls")
        _validate_safe_failure(summary["failure"], unsaved_call=calls[-1] if calls else None,
                               positions=positions, position=len(calls) - 1)
        _validate_rate_limit(summary.get("rate_limit_last_seen", {}))
        history = summary.get("resume_history", [])
        if not isinstance(history, list):
            raise ValueError("Invalid resume history")
        for index, session in enumerate(history, start=1):
            if set(session) - {"prior_terminal_call"} != {"resume_id", "resumed_at_utc", "prior_successful_calls",
                                "prior_terminal_failure", "attempted_calls_this_resume",
                                "successful_calls_this_resume", "terminal_failure",
                                "delay_seconds", "openalex_api_key_configured"}:
                raise ValueError("Invalid history fields")
            if session["resume_id"] != index or type(session["openalex_api_key_configured"]) is not bool:
                raise ValueError("Invalid history identity")
            prior_failure = session["prior_terminal_failure"]
            if "prior_terminal_call" in session and prior_failure != {"type": "PermissionError"}:
                raise ValueError("Unexpected prior call snapshot")
            _validate_safe_failure(
                prior_failure, unsaved_call=session.get("prior_terminal_call"),
                positions=positions, position=session["prior_successful_calls"],
            )
            terminal_position = session["prior_successful_calls"] + session["successful_calls_this_resume"]
            if session["terminal_failure"] == {"type": "PermissionError"}:
                if index == len(history):
                    snapshot = calls[-1] if calls else None
                    if terminal_position != len(calls) - 1:
                        raise ValueError("Terminal permission position mismatch")
                else:
                    following = history[index]
                    if (following["prior_successful_calls"] != terminal_position
                            or following["prior_terminal_failure"] != session["terminal_failure"]):
                        raise ValueError("Permission failure history discontinuity")
                    snapshot = following.get("prior_terminal_call")
                _validate_safe_failure(session["terminal_failure"], unsaved_call=snapshot,
                                       positions=positions, position=terminal_position)
            else:
                _validate_safe_failure(session["terminal_failure"])
            datetime.fromisoformat(session["resumed_at_utc"])
            for key in ("prior_successful_calls", "attempted_calls_this_resume", "successful_calls_this_resume"):
                if type(session[key]) is not int or session[key] < 0:
                    raise ValueError("Invalid session counts")
            if (session["attempted_calls_this_resume"] - session["successful_calls_this_resume"]
                    != int(session["terminal_failure"] is not None)):
                raise ValueError("Session failure count mismatch")
            if not math.isfinite(session["delay_seconds"]) or session["delay_seconds"] < 0:
                raise ValueError("Invalid session delay")
        if (not isinstance(calls, list) or len(calls) > len(positions)
                or summary["attempted_calls"] != len(calls)
                or summary["planned_calls"] != len(positions)):
            raise ValueError("Invalid prefix length")
        completed = []
        for index, call in enumerate(calls):
            item, source = positions[index]
            expected = {"call_id": f"CALL-{index + 1:06d}", "query_id": item.query_id,
                        "query_text": item.query_text, "family": item.family, "provider": source}
            if any(call[key] != value for key, value in expected.items()):
                raise ValueError("Call prefix mismatch")
            allowed = set(expected) | {"requested_at_utc", "retrieved_at_utc", "status",
                                       "raw_item_count", "invalid_item_ranks", "rate_limit"}
            if set(call) - allowed:
                raise ValueError("Unexpected call fields")
            _validate_rate_limit(call.get("rate_limit", {}))
            datetime.fromisoformat(call["requested_at_utc"])
            if call["status"] == "complete":
                datetime.fromisoformat(call["retrieved_at_utc"])
                if type(call["raw_item_count"]) is not int or call["raw_item_count"] < 0:
                    raise ValueError("Invalid raw count")
                completed.append(call)
            elif call["status"] != "failed" or index != len(calls) - 1:
                raise ValueError("Nonterminal failure")
            elif summary["failure"] == {"type": "PermissionError"}:
                # Exact shape checked above; raw-envelope absence checked below.
                pass
            elif any(key in call for key in ("retrieved_at_utc", "raw_item_count", "invalid_item_ranks")):
                raise ValueError("Failed call with received evidence requires review")
        failed = len(calls) != len(completed)
        if bool(summary["failure"]) != failed or len(completed) == len(positions):
            raise ValueError("Failure/completion mismatch")
        if summary["schema_version"] == 2:
            if (summary["total_successful_calls"] != len(completed)
                    or summary["current_terminal_failure"] != summary["failure"]
                    or summary["original_started_at_utc"] != summary["started_at_utc"]):
                raise ValueError("Summary accounting mismatch")
            if history and (history[-1]["prior_successful_calls"] + history[-1]["successful_calls_this_resume"]
                            != len(completed) or history[-1]["terminal_failure"] != summary["failure"]):
                raise ValueError("History accounting mismatch")
        envelopes = {}
        for source in plan[0].sources:
            path = output_dir / f"raw_{source}_items.jsonl"
            with path.open(encoding="utf-8") as stream:
                source_ids = []
                for line in stream:
                    if not line.endswith("\n"):
                        raise ValueError("Torn raw append")
                    envelope = json.loads(line)
                    call_id = envelope["call_id"]
                    if (call_id in envelopes or envelope["provider"] != source
                            or envelope["status"] != "received"
                            or not isinstance(envelope["items"], list)):
                        raise ValueError("Invalid raw envelope")
                    envelopes[call_id] = envelope
                    source_ids.append(call_id)
                if source_ids != [call["call_id"] for call in completed if call["provider"] == source]:
                    raise ValueError("Raw prefix mismatch")
        if set(envelopes) != {call["call_id"] for call in completed}:
            raise ValueError("Raw count mismatch")
        hits, normalized = [], []
        for call in completed:
            envelope = envelopes[call["call_id"]]
            if set(envelope) != {"call_id", "query_id", "query_text", "family", "provider",
                                 "requested_at_utc", "retrieved_at_utc", "status", "items"} | (
                                     {"rate_limit"} if "rate_limit" in call else set()):
                raise ValueError("Unexpected envelope fields")
            if envelope.get("rate_limit") != call.get("rate_limit"):
                raise ValueError("Telemetry mismatch")
            for key in ("call_id", "query_id", "query_text", "family", "provider",
                        "requested_at_utc", "retrieved_at_utc"):
                if envelope[key] != call[key]:
                    raise ValueError("Raw metadata mismatch")
            if call["raw_item_count"] != len(envelope["items"]):
                raise ValueError("Raw item count mismatch")
            if _reconstruct_envelope(envelope, hits, normalized) != call["invalid_item_ranks"]:
                raise ValueError("Invalid record ranks mismatch")
        if (summary["raw_item_count"] != sum(len(e["items"]) for e in envelopes.values())
                or summary["normalized_hit_count"] != len(hits)):
            raise ValueError("Evidence count mismatch")
        if not isinstance(summary["started_at_utc"], str):
            raise ValueError("Missing start time")
        return summary, completed, hits, normalized
    except (OSError, ValueError, KeyError, TypeError, IndexError):
        raise ValueError("Resume evidence is inconsistent; no requests or repairs performed.") from None


def _build_review_queue(candidate_rows: list[dict], screening_rows: list[dict]) -> list[dict]:
    """Round-robin sorted families, best source rank then stable group key.

    This is a calibration queue, not a representative or scientifically
    accepted subset. Include preliminary exclusions for human inspection.
    """
    screening_by_id = {row["candidate_id"]: row for row in screening_rows}
    families = sorted({family for row in candidate_rows for family in row["families"]})
    ordered = sorted(candidate_rows, key=lambda row: (
        min(rank["best_rank"] for rank in row["source_ranks"]), row["group_key"],
    ))
    buckets = {
        family: deque(row for row in ordered if family in row["families"])
        for family in families
    }
    selected = set()
    queue = []
    while len(queue) < 50:
        added = False
        for family in families:
            bucket = buckets[family]
            while bucket and bucket[0]["candidate_id"] in selected:
                bucket.popleft()
            if not bucket:
                continue
            row = bucket.popleft()
            selected.add(row["candidate_id"])
            queue.append({
                **row, **screening_by_id[row["candidate_id"]],
                "review_rank": len(queue) + 1, "selection_family": family,
            })
            added = True
            if len(queue) == 50:
                break
        if not added:
            break
    return queue


def _serialize_candidates(hits):
    candidates = build_discovery_candidates(hits)
    grouped_hits = group_discovery_hits(hits)
    candidate_rows = []
    screening_rows = []
    for candidate in candidates:
        candidate_rows.append({
            "candidate_id": candidate.candidate_id, "group_key": candidate.group_key,
            "hit_count": candidate.hit_count, "query_ids": candidate.query_ids,
            "query_texts": candidate.query_texts, "families": candidate.families,
            "sources": candidate.sources,
            "source_ranks": [asdict(rank) for rank in candidate.source_ranks],
            "record": candidate.record.model_dump(mode="json"),
            "discovery_ids": [
                hit.record.discovery_id for hit in grouped_hits[candidate.group_key]
            ],
        })
        screening = screen_discovery_record(candidate.record)
        # Absence of a parser signal is not scientific evidence of absence.
        # Even legacy PASS records require ABO3/oxygen-dominance, phase,
        # heterostructure and photocatalytic water-redox manual confirmation.
        halide_only = (screening.has_halide_perovskite_signal
                       and not screening.has_oxide_perovskite_signal)
        screening_rows.append({
            "candidate_id": candidate.candidate_id,
            "preliminary_decision": "exclude" if halide_only else "uncertain",
            "preliminary_exclusion_reason": "halide_perovskite" if halide_only else None,
            "manual_review_required": True,
            "screening_signals": asdict(screening),
        })
    review_queue = _build_review_queue(candidate_rows, screening_rows)
    return candidate_rows, screening_rows, review_queue


def run_first50_discovery(
    output_dir: Path,
    *,
    queries: list[DiscoveryQuery] | None = None,
    sources: tuple[str, ...] = ("crossref", "openalex"),
    result_limit: int = 50,
    delay_seconds: float = 1.0,
    raw_fetchers: dict[str, RawFetcher] | None = None,
    openalex_api_key: str | None = None,
    resume: bool = False,
) -> dict:
    """Preserve raw items before parsing, with explicit per-item provenance.

    Existing directories require explicit validated resume. Provider failures stop without
    retry; invalid records are logged by raw rank and retained in raw items.
    Unexpected exceptions are recorded and re-raised after checkpointing.
    Raw items are unmodified JSON values, not byte-for-byte HTTP archives.
    """
    output_dir = Path(output_dir).absolute()
    if "pilot_v0_1" in (part.casefold() for part in output_dir.parts):
        raise ValueError("The frozen pilot output is forbidden.")
    if output_dir.exists() and not resume:
        raise FileExistsError("Output already exists; refusing to reuse it.")
    if resume and not output_dir.is_dir():
        raise ValueError("Resume requires an existing run directory.")
    for ancestor in (output_dir, *output_dir.parents):
        if ancestor.is_symlink() or (
            ancestor.exists()
            and getattr(ancestor.stat(), "st_file_attributes", 0) & 0x400
        ):
            raise ValueError("Reparse-point output paths are forbidden.")
    if not 1 <= result_limit <= 100:
        raise ValueError("result_limit must be between 1 and 100.")
    if not math.isfinite(delay_seconds) or delay_seconds < 0:
        raise ValueError("delay_seconds must be finite and non-negative.")
    selected_queries = build_first50_queries() if queries is None else queries
    if not selected_queries or len({q.query_id for q in selected_queries}) != len(selected_queries):
        raise ValueError("Queries must be non-empty with unique IDs.")
    if any(not value.strip() for q in selected_queries for value in (
        q.query_id, q.query_text, q.family,
    )):
        raise ValueError("Query IDs, text and families must be non-empty.")
    if len({q.query_text.casefold() for q in selected_queries}) != len(selected_queries):
        raise ValueError("Query texts must be unique.")
    plan = build_execution_plan(selected_queries, sources=sources)
    if any(source not in ("crossref", "openalex") for item in plan for source in item.sources):
        raise ValueError("Only Crossref and OpenAlex are supported.")
    fetchers = raw_fetchers if raw_fetchers is not None else {
        "crossref": lambda query, limit: crossref.fetch_crossref_items(query, rows=limit),
        "openalex": lambda query, limit: openalex.fetch_openalex_result(query, per_page=limit, api_key=openalex_api_key),
    }
    if any(source not in fetchers for item in plan for source in item.sources):
        raise ValueError("A fetcher is required for every selected provider.")
    prior = None
    hits, normalized, calls = [], [], []
    started = _utc_now()
    if resume:
        prior, calls, hits, normalized = _load_resume_state(output_dir, plan, result_limit)
        started = prior["started_at_utc"]
    else:
        # Atomic final-directory reservation precedes all network operations.
        output_dir.mkdir(parents=True, exist_ok=False)
        _write_json(output_dir / "queries.json", [asdict(item) for item in plan])
        for source in plan[0].sources:
            (output_dir / f"raw_{source}_items.jsonl").touch(exist_ok=False)
    prior_successful = len(calls)
    session_started = _utc_now()
    rate_limit_last_seen = dict(prior.get("rate_limit_last_seen", {})) if prior else {}
    failure = None
    unexpected_failure = False
    fetching = False
    try:
        position = 0
        for item in plan:
            for source in item.sources:
                position += 1
                if position <= prior_successful:
                    continue
                if calls and delay_seconds:
                    time.sleep(delay_seconds)
                call = {
                    "call_id": f"CALL-{len(calls) + 1:06d}",
                    "query_id": item.query_id, "query_text": item.query_text,
                    "family": item.family, "provider": source,
                    "requested_at_utc": _utc_now(), "status": "started",
                }
                calls.append(call)
                fetching = True
                response = fetchers[source](item.query_text, result_limit)
                fetching = False
                if isinstance(response, openalex.OpenAlexFetchResult):
                    raw_items = response.items
                    call["rate_limit"] = dict(response.rate_limit)
                    rate_limit_last_seen.update(response.rate_limit)
                else:
                    raw_items = response
                call["retrieved_at_utc"] = _utc_now()
                envelope = {**call, "status": "received", "items": raw_items}
                with (output_dir / f"raw_{source}_items.jsonl").open("a", encoding="utf-8") as stream:
                    stream.write(json.dumps(envelope, ensure_ascii=False) + "\n")
                call["raw_item_count"] = len(raw_items)
                call["invalid_item_ranks"] = _reconstruct_envelope(envelope, hits, normalized)
                call["status"] = "complete"
    except Exception as error:
        # Never persist exception text: it may contain credential-bearing URLs.
        failure = {"type": type(error).__name__}
        if isinstance(error, HTTPError):
            failure["http_status"] = error.code
            if source == "openalex":
                limits = openalex.openalex_http_failure(error)["rate_limit"]
                if limits:
                    failure["rate_limit"] = limits
                    rate_limit_last_seen.update(limits)
        if isinstance(error, openalex.OpenAlexRequestError):
            failure = {"type": error.failure_type, "rate_limit": error.rate_limits}
            if error.status is not None:
                failure["http_status"] = error.status
            rate_limit_last_seen.update(error.rate_limits)
        unexpected_failure = not (fetching and isinstance(
            error, (URLError, OSError, openalex.OpenAlexRequestError),
        ))
        if calls:
            calls[-1]["status"] = "failed"

    candidate_rows, screening_rows, review_queue = _serialize_candidates(hits)
    summary = {
        "schema_version": 2, "status": "incomplete" if failure else "complete",
        "started_at_utc": started, "finished_at_utc": _utc_now(),
        "planned_calls": sum(len(item.sources) for item in plan),
        "attempted_calls": len(calls), "failure": failure, "calls": calls,
        "result_limit": result_limit, "delay_seconds": delay_seconds,
        "raw_item_count": sum(call.get("raw_item_count", 0) for call in calls),
        "normalized_hit_count": len(hits), "unique_candidate_count": len(candidate_rows),
        "target_candidate_count": 50, "target_met": len(candidate_rows) >= 50,
        "review_queue_count": len(review_queue),
        "query_family_counts": dict(Counter(item.family for item in plan)),
        "decision_counts": dict(Counter(row["preliminary_decision"] for row in screening_rows)),
        "deduplication": "normalized DOI; without DOI, normalized title only (no year/authorship)",
        "selection": (
            "All hits and candidates retained; no early retrieval stop. Review queue: "
            "up to 50 unique candidates, round-robin sorted query families, "
            "best source rank then group key. Calibration only, not representative."
        ),
        "scientific_scope": (
            "ABO3-derived oxide with oxygen as principal anion; MX2 phase and "
            "photocatalytic water-redox relevance require manual confirmation."
        ),
    }
    history = deepcopy(prior.get("resume_history", [])) if prior else []
    if resume:
        history.append({
            "resume_id": len(history) + 1, "resumed_at_utc": session_started,
            "prior_successful_calls": prior_successful,
            "prior_terminal_failure": prior["failure"],
            "attempted_calls_this_resume": len(calls) - prior_successful,
            "successful_calls_this_resume": sum(c["status"] == "complete" for c in calls) - prior_successful,
            "terminal_failure": failure, "delay_seconds": delay_seconds,
            "openalex_api_key_configured": bool(openalex_api_key),
        })
        if prior["failure"] == {"type": "PermissionError"}:
            # Preserve receipt timestamp and all original failed-call facts;
            # this snapshot is history, never successful provider evidence.
            history[-1]["prior_terminal_call"] = deepcopy(prior["calls"][-1])
    summary.update({
        "original_started_at_utc": started,
        "original_delay_seconds": prior.get("original_delay_seconds", prior["delay_seconds"]) if prior else delay_seconds,
        "delay_seconds": prior["delay_seconds"] if prior else delay_seconds,
        "total_successful_calls": sum(c["status"] == "complete" for c in calls),
        "current_terminal_failure": failure, "resume_history": history,
        "rate_limit_last_seen": rate_limit_last_seen,
        "openalex_api_key_configured": bool(openalex_api_key),
    })
    write_derived = _replace_json if resume else _write_json
    write_derived(output_dir / "normalized_records.json", normalized)
    write_derived(output_dir / "deduplicated_candidates.json", candidate_rows)
    write_derived(output_dir / "screening_results.json", screening_rows)
    write_derived(output_dir / "first50_review_queue.json", review_queue)
    write_derived(output_dir / "run_summary.json", summary)
    if unexpected_failure:
        raise RuntimeError("Discovery failed unexpectedly; see sanitized run_summary.json.") from None
    return summary

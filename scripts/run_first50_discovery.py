"""Explicit opt-in live metadata calibration. Does not load .env."""

import argparse
import json
import os
import re

from psk_tmd.common.config import PROJECT_ROOT
from psk_tmd.corpus.discovery.first50 import build_first50_queries, run_first50_discovery


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-name", default="first50_v0_1")
    parser.add_argument("--sources", nargs="+", choices=("crossref", "openalex"),
                        default=["crossref", "openalex"])
    parser.add_argument("--result-limit", type=int, default=50)
    parser.add_argument("--delay-seconds", type=float, default=1.0)
    parser.add_argument("--execute", action="store_true", help="Allow live provider calls.")
    parser.add_argument("--resume", action="store_true", help="Validate and resume an incomplete run.")
    args = parser.parse_args()
    if not re.fullmatch(r"first50_v[0-9]+_[0-9]+", args.run_name):
        parser.error("run-name must have the form first50_vN_N")
    output = PROJECT_ROOT / "data" / "interim" / "corpus" / "discovery" / args.run_name
    if (output.exists() or output.is_symlink()) and not args.resume:
        parser.error("Output already exists; refusing to reuse it.")
    if args.resume and not output.is_dir():
        parser.error("Resume requires an existing run directory.")
    queries = build_first50_queries()
    print(f"queries={len(queries)} planned_calls={len(queries) * len(args.sources)} output={output}")
    if not args.execute:
        print("PREVIEW ONLY: no requests or output writes. Live execution requires --execute.")
        return
    api_key = (os.environ.get("OPENALEX_API_KEY", "").strip() or None
               if "openalex" in args.sources else None)
    print(f"openalex_api_key_configured={str(bool(api_key)).lower()}")
    try:
        summary = run_first50_discovery(
            output, queries=queries, sources=tuple(args.sources),
            result_limit=args.result_limit, delay_seconds=args.delay_seconds,
            openalex_api_key=api_key, resume=args.resume,
        )
    except Exception:
        # Do not let a transport/library traceback disclose request URLs.
        raise SystemExit("Discovery failed; inspect safe checkpoint evidence or validate run state.") from None
    print(json.dumps({key: summary[key] for key in (
        "status", "attempted_calls", "raw_item_count", "normalized_hit_count",
        "unique_candidate_count", "target_met", "review_queue_count",
        "decision_counts", "failure",
    )}, indent=2))
    if summary["status"] != "complete":
        raise SystemExit(1)


if __name__ == "__main__":
    main()

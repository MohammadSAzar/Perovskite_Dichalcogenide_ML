"""Run the built-in synthetic development plan only."""
import argparse
import json
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", required=True, choices=["development"])
    parser.add_argument("--plan", required=True, choices=["synthetic", "multimodal", "resolution"])
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
    from psk_tmd.corpus.extraction.pipeline.contracts import demo
    from psk_tmd.corpus.extraction.pipeline.runner import run

    from psk_tmd.corpus.extraction.pipeline.fixtures import multimodal, resolution_plan
    plans = {"synthetic": demo, "multimodal": multimodal, "resolution": resolution_plan}
    result = run(plans[args.plan](args.output))
    print(json.dumps(result, sort_keys=True, indent=2))
    return int(bool(result["coverage"]["source_status"].get("failed")))


if __name__ == "__main__":
    raise SystemExit(main())

"""Measure company-area search against the answer key; offline, no model calls.

Checks only the first stage: whether the expected area is among the candidates
the application retrieves for each address, and whether forbidden areas appear.
Run with the application environment from the workspace root:
  uv run --project WASEL python experiments/geography-answer-key/retrieval_baseline.py \
    experiments/geography-answer-key/cases.json scratch/routing-data/wasel-routing-test-v1.json
"""

import json
import sys
from pathlib import Path

from wasel_runtime.routing_reference import RoutingData, RoutingPolicy, RoutingReference


def main(key_path: Path, reference_path: Path) -> None:
    key = json.loads(key_path.read_text(encoding="utf-8"))
    data = RoutingData.model_validate_json(reference_path.read_text(encoding="utf-8"))
    policy = RoutingPolicy(
        dual_service_group="Beirut", bulky_above_kg="10", candidate_limit=8
    )
    reference = RoutingReference(data, policy)
    found = missed = noisy = 0
    for case in key["cases"]:
        names = [area for _, area in reference._candidates(case["original_address"])]
        expected = case["expected"]
        wanted = set(expected.get("areas", ()))
        for alternative in case.get("also_acceptable", ()):
            wanted |= set(alternative.get("areas", ()))
        forbidden = set(case.get("must_not", ())) & set(names)
        noisy += bool(forbidden)
        if expected["status"] == "resolved":
            if wanted & set(names):
                found += 1
            else:
                missed += 1
                print(
                    "MISSED",
                    case["reference"],
                    "| wanted",
                    sorted(wanted),
                    "| got",
                    names[:4],
                )
        if forbidden:
            print(
                "NOISE ",
                case["reference"],
                "| must_not among candidates:",
                sorted(forbidden),
            )
    print(
        f"\nresolved cases: right area among candidates {found}, missing {missed}; "
        f"cases with a must_not candidate: {noisy}"
    )


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))

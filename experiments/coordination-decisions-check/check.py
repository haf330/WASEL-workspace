"""Zero-retention check of OpenRouter's Decisions endpoint (M119). Two live calls.

    uv run --project WASEL python experiments/coordination-decisions-check/check.py OUTPUT_DIR

Sends one invented routing question to `openai/gpt-6-luna-decisions`, once pinned to each
provider, with `zdr: true`, `data_collection: deny` and no fallbacks. Saves each HTTP status
and body (never the key) to OUTPUT_DIR/results.json; keep it under ignored scratch.
"""

import json
import os
import sys
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parents[2]
URL = "https://openrouter.ai/api/alpha/decisions"
MODEL = "openai/gpt-6-luna-decisions"
PROVIDERS = ("azure", "openai")

STATE = {
    "reply_from_person": "Yesterday at 11 I went to the address and nobody opened.",
    "open_cases_for_this_person": {
        "case_A": {
            "order": "SIM-A-1001",
            "our_last_question": "Order SIM-A-1001: what happened when you tried to deliver?",
        },
        "case_B": {
            "order": "SIM-B-1002",
            "our_last_question": "Order SIM-B-1002: where is the parcel now?",
        },
    },
}
QUESTIONS = {
    "case": {
        "type": "choice",
        "instructions": "Which open case is this reply about?",
        "criteria": {
            "case_A": "The reply answers case_A's question.",
            "case_B": "The reply answers case_B's question.",
            "unclear": "It is not clear which case the reply is about.",
        },
    }
}


def main() -> None:
    from wasel_runtime.geography.settings import load_credentials_file

    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    load_credentials_file(ROOT / "WASEL/.env")
    key = os.environ["OPENROUTER_API_KEY"]
    results = []
    with httpx.Client(timeout=60, trust_env=False) as client:
        for provider in PROVIDERS:
            body = {
                "model": MODEL,
                "state": STATE,
                "questions": QUESTIONS,
                "provider": {
                    "only": [provider],
                    "allow_fallbacks": False,
                    "zdr": True,
                    "data_collection": "deny",
                },
            }
            response = client.post(URL, json=body, headers={"Authorization": f"Bearer {key}"})
            try:
                payload = response.json()
            except ValueError:
                payload = {"raw_text": response.text[:2000]}
            results.append({"provider": provider, "status": response.status_code, "body": payload})
            print(provider, response.status_code, json.dumps(payload, ensure_ascii=False)[:400])
    (output / "results.json").write_text(json.dumps(results, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()

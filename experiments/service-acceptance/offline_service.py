"""The service as its own process with scripted model answers (P9 offline mode).

Everything is the real application service and web entry; only the model answers are
scripted, so the run costs nothing and is repeatable. The paid mode starts the real
`python -m wasel_runtime ... serve --test-chat` command instead of this file.

Usage (the runner starts it): offline_service.py --settings FILE --port N
"""

import argparse
import json
import re
import sys
import time
from pathlib import Path

APP = Path(__file__).resolve().parents[2] / "WASEL"
sys.path[:0] = [str(APP / "tests"), str(APP / "tests/integration")]

from scenarios import APPROVALS, FIELDS, FINISHED  # noqa: E402

ARABIC = re.compile(r"[؀-ۿ]")


class OrderModel:
    """Answers by the newest message, from the scenario texts. Slow on purpose, so a second
    message can arrive while a turn runs."""

    def __init__(self, delay: float):
        self.delay = delay

    def generate(self, messages, *, proposal, audit=False, **kwargs):
        from test_semantic_intake import report
        from test_service import expand

        raw = json.loads(messages[-1]["content"])
        if audit:
            return {"content": report(raw.get("request", raw)).model_dump_json()}, {}
        if not proposal:
            return {"content": "Noted. Anything else?"}, {}
        time.sleep(self.delay)
        if "semantic_request" in raw:  # the review's one repair attempt: propose again
            raw = raw["semantic_request"]
        # OC6 (app 4eb0edb): a reading that completes the order but says no_change is asked
        # once to apply the completion rule. Answer the same request again, as finished.
        complete = "completion_check" in raw
        if complete:
            raw = next(
                found
                for found in (
                    json.loads(m["content"])
                    for m in reversed(messages)
                    if m.get("role") != "tool" and str(m.get("content") or "").startswith("{")
                )
                if "request" in found
            )
        if "request" not in raw:
            raise ValueError(
                f"offline model: unexpected call {raw.get('validation_error') or sorted(raw)}"
            )
        context = expand(raw["request"], raw["shared_values"], raw["reference_key"])
        talk = context["conversation"]
        merchant = [m for m in talk if m["role"] == "merchant"]
        latest = merchant[-1]
        language = "ar" if ARABIC.search(latest["text"]) else "en"
        answer = {"changes": [], "response_language": language}
        cite = [{"message_id": latest["id"], "excerpt": latest["text"]}]
        summaries = [m["id"] for m in talk if m["id"].startswith("summary-")]
        if latest["text"] in FINISHED:
            answer |= {"intent": "finished", "intent_evidence": cite}
        elif latest["text"] in APPROVALS and summaries:
            answer |= {
                "review_decision": "approve",
                "review_reference": summaries[-1].removeprefix("summary-"),
                "review_evidence": cite,
            }
        else:
            seen = {}
            for message in merchant:
                for field, value, excerpt, kind in FIELDS.get(message["text"], ()):
                    seen[field] = {
                        "field": field,
                        "value": value,
                        "kind": kind,
                        "evidence": [{"message_id": message["id"], "excerpt": excerpt}],
                    }
            answer["changes"] = list(seen.values())
            if complete:
                answer |= {"intent": "finished", "intent_evidence": cite}
        call = {"id": "p", "function": {"name": "propose_order_changes"}}
        call["function"]["arguments"] = json.dumps(answer)
        return {"tool_calls": [call]}, {}


class PickupModel:
    """Confirms the pickup on the merchant's yes."""

    async def complete(self, messages, context):
        from test_pickup_conversation import turn

        # The scenario's only merchant message is the second message of the pickup chat.
        return turn(
            "confirm",
            cited=2,
            evidence="yes, please send it",
            ready_time="ready at 3 pm",
            vehicle="car",
            vehicle_evidence="send a car",
        )


def coordinator_models():
    from test_investigation_agent import Models, ask, step

    models = Models()
    # The agent asks the merchant one question, then waits; enough to exercise the wiring.
    models.queue("decide", step("ask", ask=[ask("merchant", "What did the customer tell you?")]))
    models.m["decide"].default = step("wait")
    return models


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--settings", type=Path, required=True)
    parser.add_argument("--port", type=int, required=True)
    parser.add_argument("--delay", type=float, default=1.0)
    args = parser.parse_args()

    import uvicorn

    from wasel_core.memory.database import SQLiteDatabase
    from wasel_core.pickup.conversation import PickupConversation
    from wasel_runtime.channel import LocalChannel
    from wasel_runtime.http import create_app
    from wasel_runtime.service import Service
    from wasel_runtime.settings import load_settings

    settings = load_settings(args.settings)
    channel = LocalChannel(SQLiteDatabase(settings.application_database, dataset="synthetic"))
    models = coordinator_models()
    service = Service(
        settings,
        endpoint=OrderModel(args.delay),
        messaging=channel,
        pickup_conversation=lambda coordinator: PickupConversation(coordinator, PickupModel()),
        coordinator=lambda store, messaging, company, policy, clock: models.factory(
            store, messaging, company, policy, clock
        ),
    )
    import os

    app = create_app(
        service, secret=os.environ["WASEL_CHANNEL_SECRET"], channel=channel, test_chat=True
    )
    uvicorn.run(app, host="127.0.0.1", port=args.port, log_level="warning")


if __name__ == "__main__":
    main()

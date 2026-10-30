"""Real-model correction after replaying the observed broad-price citation shape."""

import argparse
import json
import os

from wasel_runtime.geography.settings import load_credentials_file

from core import ROOT
from server import App, Budget, Endpoint

MESSAGE = "Order for Synthetic Customer, +12025550123, 20$, 15kg, Beirut Hotel Dieu."


class BroadFirst(Endpoint):
    injected = 0
    max_injections = 1

    def generate(self, messages, **kwargs):
        result, usage = super().generate(messages, **kwargs)
        if kwargs.get("proposal") and self.injected < self.max_injections:
            self.injected += 1
            call = (result.get("tool_calls") or [])[0]
            body = json.loads(call["function"]["arguments"])
            changes = [c for c in body.get("changes", []) if c["field"] == "order_price"]
            if not changes:
                raise ValueError("First real proposal omitted price; cannot replay captured shape")
            changes[0]["evidence"] = [{"message_id": "m1", "excerpt": MESSAGE}]
            call["function"]["arguments"] = json.dumps(body)
        return result, usage


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--clarification", action="store_true")
    args = parser.parse_args()
    if not args.live:
        parser.error("Explicit --live and existing budget required")
    load_credentials_file(ROOT / "WASEL/.env")
    budget = Budget(ROOT / "scratch/intake-playground/usage.sqlite3")
    endpoint = BroadFirst(os.environ["OPENROUTER_API_KEY"], budget, True)
    endpoint.max_injections = 2 if args.clarification else 1
    endpoint.verify()
    app = App(endpoint, intake_only=True)
    session = app.new_session()
    result = app.turn(session, MESSAGE)
    if args.clarification:
        assert not result["review"]["summary"] and "order_price" in result["issues"]
        result = app.turn(session, "yes")
    print(
        "price_saved:",
        result["details"].get("order_price") == "20",
        "summary_shown:",
        bool(result["review"]["summary"]),
        "error:",
        bool(result["last_error"]),
        "feedback:",
        session.model_normalizations,
        "reserved:",
        budget.view()["reserved_usd"],
        flush=True,
    )
    assert (
        result["details"].get("order_price") == "20"
        and result["review"]["summary"]
        and not result["last_error"]
    )


if __name__ == "__main__":
    main()

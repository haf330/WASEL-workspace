"""Replay broad price evidence through the real host correction loop."""

import json

from server import App, Budget
from test_submission_host import MESSAGE, MerchantEndpoint


class BroadPriceEndpoint(MerchantEndpoint):
    def generate(self, messages, *, proposal, audit=False, **kwargs):
        result, usage = super().generate(messages, proposal=proposal, audit=audit, **kwargs)
        if proposal and not audit:
            call = result["tool_calls"][0]
            body = json.loads(call["function"]["arguments"])
            for change in body.get("changes", []):
                if change["field"] == "order_price":
                    instruction = messages[-1].get("content", "")
                    excerpt = (
                        "Price 12.30 USD" if "shortest exact price" in instruction else MESSAGE
                    )
                    change["evidence"] = [{"message_id": "m1", "excerpt": excerpt}]
            call["function"]["arguments"] = json.dumps(body)
        return result, usage


def test_broad_evidence_feedback_enables_cited_price_repair(tmp_path):
    endpoint = BroadPriceEndpoint(Budget(tmp_path / "budget.sqlite3"), ["pass"] * 8)
    app = App(endpoint, intake_only=True)
    session = app.new_session()
    endpoint.session = session
    state = app.turn(session, MESSAGE)
    assert state["details"].get("order_price") == "12.30"
    assert "order_price" not in state["issues"]
    assert session.model_calls_this_turn <= 6

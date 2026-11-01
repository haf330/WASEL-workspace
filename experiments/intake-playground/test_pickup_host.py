"""Playground pickup (S3-3) with a scripted model and the real simulator/coordinator."""

import json
from threading import Thread

import httpx
import pytest
from wasel_core.pickup.conversation import PickupConversation

from pickup import PlaygroundPickup, turn_cost
from server import App, Budget, Handler, ThreadingHTTPServer
from test_semantic_host import ScriptedEndpoint
from test_submission_host import setup as intake_setup
from workflow import synthetic_submission


def turn(action, cited=2, evidence=None, notes=(), reply="ok?"):
    return json.dumps(
        {
            "action": action,
            "cited_message": cited,
            "evidence": evidence,
            "notes": [{"kind": kind, "excerpt": excerpt} for kind, excerpt in notes],
            "language": "english",
            "reply": reply,
        }
    )


class ScriptedModel:
    def __init__(self, *outputs):
        self.outputs = list(outputs)
        self.calls = 0

    async def complete(self, messages, context):
        self.calls += 1
        context.record("model", reported_cost_usd="0.0002")
        return self.outputs.pop(0)


def factory(model):
    def create(coordinator, diagnostics):
        return PickupConversation(coordinator, model, diagnostics=diagnostics)

    return create


def pickup_app(tmp_path, *outputs):
    model = ScriptedModel(*outputs)
    synthetic = synthetic_submission(tmp_path / "run")
    app = App(
        ScriptedEndpoint(Budget(tmp_path / "budget.sqlite3"), []),
        synthetic=synthetic,
        pickup=PlaygroundPickup(synthetic, factory(model)),
    )
    return app, app.new_session(), model


def sent(app):
    return app.pickup.messaging.messages


def test_no_orders_holds_without_model_or_notice(tmp_path):
    app, session, model = pickup_app(tmp_path)
    app.pickup.start(session)
    view = app.view(session)["pickup"]
    assert view["shown"] and view["status"] == "closed"
    assert view["request"]["state"] == "held"
    assert view["request"]["hold_reason"] == "no_awaiting_orders"
    assert "no orders awaiting pickup" in view["transcript"][0]["text"]
    assert model.calls == 0 and sent(app) == []


def test_confirmed_intake_order_is_sent_once_with_note(tmp_path):
    app, session, flow = intake_setup(tmp_path)
    app.turn(session, "Yes")
    model = ScriptedModel(
        turn("add_notes", notes=[("extra_packages", "2 more boxes")], reply="Noted. Send?"),
        turn("confirm", cited=4, evidence="yes"),
    )
    app.pickup = PlaygroundPickup(app.synthetic, factory(model))
    [number] = app.pickup.awaiting()  # the order the merchant just confirmed in intake
    assert number in flow.submission_outcome.model_dump_json()
    app.pickup.start(session)
    view = app.view(session)["pickup"]
    assert view["status"] == "awaiting_confirmation" and number in view["transcript"][0]["text"]
    app.pickup.receive(session, "I have 2 more boxes")
    assert sent(app) == []
    app.pickup.receive(session, "yes send it")
    view = app.view(session)["pickup"]
    assert view["request"]["state"] == "sent" and view["request"]["orders"] == [number]
    assert view["request"]["confirmation"] == "yes send it"
    assert view["notes"] == [{"kind": "extra_packages", "text": "2 more boxes"}]
    [message] = sent(app)
    assert message.recipient.recipient_reference == "synthetic:fixture-branch-manager"
    assert number in message.text and "- extra packages: 2 more boxes" in message.text
    assert view["request"]["notice"] == message.text
    assert [t["action"] for t in view["turns"]] == ["add_notes", "confirm"]
    assert view["turns"][0]["reported_cost_usd"] == "0.0002"
    with pytest.raises(ValueError):
        app.pickup.receive(session, "yes again")
    assert len(sent(app)) == 1 and model.calls == 2


def test_cancel_sends_nothing(tmp_path):
    app, session, model = pickup_app(tmp_path, turn("cancel", evidence="no"))
    app.pickup.add_website_order()
    app.pickup.start(session)
    app.pickup.receive(session, "no, not now")
    view = app.view(session)["pickup"]
    assert view["status"] == "cancelled" and view["request"] is None
    assert sent(app) == []


def test_controls_and_repeat_requests(tmp_path):
    app, session, model = pickup_app(
        tmp_path, turn("confirm", evidence="yes"), turn("confirm", evidence="yes")
    )
    first = app.pickup.add_website_order()
    second = app.pickup.add_website_order()
    assert app.pickup.awaiting() == [first, second]
    app.pickup.mark_collected(first)
    assert app.pickup.awaiting() == [second]
    with pytest.raises(ValueError):
        app.pickup.mark_collected(first)
    app.pickup.start(session)
    app.pickup.receive(session, "yes")
    # P19: a new request still lists an order sent earlier while it awaits pickup.
    app.pickup.start(session)
    view = app.view(session)["pickup"]
    assert view["status"] == "awaiting_confirmation" and view["request"] is None
    app.pickup.receive(session, "yes")
    assert [m.text.count(second) for m in sent(app)] == [1, 1]
    assert all(first not in m.text for m in sent(app))


def test_unavailable_without_synthetic_submission_or_live_model(tmp_path):
    app = App(ScriptedEndpoint(Budget(tmp_path / "budget.sqlite3"), []))
    view = app.view(app.new_session())["pickup"]
    assert not view["available"] and "--synthetic-submission" in view["reason"]
    synthetic = synthetic_submission(tmp_path / "run")
    pickup = PlaygroundPickup(synthetic, None)
    assert "--live" in pickup.unavailable
    with pytest.raises(ValueError):
        pickup.start(App(ScriptedEndpoint(Budget(tmp_path / "b2.sqlite3"), [])).new_session())


def test_turn_cost_counts_unknown_costs():
    report = {
        "events": [
            {"kind": "model", "reported_cost_usd": "0.001"},
            {"kind": "model", "reported_cost_usd": None},
            {"kind": "failure"},
        ]
    }
    assert turn_cost(report) == {
        "model_calls": 2,
        "reported_cost_usd": "0.001",
        "unknown_cost_calls": 1,
    }


def test_http_routes_switch_chat_and_require_token(tmp_path):
    app, session, model = pickup_app(tmp_path, turn("confirm", evidence="ok"))
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.app = app
    thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
    thread.start()
    try:
        with httpx.Client(
            base_url=f"http://127.0.0.1:{server.server_port}", trust_env=False
        ) as client:
            headers = {"X-Wasel-Token": app.csrf}
            body = {"session_id": session.id}
            assert client.post("/api/pickup/start", json=body).status_code == 403
            state = client.post("/api/pickup/website-order", json=body, headers=headers).json()
            [number] = state["pickup"]["awaiting_orders"]
            state = client.post("/api/pickup/start", json=body, headers=headers).json()
            assert state["pickup"]["shown"] and number in state["pickup"]["transcript"][0]["text"]
            message = body | {"text": "ok"}
            assert (
                client.post("/api/pickup/message", json=message, headers=headers).status_code == 400
            )
            assert sent(app) == []
            message["synthetic"] = True
            state = client.post("/api/pickup/message", json=message, headers=headers).json()
            assert state["pickup"]["request"]["state"] == "sent"
            state = client.post("/api/pickup/leave", json=body, headers=headers).json()
            assert not state["pickup"]["shown"] and state["transcript"] == []
            assert client.post("/api/pickup/nope", json=body, headers=headers).status_code == 404
        assert len(sent(app)) == 1
    finally:
        server.shutdown()
        thread.join()
        server.server_close()

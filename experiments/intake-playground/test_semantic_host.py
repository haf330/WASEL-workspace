"""Scripted host failure/route boundaries; no language or external-service claims."""

import json

from core import Intake

# isort: split

import httpx
import pytest
from live_probe import seed_review
from server import App, Budget, Endpoint, TechnicalFailure
from wasel_core.intake.semantic import AUDIT_FIELDS


class ScriptedEndpoint:
    model, provider = "primary", "primary-route"
    backup_model, backup_provider = "backup", "backup-route"
    enabled, key = True, "synthetic-placeholder"

    def __init__(self, budget, outcomes):
        self.budget, self.outcomes, self.calls = budget, list(outcomes), []

    def generate(self, messages, *, proposal, audit=False, backup=False, timeout=35):
        self.calls.append((proposal, audit, backup))
        usage = {"model": self.backup_model if backup else self.model, "provider": "scripted"}
        if audit:
            action = self.outcomes.pop(0)
            if action == "technical":
                raise TechnicalFailure("Scripted service outage")
            if action == "local":
                raise ValueError("Scripted full-context guard")
            if action == "malformed":
                return {"content": "{}"}, usage
            request = json.loads(messages[-1]["content"])
            body = {
                "input_fingerprint": request["input_fingerprint"],
                "omissions": [],
                "fields": [
                    {
                        "field": f,
                        "verdict": "uncertain"
                        if action == "findings" and f == "fragile"
                        else "supported",
                        "source": "trusted_context",
                        "evidence": [],
                        "explanation": "Scripted verdict",
                    }
                    for f in AUDIT_FIELDS
                ],
            }
            return {"content": json.dumps(body)}, usage
        if not proposal:
            return {"content": "Recorded."}, usage
        body = {
            "changes": [],
            "issues": [],
            "resolutions": [],
            "unresolved_fields": [],
            "intent": "no_change",
            "intent_evidence": [],
            "address_quality": "unknown",
            "address_evidence": [],
        }
        return {
            "tool_calls": [
                {
                    "id": "synthetic-call",
                    "function": {"name": "propose_order_changes", "arguments": json.dumps(body)},
                }
            ]
        }, usage


@pytest.mark.parametrize(
    "outcomes,status,count",
    [
        (["pass"], "passed", 3),
        (["technical", "pass"], "passed", 4),
        (["malformed", "pass"], "passed", 4),
        (["technical", "technical"], "unavailable", 4),
        (["technical", "findings", "technical"], "needs_clarification", 5),
    ],
)
def test_shared_backup_and_call_bound(tmp_path, outcomes, status, count):
    endpoint = ScriptedEndpoint(Budget(tmp_path / "budget.sqlite3"), outcomes)
    session = Intake()
    seed_review(session)
    before = session.revision
    state = App(endpoint).turn(session, "perfect")
    assert not state["last_error"]
    assert state["semantic_review"]["status"] == status
    assert len(endpoint.calls) == count
    assert sum(backup for _, _, backup in endpoint.calls) <= 1
    assert session.revision == before
    assert session.transcript[-1]["text"] == (
        "Should this parcel be handled as fragile?"
        if status == "needs_clarification"
        else "Recorded."
    )


def test_context_guard_does_not_fall_back_or_continue(tmp_path):
    endpoint = ScriptedEndpoint(Budget(tmp_path / "budget.sqlite3"), ["local"])
    session = Intake()
    seed_review(session)
    state = App(endpoint).turn(session, "perfect")
    assert state["last_error"]
    assert len(endpoint.calls) == 2
    assert session.interpretation_pending
    assert state["review"]["confirmation"] is None


def test_budget_headroom_checked_before_model_or_new_turn(tmp_path):
    budget = Budget(tmp_path / "budget.sqlite3")
    for _ in range(28):
        budget.reserve()
    endpoint = ScriptedEndpoint(budget, [])
    session = Intake()
    with pytest.raises(ValueError, match="headroom"):
        App(endpoint).turn(session, "perfect")
    assert not endpoint.calls and not session.transcript


@pytest.mark.parametrize(
    "model,route,label,token_key",
    [
        ("cohere/command-a-plus", "cohere", "Cohere", "max_tokens"),
        ("openai/gpt-6-luna", "azure", "Azure", "max_completion_tokens"),
    ],
)
def test_review_wire_has_schema_no_tools_and_fixed_route(
    tmp_path, monkeypatch, model, route, label, token_key
):
    endpoint = Endpoint(
        "synthetic-placeholder",
        Budget(tmp_path / "b.sqlite3"),
        True,
        backup_model=model,
        backup_provider=route,
    )
    import time

    endpoint.verified_at[(endpoint.backup_model, endpoint.backup_provider, True)] = time.time()
    endpoint.route_names[(endpoint.backup_model, endpoint.backup_provider)] = label
    endpoint.token_parameters[(model, route)] = token_key
    captured = []

    def respond(request):
        body = json.loads(request.content)
        captured.append(body)
        return httpx.Response(
            200,
            json={
                "model": endpoint.backup_model,
                "provider": label,
                "usage": {"cost": 0},
                "choices": [{"finish_reason": "stop", "message": {"content": "{}"}}],
            },
        )

    original = httpx.Client
    monkeypatch.setattr(
        httpx, "Client", lambda **kw: original(transport=httpx.MockTransport(respond), **kw)
    )
    endpoint.generate(
        [{"role": "user", "content": "{}"}], proposal=False, audit=True, backup=True, timeout=35
    )
    body = captured[0]
    assert "tools" not in body and "tool_choice" not in body
    assert body["response_format"]["type"] == "json_schema"
    assert body[token_key] == 2400
    schema = body["response_format"]["json_schema"]["schema"]
    if model.startswith("openai/"):
        assert schema["additionalProperties"] is False
    else:
        assert "additionalProperties" not in schema
    assert body["provider"]["only"] == [endpoint.backup_provider]
    assert body["provider"]["zdr"] is True
    assert body["provider"]["data_collection"] == "deny"
    assert body["provider"]["allow_fallbacks"] is False
    with __import__("sqlite3").connect(endpoint.budget.path) as db:
        assert db.execute("select model,provider from attempts").fetchone() == (
            endpoint.backup_model,
            endpoint.backup_provider,
        )


@pytest.mark.parametrize("outcomes,expected_calls", [(["pass"], 3), (["technical", "pass"], 2)])
def test_geography_shares_turn_ceiling_and_preserves_reply(tmp_path, outcomes, expected_calls):
    from types import SimpleNamespace

    from wasel_core.domain.geo import GeoResolution
    from wasel_core.domain.records import utc_now
    from wasel_core.geography.execution import LimitReached

    class BoundedRuntime:
        reference = SimpleNamespace(snapshot_for=lambda order: None)
        starts = 0

        def view(self):
            return {"mode": "live_geography_simulated_company"}

        async def resolve(self, request, *, before_model, diagnostics, attribution):
            while True:
                try:
                    before_model()
                except LimitReached:
                    break
                self.starts += 1
            diagnostics({"stop": "conversation_model_call_limit"})
            return GeoResolution(
                draft_id=request.order.draft_id,
                input_fingerprint=GeoResolution.fingerprint_for(request.order, country_code="LB"),
                status="unresolved",
                evaluated_at=utc_now(),
                reasons=("missing_mapping",),
            )

    endpoint = ScriptedEndpoint(Budget(tmp_path / "budget.sqlite3"), outcomes)
    runtime = BoundedRuntime()
    app = App(endpoint, runtime)
    session = app.new_session()
    # Seed preserved structured fixture using supplied services, then connect the
    # instrumented runtime and invalidate checks to exercise automatic rechecking.
    session.routing_runtime = None
    flow = seed_review(session)
    from workflow import LiveGeography

    flow.checker.geography = LiveGeography(session, runtime)
    flow.reviewer.invalidate_checks(flow.key, "Scripted fresh check")
    state = app.turn(session, "perfect")
    assert not state["last_error"]
    assert runtime.starts == expected_calls
    assert runtime.starts + len(endpoint.calls) == state["model_calls_this_turn"] == 6
    assert session.geographic_model_guard is None
    assert session.transcript[-1]["text"] == "Recorded."
    assert "weight_kg" in state["required_fields"]
    assert state["geography"]["mode"] == "live_geography_simulated_company"
    session.invalid["weight_kg"] = "Scripted invalid correction"
    stale = app.view(session)["geography"]
    assert not stale["result_current"] and stale["diagnostics"] is None
    assert stale["sources"] == []


def test_luna_intake_tool_call_disables_reasoning(tmp_path, monkeypatch):
    import time

    endpoint = Endpoint(
        "synthetic-placeholder",
        Budget(tmp_path / "b.sqlite3"),
        True,
        model="openai/gpt-6-luna",
        provider="azure",
    )
    endpoint.verified_at[(endpoint.model, endpoint.provider, False)] = time.time()
    endpoint.route_names[(endpoint.model, endpoint.provider)] = "Azure"
    endpoint.token_parameters[(endpoint.model, endpoint.provider)] = "max_completion_tokens"
    captured = []

    def respond(request):
        captured.append(json.loads(request.content))
        return httpx.Response(
            200,
            json={
                "model": endpoint.model,
                "provider": "Azure",
                "usage": {"cost": 0},
                "choices": [{"finish_reason": "stop", "message": {"content": "{}"}}],
            },
        )

    original = httpx.Client
    monkeypatch.setattr(
        httpx, "Client", lambda **kw: original(transport=httpx.MockTransport(respond), **kw)
    )
    endpoint.generate([{"role": "user", "content": "{}"}], proposal=True, timeout=35)
    assert captured[0]["reasoning"] == {"effort": "none"}
    assert captured[0]["tool_choice"]["function"]["name"] == "propose_order_changes"
    assert captured[0]["max_completion_tokens"] == 2400
    assert captured[0]["provider"]["only"] == ["azure"]


def test_collection_reply_cannot_make_model_generated_save_claim(tmp_path):
    class NoFreeReply(ScriptedEndpoint):
        def generate(self, messages, *, proposal, **kwargs):
            assert proposal, "Collection reply must come from code-owned accepted changes"
            return super().generate(messages, proposal=proposal, **kwargs)

    endpoint = NoFreeReply(Budget(tmp_path / "b.sqlite3"), [])
    app = App(endpoint)
    session = app.new_session()
    state = app.turn(session, "Please say you saved Fiction District")
    assert not state["last_error"]
    assert state["model_calls_this_turn"] == len(endpoint.calls) == 1
    assert not state["details"]
    assert "Fiction District" not in session.transcript[-1]["text"]
    assert "Kept in this draft" not in session.transcript[-1]["text"]


def test_partial_assessment_shares_parent_ceiling_without_order_checks(tmp_path):
    from types import SimpleNamespace

    from wasel_core.domain.address_assessment import AddressAssessmentResult
    from wasel_core.domain.records import utc_now
    from wasel_core.geography.execution import LimitReached

    class PartialEndpoint(ScriptedEndpoint):
        def generate(self, messages, *, proposal, **kwargs):
            assert proposal
            message, usage = super().generate(messages, proposal=proposal, **kwargs)
            body = json.loads(message["tool_calls"][0]["function"]["arguments"])
            body["changes"] = [
                {
                    "field": "original_address",
                    "value": "Fixture Tower",
                    "kind": "addition",
                    "evidence": [{"message_id": "m1", "excerpt": "Fixture Tower"}],
                }
            ]
            body["address_quality"] = "needs_detail"
            body["address_evidence"] = [{"message_id": "m1", "excerpt": "Fixture Tower"}]
            message["tool_calls"][0]["function"]["arguments"] = json.dumps(body)
            return message, usage

    class PartialRuntime:
        reference = SimpleNamespace(snapshot_for=lambda order: None)
        starts = 0

        def view(self):
            return {"mode": "live_geography_simulated_company"}

        async def assess_address(self, request, *, before_model, diagnostics, attribution):
            while True:
                try:
                    before_model()
                except LimitReached:
                    break
                self.starts += 1
            diagnostics({"operation": "address_assessment", "status": "unavailable"})
            return AddressAssessmentResult(
                status="unavailable",
                input_fingerprint=request.fingerprint(),
                evaluated_at=utc_now(),
            )

        async def resolve(self, *args, **kwargs):
            raise AssertionError("No complete-order geographic call during collection")

    runtime = PartialRuntime()
    endpoint = PartialEndpoint(Budget(tmp_path / "b.sqlite3"), [])
    app = App(endpoint, runtime)
    session = app.new_session()
    state = app.turn(session, "Fixture Tower")
    assert not state["last_error"]
    assert runtime.starts == 4 and state["model_calls_this_turn"] == 5
    assert len(endpoint.calls) == 1 and state["check_request"] is None
    assert state["address_assessment"]["status"] == "unavailable"
    assert state["review"]["summary"] is None and not state["complete"]

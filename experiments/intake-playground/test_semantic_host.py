"""Scripted host failure/route boundaries; no language or external-service claims."""

import json

from core import Intake

# isort: split

import httpx
import pytest
from live_probe import seed_review
from server import GEOGRAPHIC_CALLS_PER_TURN, App, Budget, Endpoint, TechnicalFailure
from wasel_core.intake.semantic import AUDIT_FIELDS


class ScriptedEndpoint:
    model, provider = "primary", "primary-route"
    backup_model, backup_provider = "backup", "backup-route"
    enabled, key = True, "synthetic-placeholder"

    def __init__(self, budget, outcomes):
        self.budget, self.outcomes, self.calls = budget, list(outcomes), []

    def generate(self, messages, *, proposal, audit=False, backup=False, timeout=35, lookup=False):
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
            request = request.get("request", request)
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
        (["technical", "findings", "technical"], "needs_clarification", 6),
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
    assert session.transcript[-1]["text"] == "Recorded."


def test_context_guard_does_not_fall_back_or_continue(tmp_path):
    endpoint = ScriptedEndpoint(Budget(tmp_path / "budget.sqlite3"), ["local"])
    session = Intake()
    seed_review(session)
    state = App(endpoint).turn(session, "perfect")
    assert state["last_error"]
    assert len(endpoint.calls) == 2
    assert session.interpretation_pending
    assert state["review"]["confirmation"] is None


def test_usage_has_no_spending_limit_and_reserves_in_the_application_ledger(tmp_path):
    """CR12: the USD 2 playground budget is gone; every call is recorded and reserved."""
    from decimal import Decimal

    from wasel_runtime.geography.usage import UsageLedger

    UsageLedger.initialize(tmp_path / "ledger.sqlite3", None)
    ledger = UsageLedger(tmp_path / "ledger.sqlite3", None)
    usage = Budget(tmp_path / "budget.sqlite3", ledger)
    for _ in range(40):  # well past the old USD 2 ceiling at USD 0.06 each
        attempt = usage.reserve()
    usage.finish(attempt, {"usage": {"cost": 0.001}})
    view = usage.view()
    assert view["limit_usd"] == "none" and view["calls"] == 40
    assert view["reported_usd"] == "0.001" and view["unknown_cost_calls"] == 39
    assert ledger.reserved_usd == Decimal("2.40")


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


@pytest.mark.parametrize("outcomes", [["pass"], ["technical", "pass"]])
def test_geography_has_own_turn_allowance_and_preserves_reply(tmp_path, outcomes):
    from types import SimpleNamespace

    from wasel_core.domain.geo import GeoResolution
    from wasel_core.domain.records import utc_now
    from wasel_core.geography.execution import LimitReached

    class BoundedRuntime:
        reference = SimpleNamespace(snapshot_for=lambda order: None)
        starts = 0

        def view(self):
            return {"mode": "live_geography_simulated_company"}

        async def resolve_with_context(self, request, *, before_model, diagnostics, attribution):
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
            ), request.company_geography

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
    # Geography is bounded separately; the merchant turn keeps all six of its calls.
    assert runtime.starts == GEOGRAPHIC_CALLS_PER_TURN
    assert len(endpoint.calls) == state["model_calls_this_turn"] <= 6
    assert session.geographic_model_guard is None
    assert session.transcript[-1]["text"] == "Recorded."
    assert "weight_kg" not in state["required_fields"]
    assert state["geography"]["mode"] == "live_geography_simulated_company"
    session.invalid["weight_kg"] = "Scripted invalid correction"
    stale = app.view(session)["geography"]
    assert not stale["result_current"] and stale["diagnostics"] is None
    assert stale["sources"] == []


@pytest.mark.parametrize("mode", ["proposal", "offer_lookup", "force_lookup"])
def test_luna_intake_tool_call_disables_reasoning(tmp_path, monkeypatch, mode):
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
    endpoint.generate(
        [{"role": "user", "content": "{}"}],
        proposal=True,
        timeout=35,
        lookup=mode == "offer_lookup",
        force_lookup=mode == "force_lookup",
    )
    assert captured[0]["reasoning"] == {"effort": "none"}
    names = [tool["function"]["name"] for tool in captured[0]["tools"]]
    if mode == "offer_lookup":
        assert captured[0]["tool_choice"] == "required"
        assert names == ["propose_order_changes", "lookup_address"]
    else:
        expected = "lookup_address" if mode == "force_lookup" else "propose_order_changes"
        assert captured[0]["tool_choice"]["function"]["name"] == expected
        assert names == [expected]
    assert captured[0]["max_completion_tokens"] == 2400
    assert captured[0]["provider"]["only"] == ["azure"]


def test_collection_reply_is_model_written_from_actual_validated_state(tmp_path):
    class ContextualReply(ScriptedEndpoint):
        def generate(self, messages, *, proposal, **kwargs):
            if not proposal:
                actual = json.loads(messages[-1]["content"])["request"]
                assert actual["saved_changes"] == {}
                assert not actual["state"]["details"]
                return {"content": "I can answer your question without changing the order."}, {}
            return super().generate(messages, proposal=proposal, **kwargs)

    endpoint = ContextualReply(Budget(tmp_path / "b.sqlite3"), [])
    app = App(endpoint)
    session = app.new_session()
    state = app.turn(session, "Please explain this")
    assert not state["last_error"] and not state["details"]
    assert (
        session.transcript[-1]["text"] == "I can answer your question without changing the order."
    )
    assert state["model_calls_this_turn"] == 2


def test_model_can_lookup_before_proposal_and_answer_without_saving_question(tmp_path):
    from types import SimpleNamespace

    from wasel_core.domain.geographic_evidence import GeoEvidenceResult
    from wasel_core.domain.records import utc_now

    class ToolEndpoint(ScriptedEndpoint):
        proposed = 0

        def generate(self, messages, *, proposal, lookup=False, **kwargs):
            if not proposal:
                assert any(
                    "Fixture Tower on Test Street" in (m.get("content") or "") for m in messages
                )
                return {
                    "content": "Maps places Fixture Tower on Test Street. Is that the place you mean?"
                }, {}
            self.proposed += 1
            if self.proposed == 1:
                assert lookup
                return {
                    "tool_calls": [
                        {
                            "id": "lookup",
                            "function": {
                                "name": "lookup_address",
                                "arguments": json.dumps(
                                    {
                                        "query": "Fixture Tower Test City",
                                        "map_link": "",
                                        "evidence": [
                                            {
                                                "message_id": "m1",
                                                "excerpt": "Where is Fixture Tower?",
                                            }
                                        ],
                                    }
                                ),
                            },
                        }
                    ]
                }, {}
            return super().generate(messages, proposal=proposal, lookup=lookup, **kwargs)

    class ReadOnlyRuntime:
        reference = SimpleNamespace(snapshot_for=lambda order: None)
        calls = 0

        def view(self):
            return {"mode": "live_geography_simulated_company"}

        async def lookup_evidence(self, request, **callbacks):
            self.calls += 1
            assert request.country_context == "LB"
            return GeoEvidenceResult(
                provider="synthetic",
                input_fingerprint=request.fingerprint(),
                retrieved_at=utc_now(),
                status="completed",
                findings=(
                    {
                        "reference": "test:place",
                        "label": "Fixture Tower on Test Street",
                        "country_code": "LB",
                        "map_link": "https://maps.google.com/?cid=123",
                    },
                ),
            )

        async def resolve(self, *args, **kwargs):
            raise AssertionError("A question cannot run complete-order routing")

    runtime = ReadOnlyRuntime()
    app = App(ToolEndpoint(Budget(tmp_path / "b.sqlite3"), []), runtime)
    session = app.new_session()
    state = app.turn(session, "Where is Fixture Tower?")
    assert not state["last_error"] and runtime.calls == 1
    assert state["model_calls_this_turn"] == 3 and not state["details"]
    assert state["review"]["summary"] is None and not state["complete"]
    assert state["place_presentation"] == "places-m1-1"
    assert state["address_lookups"][0]["required_handoff"] is False
    assert session.transcript[-1]["text"].startswith("Maps places Fixture Tower")


def test_planning_loop_caps_read_only_lookups_without_mutating_order(tmp_path):
    from types import SimpleNamespace

    from wasel_core.domain.geographic_evidence import GeoEvidenceResult
    from wasel_core.domain.records import utc_now

    class RepeatingEndpoint(ScriptedEndpoint):
        def generate(self, messages, *, proposal, **kwargs):
            self.calls.append((proposal, False, False))
            return {
                "tool_calls": [
                    {
                        "id": str(len(self.calls)),
                        "function": {
                            "name": "lookup_address",
                            "arguments": json.dumps(
                                {
                                    "query": "Fixture Tower",
                                    "map_link": "",
                                    "evidence": [{"message_id": "m1", "excerpt": "Fixture Tower"}],
                                }
                            ),
                        },
                    }
                ]
            }, {}

    class Runtime:
        reference = SimpleNamespace(snapshot_for=lambda order: None)
        calls = 0

        def view(self):
            return {"mode": "live_geography_simulated_company"}

        async def lookup_evidence(self, request, **kwargs):
            self.calls += 1
            return GeoEvidenceResult(
                provider="synthetic",
                input_fingerprint=request.fingerprint(),
                retrieved_at=utc_now(),
                status="completed",
            )

    runtime = Runtime()
    app = App(RepeatingEndpoint(Budget(tmp_path / "b.sqlite3"), []), runtime)
    state = app.turn(app.new_session(), "Fixture Tower")
    assert "out-of-budget" in state["last_error"]
    assert runtime.calls == 2 and state["model_calls_this_turn"] == 3
    assert not state["details"] and not state["complete"]


@pytest.mark.parametrize("mode", ["invented_source", "wrong_binding", "wrong_country"])
def test_invalid_lookup_context_never_presents_or_selects_a_candidate(tmp_path, mode):
    from types import SimpleNamespace

    from wasel_core.domain.geographic_evidence import GeoEvidenceResult
    from wasel_core.domain.records import utc_now

    class EndpointWithLookup(ScriptedEndpoint):
        def generate(self, messages, *, proposal, **kwargs):
            return {
                "tool_calls": [
                    {
                        "id": "lookup",
                        "function": {
                            "name": "lookup_address",
                            "arguments": json.dumps(
                                {
                                    "query": "Fixture Tower",
                                    "map_link": "",
                                    "evidence": [
                                        {
                                            "message_id": "invented"
                                            if mode == "invented_source"
                                            else "m1",
                                            "excerpt": "Fixture Tower",
                                        }
                                    ],
                                }
                            ),
                        },
                    }
                ]
            }, {}

    class Runtime:
        reference = SimpleNamespace(snapshot_for=lambda order: None)
        calls = 0

        def view(self):
            return {"mode": "live_geography_simulated_company"}

        async def lookup_evidence(self, request, **kwargs):
            self.calls += 1
            return GeoEvidenceResult(
                provider="synthetic",
                input_fingerprint="a" * 64 if mode == "wrong_binding" else request.fingerprint(),
                retrieved_at=utc_now(),
                status="completed",
                findings=(
                    {
                        "reference": "test:place",
                        "label": "Fixture Tower",
                        "country_code": "FR" if mode == "wrong_country" else "LB",
                    },
                ),
            )

    runtime = Runtime()
    app = App(EndpointWithLookup(Budget(tmp_path / "b.sqlite3"), []), runtime)
    state = app.turn(app.new_session(), "Fixture Tower")
    assert state["last_error"] and not state["presented_places"]
    assert not state["selected_place"] and not state["details"]
    assert runtime.calls == (0 if mode == "invented_source" else 1)


def test_source_invalid_proposal_gets_one_local_correction_before_actual_apply(tmp_path):
    class CorrectingEndpoint(ScriptedEndpoint):
        attempts = 0
        session = None

        def generate(self, messages, *, proposal, **kwargs):
            if not proposal:
                result = json.loads(messages[-1]["content"])["request"]
                assert result["saved_changes"]["order_price"] == "18.4500"
                return {"content": "Price retained with its original precision."}, {}
            self.attempts += 1
            assert not self.session.details, "Validation previews must not mutate the real order"
            if self.attempts == 2:
                assert "validation_error" in messages[-1]["content"]
            value = "999" if self.attempts == 1 else "18.4500"
            message, usage = super().generate(messages, proposal=proposal, **kwargs)
            body = json.loads(message["tool_calls"][0]["function"]["arguments"])
            body["changes"] = [
                {
                    "field": "order_price",
                    "value": value,
                    "kind": "addition",
                    "evidence": [{"message_id": "m1", "excerpt": "18.4500"}],
                }
            ]
            message["tool_calls"][0]["function"]["arguments"] = json.dumps(body)
            return message, usage

    endpoint = CorrectingEndpoint(Budget(tmp_path / "b.sqlite3"), [])
    app = App(endpoint)
    session = app.new_session()
    endpoint.session = session
    state = app.turn(session, "18.4500")
    assert not state["last_error"] and state["details"]["order_price"] == "18.4500"
    assert state["model_calls_this_turn"] == 3 and len(session.trace) == 1


def test_audit_shared_context_round_trips_every_source_and_history_entry():
    from server import shared_context

    source = {"text": "Original source wording " * 30, "$shared_context": "literal source key"}
    request = {
        "conversation": [source],
        "history": [{"source": source}, {"source": source}],
        "input_fingerprint": "original-binding",
    }
    wire = shared_context(request)
    marker, table = wire["reference_key"], wire["shared_values"]

    def expand(value):
        if isinstance(value, dict):
            if set(value) == {marker}:
                return expand(table[value[marker]])
            return {key: expand(item) for key, item in value.items()}
        if isinstance(value, list):
            return [expand(item) for item in value]
        return value

    assert expand(wire["request"]) == request
    assert len(json.dumps(wire)) < len(json.dumps(request))


def test_conversational_projection_keeps_current_holds_and_evidence_without_audit_copies():
    from server import conversational_state

    evidence = {"field": "order_price", "verdict": "uncertain", "evidence": ["original source"]}
    old = {"report": {"fields": [evidence]}}
    latest = {"report": {"fields": [{"field": "fragile", "verdict": "supported"}]}}
    state = {
        "details": {"order_price": "12.30"},
        "evidence": {"order_price": ["source"]},
        "canonical_order": {"derived": True},
        "check_request": {"derived": True},
        "semantic_review": {
            "status": "needs_clarification",
            "outstanding_fields": ["order_price"],
            "attempts": [old, latest],
        },
    }
    projected = conversational_state(state)
    assert projected["details"] == state["details"]
    assert projected["evidence"] == state["evidence"]
    assert projected["semantic_review"]["outstanding_evidence"] == [evidence]
    assert projected["semantic_review"]["latest_attempt"] == latest
    assert state["semantic_review"]["attempts"] == [old, latest]
    assert "canonical_order" not in projected and "check_request" not in projected


@pytest.mark.parametrize("lookup_status", ["completed", "temporarily_unavailable"])
def test_needs_detail_proposal_cannot_skip_search_with_available_place_clues(
    tmp_path, lookup_status
):
    """Replay the captured no-search decision; source data contains no order identity."""
    from types import SimpleNamespace

    from wasel_core.domain.geographic_evidence import GeoEvidenceResult
    from wasel_core.domain.records import utc_now

    class SkippingEndpoint(ScriptedEndpoint):
        forced = 0

        def generate(self, messages, *, proposal, force_lookup=False, **kwargs):
            if force_lookup:
                self.forced += 1
                return {
                    "tool_calls": [
                        {
                            "id": "required-search",
                            "function": {
                                "name": "lookup_address",
                                "arguments": json.dumps(
                                    {
                                        "query": "geffinor Beirut",
                                        "map_link": "",
                                        "evidence": [
                                            {"message_id": "m1", "excerpt": "geffinor"},
                                            {"message_id": "m1", "excerpt": "beirut"},
                                        ],
                                    }
                                ),
                            },
                        }
                    ]
                }, {}
            if not proposal:
                return {"content": "Here is the place evidence; is that your destination?"}, {}
            message, usage = super().generate(messages, proposal=proposal, **kwargs)
            body = json.loads(message["tool_calls"][0]["function"]["arguments"])
            body.update(
                address_quality="needs_detail",
                address_evidence=[
                    {"message_id": "m1", "excerpt": "geffinor ba3ref enno bi beirut"}
                ],
            )
            # Same decision shape as the captured export: propose, ask, no lookup.
            message["tool_calls"][0]["function"]["arguments"] = json.dumps(body)
            return message, usage

    class Runtime:
        reference = SimpleNamespace(snapshot_for=lambda order: None)
        calls = 0

        def view(self):
            return {"mode": "live_geography_simulated_company"}

        async def lookup_evidence(self, request, **kwargs):
            self.calls += 1
            assert request.query == "geffinor Beirut"
            return GeoEvidenceResult(
                provider="synthetic",
                input_fingerprint=request.fingerprint(),
                retrieved_at=utc_now(),
                status=lookup_status,
                reason="synthetic evidence outage" if lookup_status != "completed" else None,
            )

    endpoint = SkippingEndpoint(Budget(tmp_path / "b.sqlite3"), [])
    runtime = Runtime()
    app = App(endpoint, runtime)
    session = app.new_session()
    state = app.turn(session, "wel geffinor ba3ref enno bi beirut")
    assert not state["last_error"]
    assert runtime.calls == endpoint.forced == 1, "Place clues must be searched before asking again"
    assert state["model_calls_this_turn"] == 4
    assert state["address_lookups"][0]["required_handoff"] is True
    assert not state["selected_place"] and not state["complete"]
    repeated = app.turn(session, "huwwe l mabna")
    assert not repeated["last_error"]
    assert runtime.calls == endpoint.forced == 1, (
        "Unchanged locating context must not force another search"
    )
    assert repeated["model_calls_this_turn"] == 2


def test_search_context_changes_only_with_locating_clues_or_country():
    from copy import deepcopy

    from server import locating_fingerprint

    state = {
        "details": {"original_address": "Fixture Tower"},
        "address_observations": [],
        "defaults": {"delivery_country": "LB"},
    }
    changed = deepcopy(state)
    changed["details"].update(customer_phone="+9613000000", weight_kg="15")
    assert locating_fingerprint(changed) == locating_fingerprint(state)
    changed["address_observations"].append({"message_id": "locality", "excerpt": "Test City"})
    assert locating_fingerprint(changed) != locating_fingerprint(state)
    duplicate = deepcopy(changed)
    duplicate["address_observations"].append({"message_id": "repeat", "excerpt": "Test City"})
    assert locating_fingerprint(duplicate) == locating_fingerprint(changed)
    country = deepcopy(state)
    country["defaults"]["delivery_country"] = "FR"
    assert locating_fingerprint(country) != locating_fingerprint(state)


@pytest.mark.parametrize("mode", ["ignored_required_lookup", "planning_exhausted"])
def test_required_search_cannot_be_bypassed_or_expand_the_planning_limit(tmp_path, mode):
    from types import SimpleNamespace

    class Runtime:
        reference = SimpleNamespace(snapshot_for=lambda order: None)

        def view(self):
            return {"mode": "live_geography_simulated_company"}

        async def lookup_evidence(self, request, **kwargs):
            raise AssertionError("No valid lookup action was returned")

    class EndpointWithBadPlan(ScriptedEndpoint):
        attempts = 0

        def generate(self, messages, *, force_lookup=False, **kwargs):
            self.attempts += 1
            message, usage = super().generate(messages, **kwargs)
            function = message["tool_calls"][0]["function"]
            if mode == "planning_exhausted" and self.attempts == 1:
                function["arguments"] = "{"
            else:
                body = json.loads(function["arguments"])
                body.update(
                    address_quality="needs_detail",
                    address_evidence=[{"message_id": "m1", "excerpt": "Fixture Tower"}],
                )
                function["arguments"] = json.dumps(body)
            return message, usage

    app = App(EndpointWithBadPlan(Budget(tmp_path / "b.sqlite3"), []), Runtime())
    state = app.turn(app.new_session(), "Fixture Tower")
    expected = (
        "Required geographic lookup" if mode == "ignored_required_lookup" else "planning limit"
    )
    assert expected in state["last_error"]
    assert state["model_calls_this_turn"] == 2 and not state["details"]
    assert not state["complete"] and not state["selected_place"]


def test_cancel_does_not_search_unresolved_address(tmp_path):
    from types import SimpleNamespace

    from wasel_core.intake.state import Proposal
    from workflow import conversation

    class Runtime:
        reference = SimpleNamespace(snapshot_for=lambda order: None)

        def view(self):
            return {"mode": "live_geography_simulated_company"}

        async def lookup_evidence(self, request, **kwargs):
            raise AssertionError("Cancellation must not dispatch geographic work")

    class CancellingEndpoint(ScriptedEndpoint):
        def generate(self, messages, *, proposal, **kwargs):
            message, usage = super().generate(messages, proposal=proposal, **kwargs)
            if proposal:
                function = message["tool_calls"][0]["function"]
                body = json.loads(function["arguments"])
                body.update(
                    intent="cancel", intent_evidence=[{"message_id": "m2", "excerpt": "Cancel"}]
                )
                function["arguments"] = json.dumps(body)
            return message, usage

    app = App(CancellingEndpoint(Budget(tmp_path / "b.sqlite3"), []), Runtime())
    session = app.new_session()
    conversation(session).begin_turn("m1", "Fixture Tower")
    evidence = [{"message_id": "m1", "excerpt": "Fixture Tower"}]
    session.apply(
        Proposal.model_validate(
            {
                "changes": [
                    {
                        "field": "original_address",
                        "value": "Fixture Tower",
                        "kind": "addition",
                        "evidence": evidence,
                    }
                ],
                "address_quality": "needs_detail",
                "address_evidence": evidence,
            }
        )
    )
    state = app.turn(session, "Cancel")
    assert not state["last_error"] and state["cancelled"]
    assert not state["address_lookups"] and state["model_calls_this_turn"] == 2

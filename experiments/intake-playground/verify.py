"""Offline harness checks using existing app fixtures, not authored merchant conversations.

No network calls, no extractor accuracy claims, no new conversational dataset.
"""

import gc
import json
import tempfile
from pathlib import Path

from core import FIELDS, ROOT, TOOL, Intake, Proposal
from server import App, Budget, Endpoint

checks = 0


def check(condition):
    global checks
    assert condition
    checks += 1


fixture = json.loads((ROOT / "WASEL/examples/order-checking/request.json").read_text())
# Structured fixture update for the now-required deployment field, not a new
# merchant conversation or a claimed company threshold.
fixture["order"]["weight_kg"] = "1"
source = json.dumps(fixture["order"], ensure_ascii=False)


def session():
    current = Intake()
    current.transcript.append({"id": "fixture-record", "role": "merchant", "text": source})
    return current


def proposal(**overrides):
    evidence = [{"message_id": "fixture-record", "excerpt": source}]
    body = {
        "changes": [],
        "issues": [],
        "unresolved_fields": [],
        "resolutions": [],
        "intent": "finished",
        "intent_evidence": evidence,
        "address_quality": "adequate",
        "address_evidence": evidence,
    }
    return Proposal.model_validate(body | overrides)


def change(field, value, kind="addition"):
    return {
        "field": field,
        "value": value,
        "kind": kind,
        "evidence": [{"message_id": "fixture-record", "excerpt": source}],
    }


def evidenced_price(current, value):
    """A structured fixture correction with its actual cited value."""
    text = json.dumps(fixture["order"] | {"order_price": value}, ensure_ascii=False)
    message_id = f"price-record-{len(current.transcript)}"
    current.transcript.append({"id": message_id, "role": "merchant", "text": text})
    result = change("order_price", value, "correction")
    result["evidence"] = [{"message_id": message_id, "excerpt": text}]
    return result


s = session()
check(s.snapshot()["status"] == "collecting")
changes = [change(k, v) for k, v in fixture["order"].items() if k in FIELDS and v is not None]
s.apply(proposal(changes=changes))
check(s.snapshot()["status"] == "ready_for_checking")
check(s.check_request is not None)
check(s.snapshot()["canonical_order"]["merchant_id"] == "playground-merchant")
check(s.snapshot()["canonical_order"]["currency"] == "USD")
check(s.check_request.account_context.defaults.phone_region == "LB")
first_fingerprint = s.check_request.fingerprint()
s.snapshot()
check(s.check_request.fingerprint() == first_fingerprint)
s.interpretation_pending = True
check(s.snapshot()["status"] == "needs_details")
s.apply(proposal(intent="no_change"))
check(s.snapshot()["status"] == "ready_for_checking")
# The server marks interpretation pending before every turn. That temporary gate
# must not make an acknowledgement look like an order edit.
check(s.check_request.fingerprint() == first_fingerprint)
before = s.snapshot()
trace_count = len(s.trace)
s.interpretation_pending = True
s.apply(proposal(intent="no_change", address_quality="unknown", address_evidence=[]))
after = s.snapshot()
check(after["revision"] == before["revision"])
check(after["canonical_order"] == before["canonical_order"])
check(after["check_request"] == before["check_request"])
check(len(s.trace) == trace_count + 1)
# Reasserting an unchanged value from a new source must not churn provenance.
s.transcript.append({"id": "repeat-record", "role": "merchant", "text": source})
repeat = change("customer_name", s.details["customer_name"])
repeat["evidence"][0]["message_id"] = "repeat-record"
s.apply(proposal(changes=[repeat], intent="no_change"))
check(s.snapshot()["check_request"] == before["check_request"])
s.transcript.pop()
# A mixed acknowledgement/correction still changes the order and binding.
s.apply(proposal(changes=[change("parcel_count", 7, "correction")], intent="no_change"))
check(s.revision == before["revision"] + 1)
check(s.check_request.fingerprint() != first_fingerprint)
check(s.details["parcel_count"] == 7)
# Workflow changes must also advance the revision, even without detail changes.
revision_before_intent = s.revision
check("$defs" not in json.dumps(TOOL) and "$ref" not in json.dumps(TOOL))
s.apply(proposal(intent="unclear"))
check(s.revision == revision_before_intent + 1)
check(s.snapshot()["status"] == "needs_details")
s.apply(proposal(intent="no_change"))
check(s.snapshot()["status"] == "needs_details")
s.apply(proposal(intent="finished"))
check(s.snapshot()["status"] == "ready_for_checking")
old_phone = s.details["customer_phone"]
s.apply(proposal(changes=[change("customer_phone", "123", "correction")], intent="no_change"))
check(s.details["customer_phone"] == old_phone)
check(s.snapshot()["status"] == "needs_details")
check("customer_phone" in s.snapshot()["issues"])
s.apply(proposal(changes=[change("customer_phone", old_phone, "correction")], intent="no_change"))
check(s.snapshot()["status"] == "ready_for_checking")
s.apply(
    proposal(
        changes=[
            change("order_price", "-1", "correction"),
            change("parcel_count", 3, "correction"),
        ],
        intent="no_change",
    )
)
check(s.details["parcel_count"] == 3)
check("order_price" in s.invalid)
s.apply(proposal(changes=[evidenced_price(s, "0")], intent="no_change"))
check(s.snapshot()["status"] == "ready_for_checking")
s.apply(proposal(changes=[evidenced_price(s, "1.234500")], intent="no_change"))
check(s.snapshot()["canonical_order"]["order_price"] == "1.234500")
latest_evidence = [{"message_id": s.transcript[-1]["id"], "excerpt": s.transcript[-1]["text"]}]
revision = s.revision
old_name = s.details["customer_name"]
bad = change("customer_name", "ignored")
bad["evidence"][0]["message_id"] = "foreign"
result = s.apply(proposal(changes=[bad], intent="no_change"))
check(bool(result["rejected"]) and s.details["customer_name"] == old_name)
check("customer_name" in s.invalid)
check(s.revision > revision and s.check_request is None)
s.apply(proposal(changes=[change("customer_name", old_name, "correction")], intent="no_change"))
check(s.snapshot()["status"] == "ready_for_checking")
s.apply(proposal(changes=[change("merchant_id", "foreign", "correction")], intent="no_change"))
check("merchant_id" not in s.details)
check(bool(s.trace[-1]["result"]["rejected"]))
s.apply(proposal(intent="continue", intent_evidence=latest_evidence))
check(not s.complete and s.snapshot()["status"] == "collecting")
s.apply(proposal(intent="finished", intent_evidence=latest_evidence))
check(s.snapshot()["status"] == "ready_for_checking")
s.apply(proposal(address_quality="needs_detail", intent="no_change"))
check(s.snapshot()["status"] == "needs_details")
s.apply(proposal(address_quality="no_more_detail", intent="no_change"))
check(s.address_quality == "needs_detail")
s.address_challenged = True
s.apply(proposal(address_quality="no_more_detail", intent="no_change"))
check(s.snapshot()["status"] == "ready_for_checking")
check(s.snapshot()["address_review"])
with tempfile.TemporaryDirectory() as tmp:
    budget = Budget(Path(tmp) / "usage.sqlite3")
    app = App(Endpoint("", budget, False))
    normal = app.simulate_check(s, "normal")
    check(normal["matches_request"] and not normal["blocks_submission"])
    blocked = app.simulate_check(s, "blocking")
    check(blocked["blocks_submission"])
    check(normal["needs_operations_review"])
    settlement = Budget(Path(tmp) / "settlement.sqlite3")
    attempt = settlement.reserve()
    settlement.finish(attempt, {"usage": {"cost": "0.001"}})
    check(settlement.view()["reserved_usd"] == "0.001")
    check(Budget(Path(tmp) / "settlement.sqlite3").view()["reserved_usd"] == "0.001")
    try:
        settlement.finish(attempt, {"usage": {"cost": "0.001"}})
    except ValueError:
        pass
    else:
        raise AssertionError("Duplicate settlement changed budget")
    check(settlement.view()["reported_usd"] == "0.001")
    for _ in range(33):
        budget.reserve()
    try:
        budget.reserve()
    except ValueError:
        pass
    else:
        raise AssertionError("Budget limit exceeded")
    check(budget.view()["calls"] == 33)
    check(Budget(Path(tmp) / "usage.sqlite3").view()["reserved_usd"] == "1.98")
    check("transcript" not in Path(tmp, "usage.sqlite3").read_bytes().decode(errors="ignore"))
    # Release unreachable sqlite connection cycles before Windows fixture cleanup.
    gc.collect()
s.apply(proposal(intent="cancel", intent_evidence=latest_evidence))
check(s.snapshot()["status"] == "cancelled")
try:
    s.apply(proposal())
except ValueError:
    pass
else:
    raise AssertionError("Cancelled entry changed")
check(s.export()["acceptance_claim"] is False)
print(
    f"{checks} offline checks passed; existing structured fixture replay only; no network/model calls."
)

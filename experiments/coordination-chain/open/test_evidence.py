"""Evidence lifetime checks; models are scripted, not semantic accuracy tests."""

import asyncio
from types import SimpleNamespace

import open_design
from test_open import REPORT, Models, ask, started, step


def test_late_attachment_does_not_renumber_known_messages():
    agent = object.__new__(open_design.OpenAgent)
    events = []
    agent._events = lambda tools, kind: [e for e in events if e.kind == kind]
    agent._trace = lambda case, kind, **data: events.append(SimpleNamespace(kind=kind, data=data))
    messages = [SimpleNamespace(message_id="existing")]
    tools = SimpleNamespace(case=None, _messages=lambda: messages)
    assert agent._message_numbers(tools) == {"existing": 1}
    messages.insert(0, SimpleNamespace(message_id="older-attached-later"))
    assert agent._message_numbers(tools) == {"existing": 1, "older-attached-later": 2}
    assert len(events) == 2


def test_confirmation_uses_sent_snapshot_and_marks_changed_record(tmp_path, monkeypatch):
    models = Models()
    play = started(tmp_path, models, step("ask", ask=[ask("parcel_holder", "What happened?")]), step("wait"))
    sent_phone = models.m["decide"].seen[-1]["confirmations"][0]["details_sent"]["customer_phone"]
    original = open_design.OpenAgent._load_confirm_values

    async def changed(self, tools):
        await original(self, tools)
        tools.confirm_values["customer_phone"] = "03 111222"

    monkeypatch.setattr(open_design.OpenAgent, "_load_confirm_values", changed)
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("holder", "The details you sent are correct."))
    assert models.m["read_confirmation"].seen[-1]["details_sent"]["customer_phone"] == sent_phone
    row = next(r for r in models.m["decide"].seen[-1]["confirmations"] if r["role"] == "parcel_holder")
    assert row["status"] == "record_changed_since_sent"
    assert row["status_for_sent_details"] == "confirmed"


def test_later_correction_is_read_after_confirmation(tmp_path):
    models = Models()
    play = started(tmp_path, models, step("ask", ask=[ask("merchant", "What did the customer say?")]), step("wait"))
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("merchant", "The details are correct."))
    models.queue("read_confirmation", {"status": "corrected", "corrections": [
        {"field": "customer_phone", "their_value": "03 111222"}]})
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("merchant", "Correction: the phone is 03 111222."))
    row = next(r for r in models.m["decide"].seen[-1]["confirmations"] if r["role"] == "merchant")
    assert row["status"] == "corrected" and row["corrections"][0]["their_value"] == "03 111222"
    assert len(models.m["read_confirmation"].seen) == 2


def test_said_note_cannot_use_an_outgoing_question_as_evidence(tmp_path):
    models = Models()
    play = started(tmp_path, models, step("ask", ask=[ask("parcel_holder", "What happened?")]), step("wait"))
    models.queue("decide", step("wait", notes=[{"kind": "said", "text": "Driver said X", "refs": [1]}]),
                 step("wait"))
    asyncio.run(play.reply("holder", "Details correct. I called."))
    assert "outgoing question" in models.m["decide"].seen[-1]["not_done"][0]


def test_unknown_report_is_classified_from_structure_not_heading(tmp_path):
    import json

    models = Models()
    play = started(tmp_path, models, step("ask", ask=[ask("parcel_holder", "What happened?"),
                                                       ask("merchant", "What did the customer say?")]), step("wait"))
    models.queue("decide", step("wait"))
    asyncio.run(play.reply("holder", "Details correct. I cannot recall what happened."))
    models.queue("decide", step("report"))
    models.queue("write_report", {**REPORT, "problem_clear": False, "cause": "Unknown: no account explains the failure."})
    asyncio.run(play.reply("merchant", "Details correct. The customer did not tell me."))
    play.finish("Offline unknown-cause classification check.")
    [path] = (tmp_path / "records/runs").glob("R*/manifest.json")
    saved = json.loads(path.read_text())
    assert saved["summary"]["conclusion_kind"] == "could_not_determine"
    assert saved["runtime"]["agent"] == "open" and "runtime" in saved["versions"]

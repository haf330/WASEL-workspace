"""Scripted E8 correction boundary; no extraction or live model calls."""

import asyncio
from copy import deepcopy
from datetime import UTC, datetime
from types import SimpleNamespace

import menu
import pytest
from test_menu import Models, pick, read, started, tool


def test_answered_e8_remains_available_to_read_an_explicit_correction(tmp_path):
    models = Models()
    play = started(tmp_path, models)
    asyncio.run(play.reply("merchant", "Details are right."))
    models.queue(
        "read_reply",
        read(
            "I called in attempt 1.",
            points=[("Q1", True)],
            items=[("E0", None), ("E8", "yes")],
        ),
    )
    models.queue("pick", pick("N2"))
    asyncio.run(play.reply("holder", "I called in attempt 1."))
    correction = read(
        "For attempt 1 I did not call.", points=[("Q2", False)], items=[("E8", "no")]
    )
    correction["replaces"] = ["F1"]
    models.queue("read_reply", correction)
    models.queue("pick", pick("N2"))
    asyncio.run(
        play.reply("holder", "Correction: for that same attempt I did not call.")
    )
    assert "E8" in {item["id"] for item in models.m["read_reply"].seen[-1]["items"]}


class History(menu.MenuAgent):
    """Existing trace projection with literal events; no alternative storage implementation."""

    def __init__(self):
        self.events = []

    def _events(self, tools, kind):
        return [event for event in self.events if event.kind == kind]

    def _reason(self, tools):
        return "No Answer"

    def _holder_step(self, tools, who):
        return None

    def append(self, read, thread="holder-1", role="parcel_holder", step=None):
        self.events.append(
            SimpleNamespace(
                kind="reply_read",
                recorded_at=datetime.now(UTC),
                data={
                    "message_id": f"M{len(self.events) + 1}",
                    "thread_id": thread,
                    "role": role,
                    "holder_step": step,
                    "read": read,
                },
            )
        )

    def accept(self, read, thread="holder-1", role="parcel_holder", step=None):
        value = menu.MenuReplyRead.model_validate(read).model_dump(mode="json")
        self._accept_items(None, value, menu.items_for("No Answer"), thread, role, step)
        self.append(value, thread, role, step)
        return value


def linked(words, value="yes", target=(), index=0, of="self"):
    value_read = read(words, items=[("E8", value)])
    value_read["said"][0]["of"] = of
    value_read["items"][0]["said_index"] = index
    value_read["replaces"] = list(target)
    return value_read


def test_same_attempt_correction_reaches_gate_menu_fact_history_and_report(tmp_path):
    models = Models()
    play = started(tmp_path, models)
    asyncio.run(play.reply("merchant", "Details are right."))
    initial = linked("I called in attempt 1.")
    initial["points"] = [{"id": "Q1", "answered": True}]
    initial["items"].append({"id": "E0", "value": None})
    models.queue("read_reply", initial)
    models.queue("pick", pick("N2"))
    asyncio.run(play.reply("holder", "I called in attempt 1."))
    correction = linked("The parcel is at the depot.", "no", ["F1"], index=1)
    correction["said"].append({"text": "For attempt 1 I did not call.", "of": "self"})
    correction["points"] = [{"id": "Q2", "answered": False}]
    models.queue("read_reply", correction)
    models.queue("pick", pick("E3"))
    coordinator = play._coordinator()
    contact = tool.probe.person("driver")
    asyncio.run(
        coordinator.receive(
            contact,
            "Correction: for that same attempt I did not call. Parcel at depot.",
            dedupe_key="same-attempt-correction",
        )
    )
    found = {item["id"]: item for item in models.m["pick"].seen[-1]["found_so_far"]}
    assert found["E8"]["answer"] == "no"
    assert models.m["read_reply"].seen[-1]["recorded_e8"] == {
        "value": "yes",
        "entry_id": "F1",
    }
    assert "N2" not in models.menus()[-1]
    assert {"E3", "E4"} <= set(models.menus()[-1])
    assert {"F1"} == {
        entry["id"]
        for entry in models.m["read_reply"].seen[-1]["their_earlier_entries"]
    }
    history = History()
    history.events = list(play._trace())
    facts = history._facts(None)
    assert [(fact["id"], fact["replaced_by"]) for fact in facts] == [
        ("F1", "F3"),
        ("F2", None),
        ("F3", None),
    ]
    assert [entry["said"] for entry in history._facts_view(None)] == [
        "The parcel is at the depot.",
        "For attempt 1 I did not call.",
    ]
    tools = SimpleNamespace(_participants=dict, _awaiting_reply=lambda thread: False)
    asked = history._asked(tools)
    assert [(p["id"], p["item"], p["state"]) for p in asked[:2]] == [
        ("Q1", "E0", "answered"),
        ("Q2", "N2", "not answered in their reply"),
    ]
    assert len(asked) == 3 and asked[-1]["item"] == "E3"  # only the chosen new question
    assert "For attempt 1 I did not call." in history._said_lines(None)[0]
    before = play.trace_json(), deepcopy(models.m["read_reply"].seen), play.transcript()
    asyncio.run(
        coordinator.receive(
            contact,
            "Correction: for that same attempt I did not call. Parcel at depot.",
            dedupe_key="same-attempt-correction",
        )
    )
    assert (play.trace_json(), models.m["read_reply"].seen, play.transcript()) == before


@pytest.mark.parametrize(
    "boundary",
    [
        "later_attempt",
        "other_thread",
        "other_role",
        "other_holder_step",
        "customer_relay",
        "missing_target",
        "wrong_target",
        "missing_link",
        "out_of_range_link",
        "unknown_value",
        "duplicate_item",
    ],
)
def test_unqualified_changes_keep_the_current_gate_and_its_fact(boundary):
    history = History()
    history.accept(linked("I called in attempt 1."))
    unrelated = read("The parcel is at the depot.")
    history.accept(unrelated)
    candidate = linked("For attempt 1 I did not call.", "no", ["F1"])
    scope = {}
    if boundary == "later_attempt":
        candidate["said"][0]["text"] = "In attempt 2 I did not call."
        candidate[
            "replaces"
        ] = []  # literal existing contract: later events replace nothing
    elif boundary == "other_thread":
        scope["thread"] = "holder-2"
    elif boundary == "other_role":
        scope["role"] = "merchant"
    elif boundary == "other_holder_step":
        scope["step"] = 2
    elif boundary == "customer_relay":
        candidate["said"][0]["of"] = "customer"
    elif boundary == "missing_target":
        candidate["replaces"] = ["F999"]
    elif boundary == "wrong_target":
        candidate["replaces"] = []
    elif boundary == "missing_link":
        candidate["items"][0].pop("said_index")
    elif boundary == "out_of_range_link":
        candidate["items"][0]["said_index"] = 3
    elif boundary == "unknown_value":
        candidate["items"][0]["value"] = None
    elif boundary == "duplicate_item":
        candidate["items"].append(dict(candidate["items"][0]))
    accepted = history.accept(candidate, **scope)
    assert accepted["items"] == []
    assert history._item_reads(None) == {"E8": "yes"}
    facts = history._facts(None)
    assert facts[0]["replaced_by"] is None and facts[1]["replaced_by"] is None
    assert len(facts) == 3 and facts[-1]["text"] == candidate["said"][0]["text"]
    assert "F1" not in accepted["replaces"]


def test_stale_target_cannot_undo_current_correction_but_current_target_can_be_corrected():
    history = History()
    history.accept(linked("I called in attempt 1."))
    history.accept(linked("Correction: I did not call in attempt 1.", "no", ["F1"]))
    assert history._item_reads(None)["E8"] == "no"
    history.accept(linked("I called after all.", "yes", ["F1"]))
    assert history._item_reads(None)["E8"] == "no"
    assert history._facts(None)[0]["replaced_by"] == "F2"
    history.accept(
        linked("Correction to my correction: I did call in attempt 1.", "yes", ["F2"])
    )
    assert history._item_reads(None)["E8"] == "yes"
    assert [(f["id"], f["replaced_by"]) for f in history._facts(None)] == [
        ("F1", "F2"),
        ("F2", "F4"),
        ("F3", None),
        ("F4", None),
    ]


def test_unknown_then_new_evidence_preserves_answered_progress_and_unknown_history():
    history = History()
    history.events.append(
        SimpleNamespace(
            kind="asked",
            recorded_at=datetime.now(UTC),
            data={
                "thread_id": "holder-1",
                "role": "parcel_holder",
                "points": [{"id": "Q8", "item": "E8", "point": "Did you call?"}],
            },
        )
    )
    unknown = linked("I do not know whether I called.", None)
    unknown["points"] = [{"id": "Q8", "answered": True}]
    history.accept(unknown)
    tools = SimpleNamespace(
        _participants=dict,
        _contact=lambda *args: object(),
        _awaiting_reply=lambda thread: False,
    )
    before = history._asked(tools)
    history.accept(linked("I checked my log: I called in attempt 1."))
    assert history._item_reads(None) == {"E8": "yes"}
    assert len(history._facts_view(None)) == 2
    gate = next(item for item in history._checklist(tools) if item["id"] == "E8")
    assert gate["status"] == "answered" and gate["value"] == "yes"
    assert (
        history._asked(tools) == before
    )  # no new question or loss of answered progress
    assert len(before) == 1 and before[0]["state"] == "answered"


def test_legacy_unlinked_answer_is_readable_but_not_retargeted():
    history = History()
    history.accept(
        read("I called.", "The parcel is at the depot.", items=[("E8", "yes")])
    )
    history.accept(linked("I did not call.", "no", ["F1", "F2"]))
    assert history._item_reads(None)["E8"] == "yes"
    assert all(fact["replaced_by"] is None for fact in history._facts(None))


def test_non_e8_item_and_unrelated_explicit_correction_keep_existing_behavior():
    history = History()
    history.accept(linked("I called in attempt 1."))
    history.accept(read("The parcel is at depot A."))
    change = read("The parcel is at depot B.", items=[("E4", "no")])
    change["replaces"] = ["F2"]
    history.accept(change)
    assert history._item_reads(None) == {"E8": "yes", "E4": "no"}
    assert [(f["id"], f["replaced_by"]) for f in history._facts(None)] == [
        ("F1", None),
        ("F2", "F3"),
        ("F3", None),
    ]

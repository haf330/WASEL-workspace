"""The menu design, as a test copy next to the split (owner, 2026-11-11).

Not product code. Code works out where the case stands from what the reply reader recorded and from
what was asked, and lists the moves allowed now. A model call only picks from that list. The writers,
the small readers, sending, confirmations, the report layout and everything after the report are the
split's, reused unchanged: this file imports `../split/split.py`.
"""

import json
import re
import sys
from pathlib import Path
from typing import Literal

from pydantic import Field, ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "split"))
import split
from wasel_core.coordination.agent import WakeOutcome
from wasel_core.coordination.tools import AgentAction
from wasel_core.domain.coordination import (
    CoordinationRole,
    InboundMessage,
    OutboundMessage,
)
from wasel_core.domain.records import Record
from wasel_core.geography.execution import DependencyFailure

HERE = Path(__file__).parent
PROMPT = {**{name: text for name, text in split.PROMPT.items() if name != "decide"},
          **{path.stem: path.read_text(encoding="utf-8") for path in (HERE / "prompts").glob("*.md")}}
# Drafts until T009, like the split's.
CHECKLISTS = json.loads((HERE / "checklists.json").read_text(encoding="utf-8"))
COVERED = ("answered", "checked", "does not apply", "nobody to ask", "asked twice, not answered", "no reply")
ASKABLE = ("open", "asked once, not answered")
MAX_PICK_TRIES = 3
ALONE = ("REPORT", "WAIT", "UPDATE")
# Why an item cannot be asked now, by its status, as the choosing call sees it.
NOT_NOW = {
    "answered": "already answered",
    "asked, waiting": "asked; their reply is still awaited",
    "does not apply": "does not apply here: its condition is not met",
    "asked twice, not answered": "asked twice already without an answer",
    "no reply": "asked, and they did not reply",
    "nobody to ask": "nobody to ask",
}


# What the two changed model calls return


class Answer(Record):
    """Whether the reply answers one question we asked; yes or no when it is a yes/no question."""

    id: str = Field(max_length=12)
    answered: bool
    value: Literal["yes", "no"] | None = None


class Settled(Record):
    """A checklist question we did not ask that the reply plainly answers: yes or no for a yes/no question, no value
    for a question the customer's side answers in words."""

    id: str = Field(max_length=8)
    value: Literal["yes", "no"] | None = None


class MenuReplyRead(Record):
    """The reader reads the whole reply together (owner, 2026-11-12)."""

    meaning: str = Field(max_length=400)
    answers: tuple[Answer, ...] = ()
    also_settles: tuple[Settled, ...] = ()
    takes_back: bool = False
    asks_us: str | None = Field(default=None, max_length=300)


class Words(Record):
    """How the agent puts one chosen checklist question to this person, for this case."""

    id: str = Field(max_length=8)
    text: str = Field(max_length=160)


class Pick(Record):
    """The choosing call: it thinks first, then chooses from the whole checklist (owner, 2026-11-11)."""

    # First and unlimited, so the model reasons before it commits; only the trace shows it.
    thinking: str
    why: str = Field(max_length=400)
    moves: tuple[str, ...] = Field(min_length=1, max_length=2)
    words: tuple[Words, ...] = Field(default=(), max_length=2)
    free_question: str | None = Field(default=None, max_length=160)
    note: str | None = Field(default=None, max_length=600)


SCHEMAS = {**{name: schema for name, schema in split.SCHEMAS.items() if name != "decide"},
           "pick": Pick, "read_reply": MenuReplyRead}


class MenuCalls(split.Calls):
    """The split's named calls, with this copy's prompts and schemas."""

    async def ask(self, name, content, context, trace):
        seen = len(context.events)
        messages = [
            {"role": "system", "content": PROMPT[name]},
            {"role": "user", "content": json.dumps(content, ensure_ascii=False, default=str)},
        ]
        for _ in range(3):
            context.start_model()
            raw = await self.models[name].complete(messages, context)
            try:
                result = SCHEMAS[name].model_validate(json.JSONDecoder().raw_decode(raw.strip())[0])
            except (ValueError, ValidationError) as error:
                messages.append({"role": "assistant", "content": raw})
                messages.append(
                    {"role": "user", "content": f"Return one JSON object matching the schema. Problem: {str(error)[:400]}"}
                )
                continue
            cost = [e for e in context.events[seen:] if e.get("kind") == "model"]
            trace("call", name=name, result=result.model_dump(mode="json"), model=cost)
            return result
        raise DependencyFailure("invalid_model_output")


def holds(when: dict | None, values: dict) -> bool:
    """Whether an item's condition holds, given the yes/no answers recorded so far."""
    if not when:
        return True
    every = all(values.get(item) == value for item, value in when.get("all", {}).items())
    some = not when.get("any") or any(values.get(item) == value for item, value in when["any"].items())
    none = not any(values.get(item) == value for item, value in when.get("none", {}).items())
    return every and some and none


def items_for(reason: str | None) -> list[dict]:
    """The general items, the recorded reason's and the way-forward ones, with the reason's extra required items."""
    listed = CHECKLISTS["reasons"].get(reason or "", {})
    extra = set(listed.get("also_required", ()))
    shared = [item for item in CHECKLISTS["shared"] if item["id"] in listed.get("uses", ())]
    items = list(CHECKLISTS["general"]) + shared + list(listed.get("items", ())) + list(CHECKLISTS["way_forward"])
    return [{**item, "required": True} if item["id"] in extra else dict(item) for item in items]


def one_thing(text: str) -> bool:
    """At most one question, and its last clause asks one thing; context said before it is allowed (owner, 2026-11-12)."""
    clause = re.split(r"[:;.]\s", text.strip())[-1]
    return text.count("?") <= 1 and " and " not in f" {clause.lower()} " and clause.count(",") < 2


def when_text(when: dict) -> str:
    """A condition in plain words, such as "only when E8 is yes"."""
    parts = []
    if when.get("all"):
        parts.append(" and ".join(f"{item} is {value}" for item, value in when["all"].items()))
    if when.get("any"):
        parts.append("one of " + ", ".join(f"{item} is {value}" for item, value in when["any"].items()))
    if when.get("none"):
        parts.append("not when " + " or ".join(f"{item} is {value}" for item, value in when["none"].items()))
    return "only when " + "; ".join(parts)


def causes_for(reason: str | None) -> list[dict]:
    """The possible causes for this recorded reason, and the general ones (owner, 2026-11-11: drafts until T009)."""
    return list(CHECKLISTS["general_causes"]) + list(CHECKLISTS["reasons"].get(reason or "", {}).get("causes", ()))


class MenuAgent(split.SplitAgent):
    prompt_version = "coordination-menu-test"

    # What code holds: each item's state, from the reader's records and from what was asked

    def _item_reads(self, tools) -> dict:
        """Item id to its latest yes/no value (or None), for every item some reply answered. A later plain yes or no
        replaces an earlier one (owner, 2026-11-11); a reply that gives no plain answer keeps the earlier one."""
        answers: dict = {}
        for event in self._events(tools, "reply_read"):
            for item in event.data["read"].get("items") or ():
                answers[item["id"]] = item.get("value") or answers.get(item["id"])
        return answers

    def _checklist(self, tools) -> list[dict]:
        asked = self._asked(tools)
        answers = self._item_reads(tools)
        checked = {event.data["tool"] for event in self._events(tools, "menu_check")}
        result = []
        for item in items_for(self._reason(tools)):
            points = [p for p in asked if p.get("item") == item["id"]]
            if item.get("tool"):
                status = "checked" if item["tool"] in checked else "open"
            elif item["id"] in answers or any(p["state"] == "answered" for p in points):
                status = "answered"
            elif any(p["state"] == "waiting" for p in points):
                status = "asked, waiting"
            elif tools._contact(CoordinationRole(item["who"]), self._holder_step(tools, item["who"])) is None:
                status = "nobody to ask"
            elif any(p["state"] == "no reply" for p in points):
                status = "no reply"
            elif len(points) >= 2:
                status = "asked twice, not answered"
            else:
                status = "asked once, not answered" if points else "open"
            if status not in COVERED and not holds(item.get("when"), answers):
                status = "does not apply"
            entry = {**item, "status": status}
            if status == "answered" and answers.get(item["id"]):
                entry["value"] = answers[item["id"]]
            result.append(entry)
        return result

    def _open_required(self, tools) -> list[dict]:
        return [item for item in self._checklist(tools) if item.get("required") and item["status"] not in COVERED]

    def _bundle(self, tools) -> dict:
        """For the report's "Still open": what was asked and never answered."""
        left = ("asked once, not answered", "asked twice, not answered", "no reply")
        return {"open_questions": [{"question": item["fact"]} for item in self._checklist(tools)
                                   if item["status"] in left], "ways_forward": []}

    def _said_lines(self, tools) -> tuple:
        """The split's lines, with the merchant's rejection, as written, first among the merchant's own."""
        lines = list(super()._said_lines(tools))
        rejection = f'Rejected the cancellation: "{tools._claims()[0].statement.text.strip()}"'
        label = split.ROLE_LABEL["merchant"]
        for number, line in enumerate(lines):
            if line.startswith(f"{label}: "):
                lines[number] = f"{label}: {rejection} " + line[len(label) + 2:]
                return tuple(lines)
        return (f"{label}: {rejection}", *lines)

    def _holder_step(self, tools, who) -> int | None:
        """With several holders, the latest person who held the parcel; otherwise None."""
        steps = self._holder_steps(tools)
        return max(steps) if who == "parcel_holder" and len(steps) > 1 else None

    # The reader also says which checklist items a reply answers

    @staticmethod
    def _settleable(items, role, asked_items) -> list[dict]:
        """Checklist questions not asked of this person that their reply may settle unasked (option B, owner): a yes/no
        cause question by a plain yes or no, and the customer's side (`settled_unasked`) in their own words passed on.
        What someone can do now on this trip is known only by asking them."""
        return [item for item in items.values()
                if (item["who"] == role or role in item.get("also_from", ()))
                and item["id"] not in asked_items
                and ((item.get("answer") == "yes_no" and item["stage"] != "way_forward") or item.get("settled_unasked"))
                and not (item["status"] == "answered" and item.get("answer") != "yes_no")]

    @staticmethod
    def _offered(others) -> list[dict]:
        return [{"id": item["id"], "question": item["fact"], "yes_no": item.get("answer") == "yes_no",
                 **({"answered_so_far": item["value"]} if item.get("value") else {})} for item in others]

    @staticmethod
    def _settled(result, others) -> list[dict]:
        kinds = {item["id"]: item.get("answer") == "yes_no" for item in others}
        return [{"id": entry.id, "value": entry.value if kinds[entry.id] else None} for entry in result.also_settles
                if entry.id in kinds and (entry.value is not None or not kinds[entry.id])]

    async def _read_rejection(self, tools) -> None:
        """The merchant's rejection note, read once, for the checklist questions it already answers (owner, 2026-11-12).
        It is not added to what each person said: the report already shows it on the merchant's line."""
        if any(e.data["message_id"] == "rejection" for e in self._events(tools, "reply_read")):
            return
        claims = tools._claims()
        if not claims:
            return
        items = {item["id"]: item for item in self._checklist(tools)}
        others = self._settleable(items, CoordinationRole.MERCHANT.value, set())
        content = {"from": "merchant", "reply": claims[0].statement.text, "our_last_message_to_them": None,
                   "asked": [], "other_questions": self._offered(others), "their_earlier_replies": []}
        result = await self._call(tools, "read_reply", content)
        self._trace(tools.case, "reply_read", message_id="rejection", thread_id="rejection", role="merchant",
                    holder_step=None, read={"meaning": result.meaning, "points": [], "takes_back": False,
                                            "asks_us": None, "items": self._settled(result, others)})

    async def _read_replies(self, tools) -> None:
        """Each reply from the merchant or a parcel holder is read once, as a whole (owner, 2026-11-12)."""
        await self._read_rejection(tools)
        participants = tools._participants()
        done = {e.data["message_id"] for e in self._events(tools, "reply_read")}
        steps = None
        for message in tools._messages():
            if not isinstance(message, InboundMessage) or str(message.message_id) in done:
                continue
            role = participants[message.thread_id].role
            if role not in split.PEOPLE_ROLES or not message.text.strip():
                continue
            steps = self._thread_steps(tools) if steps is None else steps
            thread = str(message.thread_id)
            before = [m for m in tools.store.thread_messages(message.thread_id)
                      if isinstance(m, OutboundMessage) and m.claimed_at <= message.received_at]
            items = {item["id"]: item for item in self._checklist(tools)}
            asked = [p for p in self._asked(tools) if p["thread_id"] == thread and p["state"] != "answered"]
            # Option B (owner): a yes/no question we did not ask may be settled by a plain yes or no. A same-trip
            # question is known only by asking, except the customer's side, which their own words passed on can settle
            # (`settled_unasked`). An answered one stays offered, so a correction can be read.
            others = self._settleable(items, role.value, {p.get("item") for p in asked})
            content = {
                "from": role.value,
                "reply": message.text,
                "our_last_message_to_them": before[-1].request.text if before else None,
                "asked": [{"id": p["id"], "question": p["point"],
                           "yes_no": items.get(p.get("item"), {}).get("answer") == "yes_no"} for p in asked],
                "other_questions": self._offered(others),
                "their_earlier_replies": [f["text"] for f in self._facts(tools) if f["thread_id"] == thread],
            }
            result = await self._call(tools, "read_reply", content)
            by_id = {p["id"]: p for p in asked}
            read = {"reply": message.text, "meaning": result.meaning, "takes_back": result.takes_back,
                    "asks_us": result.asks_us, "points": [], "items": []}
            for answer in result.answers:
                if answer.id not in by_id:
                    continue
                read["points"].append({"id": answer.id, "answered": answer.answered})
                item = items.get(by_id[answer.id].get("item"))
                if answer.answered and item:
                    read["items"].append({"id": item["id"],
                                          "value": answer.value if item.get("answer") == "yes_no" else None})
            read["items"] += self._settled(result, others)
            self._trace(tools.case, "reply_read", message_id=str(message.message_id), thread_id=thread,
                        role=role.value, holder_step=steps.get(thread), read=read)

    # What each person said: their replies, word for word, with what the reader understood

    def _facts(self, tools) -> list[dict]:
        facts = []
        for event in self._events(tools, "reply_read"):
            data = event.data
            if data["read"].get("reply"):
                facts.append({"id": f"F{len(facts) + 1}", "thread_id": data["thread_id"], "role": data["role"],
                              "holder_step": data.get("holder_step"), "of": "self", "text": data["read"]["reply"],
                              "meaning": data["read"].get("meaning"), "replaced_by": None})
        return facts

    def _facts_view(self, tools) -> list[dict]:
        """What the reader understood each reply to mean; the words themselves are in `messages` (owner, 2026-11-12)."""
        return [{"id": fact["id"], "from": fact["role"], **({"holder_step": fact["holder_step"]}
                                                             if fact["holder_step"] is not None else {}),
                 "meaning": fact["meaning"]} for fact in self._facts(tools)]

    # The menu

    def _free_to_ask(self, tools, who) -> bool:
        """This person can be reached, owes no reply, and has had no message in this wake."""
        contact = tools._contact(CoordinationRole(who), self._holder_step(tools, who))
        if contact is None:
            return False
        thread = tools.store.find_thread(contact)
        return thread is None or not (tools._awaiting_reply(thread.thread_id) or thread.thread_id in tools.messaged)

    def _owed_an_answer(self, tools) -> bool:
        """Someone still owes an answer to a question of ours, not only the order-details confirmation."""
        return any(entry["owes"] == "an answer to your question" for entry in self._waiting_view(tools))

    def _free_used(self, tools) -> bool:
        """The one free question was asked since the latest report."""
        reports = [e.recorded_at for e in self._events(tools, "call") if e.data.get("name") == "write_report"]
        since = reports[-1] if reports else None
        return any(point.get("item") is None
                   for event in self._events(tools, "asked") if since is None or event.recorded_at > since
                   for point in event.data["points"])

    def _news_for_manager(self, tools) -> bool:
        """A person's reply was read after the report and after any update already sent."""
        marks = [e.recorded_at for e in self._events(tools, "call") if e.data.get("name") == "write_report"]
        marks += [e.recorded_at for e in self._events(tools, "menu_update_sent")]
        return bool(marks) and any(e.recorded_at > max(marks) and e.data["read"].get("reply")
                                   for e in self._events(tools, "reply_read"))

    def _gates(self, tools) -> tuple[list[dict], bool, str | None]:
        """The items, whether every required item is covered, and why the same trip is closed, if it is."""
        items = self._checklist(tools)
        ready = not any(item.get("required") and item["status"] not in COVERED for item in items)
        if not ready:
            closed = "first the required items: " + ", ".join(
                item["id"] for item in items if item.get("required") and item["status"] not in COVERED)
        elif self._item_reads(tools).get("E4") == "no":
            closed = "the parcel holder says the parcel is not with them"
        else:
            closed = None
        return items, ready, closed

    def _not_now(self, tools, item, closed) -> str | None:
        """Why code would refuse this item now, or None if it may be asked."""
        if item.get("tool"):
            return "code checks this with its tool"
        if item["status"] not in ASKABLE:
            return NOT_NOW.get(item["status"], item["status"])
        if not self._free_to_ask(tools, item["who"]):
            return f"the {item['who']} owes a reply, or was just messaged"
        if item["stage"] == "way_forward" and closed:
            return closed
        return None

    def _menu(self, tools, stage) -> list[dict]:
        """The moves allowed now. Every limit on what may be asked, and when, lives here."""
        moves = [{"id": f"ANSWER:{asking['from']}", "to": asking["from"],
                  "does": f"Answer what the {asking['from']} asked: {asking['question']}"}
                 for asking in self._questions_to_us(tools)
                 if self._free_to_ask(tools, asking["from"]) or stage != "investigating"]
        if stage != "investigating":
            if self._news_for_manager(tools):
                moves.append({"id": "UPDATE", "does": "Pass a new fact on to the Branch Manager"})
            return moves + [{"id": "WAIT", "does": "Nothing to do now"}]
        items, ready, closed = self._gates(tools)
        for item in items:
            if self._not_now(tools, item, closed):
                continue
            tests = [cause["cause"] for cause in causes_for(self._reason(tools)) if item["id"] in cause["tested_by"]]
            moves.append({"id": item["id"], "to": item["who"], "does": f"Ask the {item['who']}: {item['fact']}",
                          "required": bool(item.get("required")), "about": item["stage"],
                          **({"tests": tests} if tests else {})})
        if not self._free_used(tools):
            moves += [{"id": f"FREE:{who}", "to": who,
                       "does": f"Ask the {who} one question of your own, about something the list does not cover"}
                      for who in ("parcel_holder", "merchant") if self._free_to_ask(tools, who)]
        owed = tools.wake.reason != "no_answer" and any(
            tools._awaiting_reply(thread_id) for thread_id in tools._participants())
        if ready and not owed:
            moves.append({"id": "REPORT", "does": "Send the report to the Branch Manager"})
        return moves

    def _auto(self, tools, moves) -> list[str] | None:
        """The move code takes without asking the model, if the list leaves no real choice."""
        ids = [move["id"] for move in moves]
        if not [i for i in ids if not i.startswith("FREE:")]:
            return ["WAIT"]
        if len(ids) == 1 and ids[0] != "UPDATE" and ":" not in ids[0]:
            return ids
        auto = {item["id"] for item in self._checklist(tools) if item.get("auto") and item["status"] == "open"}
        first = [i for i in ids if i in auto]
        return first[:1] or None

    def _pick_problems(self, tools, stage, moves, pick) -> list[str]:
        by_id = {move["id"]: move for move in moves}
        refused = [chosen for chosen in pick.moves if chosen not in by_id]
        if refused:
            reasons = {entry["id"]: entry.get("not_now") for entry in self._choices_view(tools, stage, moves)}
            return [f"{chosen} cannot be chosen now: {reasons.get(chosen) or 'it is not a checklist id or move'}."
                    for chosen in refused]
        chosen = [by_id[i] for i in pick.moves]
        problems = []
        if len(chosen) == 2:
            if any(move["id"] in ALONE or move["id"].startswith("ANSWER:") for move in chosen):
                problems.append("REPORT, WAIT, UPDATE and ANSWER are taken alone.")
            elif chosen[0]["to"] != chosen[1]["to"]:
                problems.append("Two moves in one message must go to the same person.")
            if len(set(pick.moves)) == 1 or all(move["id"].startswith("FREE:") for move in chosen):
                problems.append("Choose two different moves, and at most one free question.")
        if any(i.startswith("FREE:") for i in pick.moves):
            text = pick.free_question or ""
            if not text.strip():
                problems.append("A free question needs its words in free_question.")
            elif not one_thing(text):
                problems.append("free_question holds several things. Ask one thing, in a few words.")
        for words in pick.words:
            if words.id not in pick.moves:
                problems.append(f"words name {words.id}, which is not among your moves.")
            elif not one_thing(words.text):
                problems.append(f"The words for {words.id} hold several things. Ask one thing, in a few words.")
        if any(i == "UPDATE" or i.startswith("ANSWER:") for i in pick.moves) and not (pick.note or "").strip():
            problems.append("Say in note what to tell them.")
        return problems

    def _fallback(self, moves) -> list[str]:
        """After repeated bad picks: the first required item, else the report, else the first item, else wait."""
        ids = [move["id"] for move in moves]
        asks = [i for i in ids if i not in ALONE and ":" not in i]
        return ([move["id"] for move in moves if move.get("required")][:1]
                or [i for i in ids if i == "REPORT"] or asks[:1] or ["WAIT"])

    # What the picking call sees

    def _pick_file(self, tools, stage, moves, not_done) -> dict:
        view = self._case_file(tools, stage, [])
        for key in ("your_chain", "checklist", "open_questions", "ways_forward", "your_last_scenarios",
                    "your_last_thinking", "your_last_cause", "held_for_you", "not_done"):
            view.pop(key, None)
        # The company record, labelled as such: nobody's words (owner, 2026-11-11, after R113).
        holder = view.pop("holder_on_record", None)
        if holder:
            # Owner, 2026-11-11: the record is taken as true unless something points to a mistake in it.
            view["record_shows"] = {"parcel_with": holder, "note": "What the company system shows: true unless "
                                    "something someone says points to a mistake in it."}
        by_id = {item["id"]: item for item in self._checklist(tools)}
        view["possible_causes"] = [
            {"cause": cause["cause"], "tested_by": [
                {"id": i, "fact": by_id[i]["fact"], "status": by_id[i]["status"],
                 **({"answer": by_id[i]["value"]} if by_id[i].get("value") else {})}
                for i in cause["tested_by"] if i in by_id]}
            for cause in causes_for(self._reason(tools))
        ]
        for key in ("asked", "messages_to_people_before_report"):
            view.pop(key, None)
        view["this_trip"] = self._trip(tools)
        view["checklist"] = [entry for entry in self._choices_view(tools, stage, moves) if "fact" in entry]
        view["other_moves"] = [entry for entry in self._choices_view(tools, stage, moves) if "fact" not in entry]
        view["tool_results"] = {e.data["tool"]: e.data["result"] for e in self._events(tools, "menu_check")}
        view["earlier_moves"] = [{"chosen": e.data["chosen"], "why": e.data["why"]}
                                 for e in self._events(tools, "menu_step")]
        if not_done:
            view["not_done"] = not_done
        return view

    def _trip(self, tools) -> dict:
        """Whether a delivery on this trip is possible, ruled out or still open, condition by condition (owner,
        2026-11-12). The record counts as true unless someone says otherwise."""
        values = self._item_reads(tools)
        conditions = []
        for entry in CHECKLISTS["trip"]["conditions"]:
            value = values.get(entry["id"])
            shown = value or entry.get("default") or "not known yet"
            conditions.append({"id": entry["id"], "condition": entry["condition"], "now": shown})
        known = [values.get(entry["id"]) or ("yes" if entry.get("default") else None)
                 for entry in CHECKLISTS["trip"]["conditions"]]
        if "no" in known:
            state = "ruled out: " + next(c["condition"].lower() for c, v in zip(conditions, known, strict=True)
                                         if v == "no") + " is not so"
        elif all(v == "yes" for v in known):
            state = "possible"
        else:
            state = "still open"
        return {"state": state, "conditions": conditions}

    def _choices_view(self, tools, stage, moves) -> list[dict]:
        """Every checklist item with its status, what it tests, when it applies and whether it can be asked now;
        then the other moves. The agent chooses from all of it; code refuses what is not allowed, with the reason."""
        allowed = {move["id"] for move in moves}
        causes = causes_for(self._reason(tools))
        items, _, closed = self._gates(tools)
        view = []
        if stage == "investigating":
            for item in items:
                entry = {"id": item["id"], "fact": item["fact"], "who": item["who"], "stage": item["stage"],
                         "required": bool(item.get("required")), "status": item["status"]}
                if item.get("ask"):
                    entry["example_words"] = item["ask"]
                if item.get("value"):
                    entry["answer"] = item["value"]
                tests = [cause["cause"] for cause in causes if item["id"] in cause["tested_by"]]
                if tests:
                    entry["tests"] = tests
                if item.get("when"):
                    entry["applies_when"] = when_text(item["when"])
                if item["id"] in allowed:
                    entry["can_ask_now"] = True
                else:
                    entry["can_ask_now"] = False
                    entry["not_now"] = self._not_now(tools, item, closed) or "not allowed now"
                view.append(entry)
            free_used = self._free_used(tools)
            for who in ("parcel_holder", "merchant"):
                move = f"FREE:{who}"
                view.append({"id": move, "does": f"One question of your own to the {who}, once per case",
                             "can_ask_now": move in allowed,
                             **({} if move in allowed else {"not_now": "already used" if free_used
                                                            else f"the {who} owes a reply, or was just messaged"})})
            report = {"id": "REPORT", "does": "Send the report to the Branch Manager", "can_ask_now": "REPORT" in allowed}
            if "REPORT" not in allowed:
                report["not_now"] = closed if closed and closed.startswith("first") else "someone still owes a reply"
            view.append(report)
        view += [{"id": move["id"], "does": move["does"], "can_ask_now": True} for move in moves
                 if move["id"] in ("WAIT", "UPDATE") or move["id"].startswith("ANSWER:")]
        return view

    def _report_case(self, tools) -> dict:
        view = self._pick_file(tools, "investigating", [], [])
        for key in ("checklist", "other_moves", "stage"):
            view.pop(key, None)
        view["found_so_far"] = [
            {"id": item["id"], "fact": item["fact"], "status": item["status"],
             **({"answer": item["value"]} if item.get("value") else {})}
            for item in self._checklist(tools) if item["status"] != "open"
        ]
        view["everything_said"] = [
            {"role": claim.role.value, "words": claim.statement.text} for claim in tools._claims()
        ]
        return view

    # The loop

    async def _steps(self, case, tools, stage) -> WakeOutcome:
        not_done: list[str] = []
        bad_picks = 0
        for _ in range(split.MAX_STEPS_PER_WAKE):
            if stage == "investigating":
                await self._run_checks(case, tools)
                if self._owed_an_answer(tools) and tools.wake.reason != "no_answer":
                    await self._wait(case, tools, "A reply to our question is still owed.")
                    return WakeOutcome(tools.finished or "stalled", None if tools.finished else "nothing_to_wait_for")
            moves = self._menu(tools, stage)
            chosen, why, pick = self._auto(tools, moves), "The list left one move.", None
            if chosen is None:
                pick = await self._call(tools, "pick", self._pick_file(tools, stage, moves, not_done))
                not_done = self._pick_problems(tools, stage, moves, pick)
                if not_done and bad_picks + 1 < MAX_PICK_TRIES:
                    bad_picks += 1
                    self._trace(case, "menu_refused", pick=pick.model_dump(mode="json"), problems=not_done)
                    continue
                chosen, why = (self._fallback(moves), "Fallback after refused picks.") if not_done else (
                    list(pick.moves), pick.why)
                pick = None if not_done else pick
            self._trace(case, "menu_step", stage=stage, menu=[move["id"] for move in moves], chosen=chosen,
                        why=why, picked_by="model" if pick else "code", thinking=pick.thinking if pick else None)
            not_done = await self._carry_out_moves(case, tools, moves, chosen, why, pick)
            bad_picks = 0
            if not_done:
                self._trace(case, "menu_result", refused=not_done)
            if tools.finished is not None:
                return WakeOutcome(tools.finished)
            if chosen == ["WAIT"]:
                return WakeOutcome("stalled", "nothing_to_wait_for")
        return WakeOutcome("stalled", "step_limit")

    async def _run_checks(self, case, tools) -> None:
        """Code looks up the tool items itself, once each."""
        checked = {event.data["tool"] for event in self._events(tools, "menu_check")}
        for item in items_for(self._reason(tools)):
            if item.get("tool") and item["tool"] not in checked:
                result, refused = await self._run(
                    tools, AgentAction(thought="menu", tool=split.CHECK_TOOLS[item["tool"]]))
                self._trace(case, "menu_check", tool=item["tool"], result=result, refused=refused)

    async def _wait(self, case, tools, why) -> list[str]:
        await self._send_confirmations(case, tools)
        _, refused = await self._run(tools, AgentAction(thought="menu", tool="wait", reason=why[:500]))
        return refused

    async def _carry_out_moves(self, case, tools, moves, chosen, why, pick) -> list[str]:
        first = chosen[0]
        if first == "WAIT":
            return await self._wait(case, tools, why)
        if first == "REPORT":
            await self._send_confirmations(case, tools)
            _, refused = await self._report(case, tools)
            return refused
        if first == "UPDATE" or first.startswith("ANSWER:"):
            role = CoordinationRole.BRANCH_MANAGER if first == "UPDATE" else CoordinationRole(first.split(":")[1])
            message = split.Message(role=role, holder_step=self._holder_step(tools, role.value),
                                    kind="manager_update" if first == "UPDATE" else "answer", need=pick.note)
            problems = await self._deliver(case, tools, message, why)
            if first == "UPDATE" and not problems:
                self._trace(case, "menu_update_sent")
            return problems
        by_id = {item["id"]: item for item in self._checklist(tools)}
        who = next(move["to"] for move in moves if move["id"] == first)
        points, kind, facts = [], "question", []
        for move_id in chosen:
            if move_id.startswith("FREE:"):
                points.append(split.Point(text=pick.free_question, purpose="cause"))
                facts.append(pick.free_question)
                continue
            item = by_id[move_id]
            way = item["stage"] == "way_forward"
            # The agent's own words for this case (owner, 2026-11-12); the item's wording if it gave none.
            text = next((w.text for w in (pick.words if pick else ()) if w.id == move_id), None) or item["ask"]
            points.append(split.Point(text=text, purpose="way_forward" if way else "cause",
                                      step=item.get("step") if way else None, item=item["id"]))
            facts.append(item["fact"])
            kind = "request" if item.get("kind") == "request" else kind
        message = split.Message(role=CoordinationRole(who), holder_step=self._holder_step(tools, who), kind=kind,
                                need="Find out: " + "; ".join(facts), share=None,
                                points=tuple(points))
        problems = await self._deliver(case, tools, message, why)
        if problems:
            return problems
        self._note_asked(tools, message)
        return await self._wait(case, tools, "question sent")


def menu_coordinator(store, messaging, company, policy, clock, *, actor_reference, calls,
                     limits, allowance, router=None):
    return split.SplitCoordinator(
        store,
        messaging,
        company,
        policy,
        lambda messenger: MenuAgent(store, messenger, company, policy, None, limits=limits,
                                    allowance=allowance, clock=clock, calls=calls),
        actor_reference=actor_reference,
        router=router,
        clock=clock,
        calls=calls,
        limits=limits,
        allowance=allowance,
    )


def live_menu_coordinator(agent_settings, store, messaging, company, policy, clock, actor_reference):
    """Luna for every call, as in the split."""
    from wasel_core.coordination.routing import ReplyRouter, RoutingDecision
    from wasel_runtime.coordination_agent import LiveCoordinationModel
    from wasel_runtime.geography.settings import load_geo_settings
    from wasel_runtime.geography.usage import UsageLedger

    luna = load_geo_settings(agent_settings)
    ledger = UsageLedger(luna.usage_ledger, luna.total_usage_usd)
    calls = MenuCalls({
        name: LiveCoordinationModel(luna, schema=schema.model_json_schema(), schema_name=f"menu_{name}")
        for name, schema in SCHEMAS.items()
    })
    router = ReplyRouter(
        LiveCoordinationModel(luna, schema=RoutingDecision.model_json_schema(),
                              schema_name="coordination_reply_route"),
        limits=luna.limits, allowance=ledger,
    )
    return menu_coordinator(store, messaging, company, policy, clock, actor_reference=actor_reference,
                            calls=calls, limits=luna.limits, allowance=ledger, router=router)

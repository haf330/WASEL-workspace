"""The menu design, as a test copy next to the split (owner, 2026-11-11).

Not product code. Code works out where the case stands from what the reply reader recorded and from
what was asked, and lists the moves allowed now. A model call only picks from that list. The writers,
the small readers, sending, confirmations, the report layout and everything after the report are the
split's, reused unchanged: this file imports `../split/split.py`.
"""

import json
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


# What the two changed model calls return


class ItemRead(Record):
    """A checklist item a reply answers, asked or volunteered; yes or no for a yes/no item."""

    id: str = Field(max_length=8)
    value: Literal["yes", "no"] | None = None
    # Zero-based source in this reply's `said`; older traces have no link.
    said_index: int | None = Field(default=None, ge=0)


class MenuReplyRead(Record):
    said: tuple[split.Said, ...] = ()
    replaces: tuple[str, ...] = ()
    points: tuple[split.PointRead, ...] = ()
    asks_us: str | None = Field(default=None, max_length=300)
    items: tuple[ItemRead, ...] = ()
    # Whether this reply says the delivery cannot happen on this outing, for them or for the customer.
    not_this_outing: bool | None = None


class Pick(Record):
    """The deciding call's whole output: which listed moves to take, and why."""

    why: str = Field(max_length=400)
    moves: tuple[str, ...] = Field(min_length=1, max_length=2)
    free_question: str | None = Field(default=None, max_length=split.POINT_LIMIT)
    note: str | None = Field(default=None, max_length=600)
    share: str | None = Field(default=None, max_length=400)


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
    items = list(CHECKLISTS["general"]) + list(listed.get("items", ())) + list(CHECKLISTS["way_forward"])
    return [{**item, "required": True} if item["id"] in extra else dict(item) for item in items]


class MenuAgent(split.SplitAgent):
    prompt_version = "coordination-menu-test"

    def _e8_source(self, tools):
        source = None
        for event in self._events(tools, "reply_read"):
            for item in event.data["read"].get("items") or ():
                if item["id"] == "E8" and (item.get("value") is not None or source is None):
                    source = (event.data, item)
        return source

    def _facts(self, tools) -> list[dict]:
        facts = super()._facts(tools)
        by_id = {fact["id"]: fact for fact in facts}
        for event in self._events(tools, "reply_read"):
            for item in event.data["read"].get("items") or ():
                target = item.get("replaces_fact") if item["id"] == "E8" else None
                if target in by_id:
                    # The split links all corrections to said[0]. E8 has an exact source.
                    by_id[target]["replaced_by"] = item["fact_id"]
        return facts

    def _accept_items(self, tools, read, offered, thread, role, holder_step):
        """Bind E8 to a literal reader entry; refresh only its explicit current correction."""
        facts = self._facts(tools)
        by_id = {fact["id"]: fact for fact in facts}
        source = self._e8_source(tools)
        protected = {item["fact_id"] for event in self._events(tools, "reply_read")
                     for item in event.data["read"].get("items") or ()
                     if item["id"] == "E8" and item.get("fact_id")}
        offset = 0
        for event in self._events(tools, "reply_read"):
            previous = event.data["read"]
            if any(item["id"] == "E8" and not item.get("fact_id") for item in previous.get("items") or ()):
                # Legacy records cannot identify which entry supplied E8. Do not guess.
                protected.update(f"F{offset + i + 1}" for i in range(len(previous["said"])))
            offset += len(previous["said"])
        accepted, corrected = [], set()
        yes_no = {item["id"] for item in offered if item.get("answer") == "yes_no"}
        ids = {item["id"] for item in offered}
        e8_count = sum(item["id"] == "E8" for item in read["items"])
        for item in read["items"]:
            if item["id"] not in ids:
                continue
            entry = {"id": item["id"], "value": item["value"] if item["id"] in yes_no else None}
            if item["id"] != "E8":
                accepted.append(entry)
                continue
            if e8_count != 1:
                continue
            index = item.get("said_index")
            linked = index is not None and index < len(read["said"]) and read["said"][index]["of"] == "self"
            if index is not None and not linked:
                continue
            if source and (source[0]["thread_id"] != thread or source[0]["role"] != role
                           or source[0].get("holder_step") != holder_step):
                continue
            if source and source[1].get("value") is not None:
                data, old = source
                target = old.get("fact_id")
                fact = by_id.get(target)
                if not (linked and entry["value"] is not None and fact and not fact["replaced_by"]
                        and target in read["replaces"] and data["thread_id"] == thread
                        and data["role"] == role and data.get("holder_step") == holder_step
                        and fact["of"] == "self"):
                    continue
                entry["replaces_fact"] = target
                corrected.add(target)
            if linked:
                entry["fact_id"] = f"F{len(facts) + index + 1}"
            accepted.append(entry)
        read["items"] = accepted
        # Keep invalid/stale E8 take-backs from changing facts while leaving the gate intact.
        # The unfiltered model result remains in the existing call trace.
        read["replaces"] = [target for target in read["replaces"]
                            if target not in protected or target in corrected]

    # What code holds: each item's state, from the reader's records and from what was asked

    def _item_reads(self, tools) -> dict:
        """Item id to its latest yes/no value (or None), for every item some reply answered."""
        answers: dict = {}
        for event in self._events(tools, "reply_read"):
            for item in event.data["read"].get("items") or ():
                answers[item["id"]] = item.get("value") or answers.get(item["id"])
        return answers

    def _not_this_outing(self, tools) -> bool:
        """Someone's latest word on it is that the delivery cannot happen on this outing."""
        latest: dict = {}
        for event in self._events(tools, "reply_read"):
            value = event.data["read"].get("not_this_outing")
            if value is not None:
                latest[event.data["thread_id"]] = value
        return any(latest.values())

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
        if tools is None:  # a projection of kept facts alone, with no case behind it (test_e8_corrections)
            return tuple(lines)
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

    async def _read_replies(self, tools) -> None:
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
            open_items = [item for item in self._checklist(tools)
                          if item["who"] == role.value and (item["status"] != "answered" or item["id"] == "E8")]
            e8 = self._e8_source(tools)
            content = {
                "from": role.value,
                "reply": message.text,
                "our_last_message_to_them": before[-1].request.text if before else None,
                "asked_points": [{"id": p["id"], "point": p["point"], "item": p.get("item")}
                                 for p in self._asked(tools)
                                 if p["thread_id"] == thread and p["state"] != "answered"],
                "items": [{"id": item["id"], "fact": item["fact"], "answer": item.get("answer", "text")}
                          for item in open_items],
                "their_earlier_entries": [{"id": f["id"], "said": f["text"], "of": f["of"]} for f in self._facts(tools)
                                          if f["thread_id"] == thread and not f["replaced_by"]],
                "recorded_e8": {"value": e8[1].get("value"), "entry_id": e8[1].get("fact_id")}
                               if e8 and e8[0]["thread_id"] == thread else None,
            }
            result = await self._call(tools, "read_reply", content)
            read = result.model_dump(mode="json")
            known = {p["id"] for p in content["asked_points"]}
            read["points"] = [p for p in read["points"] if p["id"] in known]
            self._accept_items(tools, read, open_items, thread, role.value, steps.get(thread))
            self._trace(tools.case, "reply_read", message_id=str(message.message_id), thread_id=thread,
                        role=role.value, holder_step=steps.get(thread), read=read)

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
        return bool(marks) and any(e.recorded_at > max(marks) and e.data["read"]["said"]
                                   for e in self._events(tools, "reply_read"))

    def _menu(self, tools, stage) -> list[dict]:
        """The moves allowed now. Every rule on what may be asked, and when, lives here."""
        moves = [{"id": f"ANSWER:{asking['from']}", "to": asking["from"],
                  "does": f"Answer what the {asking['from']} asked: {asking['question']}"}
                 for asking in self._questions_to_us(tools)
                 if self._free_to_ask(tools, asking["from"]) or stage != "investigating"]
        if stage != "investigating":
            if self._news_for_manager(tools):
                moves.append({"id": "UPDATE", "does": "Pass a new fact on to the Branch Manager"})
            return moves + [{"id": "WAIT", "does": "Nothing to do now"}]
        items = self._checklist(tools)
        values = self._item_reads(tools)
        ready = not any(item.get("required") and item["status"] not in COVERED for item in items)
        outing_open = ready and values.get("E4") != "no" and not self._not_this_outing(tools)
        for item in items:
            if item.get("tool") or item["status"] not in ASKABLE or not self._free_to_ask(tools, item["who"]):
                continue
            if item["stage"] == "way_forward" and not outing_open:
                continue
            moves.append({"id": item["id"], "to": item["who"], "does": f"Ask the {item['who']}: {item['fact']}",
                          "required": bool(item.get("required")), "about": item["stage"]})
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

    def _pick_problems(self, moves, pick) -> list[str]:
        by_id = {move["id"]: move for move in moves}
        unknown = [chosen for chosen in pick.moves if chosen not in by_id]
        if unknown:
            return [f"{', '.join(unknown)} is not on the list. Choose only ids from `menu`."]
        chosen = [by_id[i] for i in pick.moves]
        problems = []
        if len(chosen) == 2:
            if any(move["id"] in ALONE or move["id"].startswith("ANSWER:") for move in chosen):
                problems.append("REPORT, WAIT, UPDATE and ANSWER are taken alone.")
            elif chosen[0]["to"] != chosen[1]["to"]:
                problems.append("Two moves in one message must go to the same person.")
            if len(set(pick.moves)) == 1 or all(move["id"].startswith("FREE:") for move in chosen):
                problems.append("Choose two different moves, and at most one free question.")
        must = [move["id"] for move in moves if move.get("required")]
        if must and not any(i in must for i in pick.moves):
            problems.append(f"Required items are still open: include one of {', '.join(must)}.")
        if any(i.startswith("FREE:") for i in pick.moves):
            text = pick.free_question or ""
            if not text.strip():
                problems.append("A free question needs its words in free_question.")
            elif " and " in f" {text.lower()} " or text.count(",") >= 2:
                problems.append("free_question holds several things. Ask one thing, in a few words.")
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
        view["found_so_far"] = [
            {"id": item["id"], "fact": item["fact"], "status": item["status"],
             **({"answer": item["value"]} if item.get("value") else {})}
            for item in self._checklist(tools) if item["status"] != "open"
        ]
        view["tool_results"] = {e.data["tool"]: e.data["result"] for e in self._events(tools, "menu_check")}
        view["earlier_moves"] = [{"chosen": e.data["chosen"], "why": e.data["why"]}
                                 for e in self._events(tools, "menu_step")]
        view["menu"] = moves
        if not_done:
            view["not_done"] = not_done
        return view

    def _report_case(self, tools) -> dict:
        view = self._pick_file(tools, "investigating", [], [])
        for key in ("menu", "stage"):
            view.pop(key, None)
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
                not_done = self._pick_problems(moves, pick)
                if not_done and bad_picks + 1 < MAX_PICK_TRIES:
                    bad_picks += 1
                    self._trace(case, "menu_refused", pick=pick.model_dump(mode="json"), problems=not_done)
                    continue
                chosen, why = (self._fallback(moves), "Fallback after refused picks.") if not_done else (
                    list(pick.moves), pick.why)
                pick = None if not_done else pick
            self._trace(case, "menu_step", stage=stage, menu=[move["id"] for move in moves], chosen=chosen,
                        why=why, picked_by="model" if pick else "code")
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
            points.append(split.Point(text=item["ask"], purpose="way_forward" if way else "cause",
                                      step=item.get("step") if way else None, item=item["id"]))
            facts.append(item["fact"])
            kind = "request" if item.get("kind") == "request" else kind
        message = split.Message(role=CoordinationRole(who), holder_step=self._holder_step(tools, who), kind=kind,
                                need="Find out: " + "; ".join(facts), share=pick.share if pick else None,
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

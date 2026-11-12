# Open design test copy

Built on 2026-11-12 at the owner's request, after R115. Not product code: the application is unchanged. It sits next to the
split and the menu copy, which stay as they are, and imports both.

**Idea.** The earlier split shape (decider, message writer, report writer), without code steering the decider. Its prompt
states the goal (resolve the problem on this trip, or report what happened and why, where this trip stands and what the
Branch Manager needs to arrange the next step), whom it can reach, what it can and cannot do, how to think about a case,
and the alternatives when something blocks the delivery. It keeps a full case `record` at every step, and thinks first.

**Calls.** `decide` (this folder's prompt), `write_message` (the split's), `write_report` (this folder's), and the split's
small readers for confirmations, the manager's decision and follow-through. There is no reply reader: the decider reads
the messages itself. All on Luna.

**Tools the decider can call.** `order_details`, `earlier_cases`, `order_steps`, and `checklist`: the menu copy's draft
checklist as help (what is often worth finding out for this reason, common causes, what a delivery on this trip needs),
with no statuses and no rules.

**What code still does.** Sends each person the order details to confirm with the first message to them; keeps each
reply word for word for the report; everything after the report (the split's). Safety checks only: the application's
checks on every message (order number, never another order, never the manager's words, English and Arabic when the
language is unknown, nothing sent if the order changed), one message per person per wake, never the exact same words
twice, a question held while that same person still owes a reply, and the application's rule that a report waits while
someone owes a reply unless their silence deadline passed. A refused action is told back to the decider with the reason.
After the report, only telling and waiting. Eight steps per wake at most.

**Defaults taken, for the owner to confirm** (2026-11-12): safety checks only in code (no waiting rule, no checklist
gates); the checklist as a tool.

```bash
uv run --project WASEL python experiments/coordination-play/play.py start no-answer-bad-hour --agent open --change "Why."
```

```bash
uv run --project WASEL pytest experiments/coordination-chain/open/test_open.py -q
```

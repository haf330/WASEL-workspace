# Coordination agent tools redesign — plan, 2026-11-22

**Approved** (owner, 2026-11-22: "Approve all nine"): T1–T9 as recommended. Recorded as M157 in
`stage4_coordination_discussion.md`.

**Built offline, 2026-11-22** (app `e3fcb53`, behind `coordination_memory = "points"`; 2,743
tests pass; 22 new tests in `test_investigation_tools.py`, the 13 points tests moved to the new
decision form). Not run on a live model (owner: "do not go for live testing yet"). Departures:
- `ask` keeps an optional `holder_step` (orders with several holders), and a branch-staff
  question on a cancellation still names its custody gap (M94). `request_call` always goes to
  the driver.
- At the case limit of 8 questions, asking leaves the list and the decider reports; the hand to
  staff on an ask past 8 stays only as a backstop.
- "Wait for a reply" is also offered while the manager's decision or the decided step is
  awaited, while an agreed step is watched, or when the case is flagged (what the wait tool
  itself waits on), not only while a person owes a reply.
- In `decided`, "report to the manager" is offered when the driver's early reply changes the
  approved plan (as before); the old "cite it in a said note" check goes with the notes.
- A decision that names a tool not offered is sent back with a short reason, as other schema
  errors are.

Owner, 2026-11-22, after the C5 Agent Tools review (6 out of 10): "Yes, plan it". This follows the
memory redesign (M156, built offline behind `coordination_memory = "points"`) and fits with it.

## Why

What C5 asks for, and where we stand:

| C5 asks for | We have |
| --- | --- |
| Single-purpose tools with their own description and typed arguments | One decision form with `next` plus optional `ask`, `tell`, `check`, `closing`, `handoff` and `agreement` parts; the model rewrites its notes, readings and thinking each time |
| Minimal parameters | `ask` needs recipient, kind, topic, text, 2–3 likely answers (each with what it changes and how), the holder's step and the point |
| No overlapping tools | `check order_steps` repeats steps already shown; `wait`, `quiet_wait` and `handoff` blur; `tell` to the manager overlaps `report` |
| Pick the right tool, not be punished for the wrong one | Every action is offered in every stage; code refuses the wrong ones afterwards (each refusal is a wasted paid call) |
| The result goes back to the model | A success returns nothing explicit; only refusals come back, as text |

What stays: at-most-once sending, one open question per person, close only on a newer company
step or the manager's exact words, logging, the failure catalogue, and the writers and readers
that code calls (report, message, decision, memory). MCP is not needed.

**Model client.** Our model client uses structured JSON answers (`response_format` with a
schema), not native function calling. No part of WASEL uses provider tool calls today.

## Choices

**T1 — Tool form.** *Recommended:* each decision is "thinking + one action". The action is chosen
from a list of separate tool shapes, each with its own short description and only its own fields
(a tagged list in the JSON schema the model already answers in). No new model client is needed,
and code still checks every action. *Alternative:* native function calling through OpenRouter. It
is closer to C5's textbook loop, but needs new client code and changes how retries and
corrections work, for the same benefit.

**T2 — Only the tools the stage allows.** *Recommended:* code builds the list per stage:

| Stage | Tools offered |
| --- | --- |
| investigating | read order details, read earlier cases, read the transcript (points), ask, request a call, answer a person, report to the manager, watch an agreed step (delay), wait for a reply, hand to staff, close on a company step |
| report with the manager / decided | update the manager, answer a person, wait for a reply, hand to staff |
| manager task | ask (the person the manager named), update the manager, wait, hand to staff |
| following up | read order details, ask, answer a person, report to the manager, wait, hand to staff, close on a company step |

With the points memory, "ask" and "request a call" leave the list once there is enough to act,
and when the person has used their 3 rounds. "Wait for a reply" is offered only while a reply is
owed. Rules that depend on values, such as quotes or message numbers, are still checked by code.

**T3 — Lighter `ask`.** *Recommended:* `to`, `point`, `question` (at most 160 characters) and two
likely answers, each with only what it would change (cause, report, manager decision or
nothing). The `how` text, `about` and `kind` are dropped: requesting a call becomes its own tool,
and the point says what the question is about. This keeps your 13 Nov rule (think about what
each answer would change before asking) in a lighter form. *Alternative:* keep the likely answers
as they are.

**T4 — No overlapping tools.**
- The company steps in the case file are always read fresh at each wake (they already are), so
  `check order_steps` goes; "read order details" and "read earlier cases" stay.
- `wait`, `quiet_wait` and `handoff` become "wait for a reply" (only while one is owed), "watch an
  agreed step" (delay, with the agreed step and quotes), and "hand to staff" (with the issue).
- `tell` splits into "answer a person" (merchant, holder, staff) and "update the manager" (only
  after the report). `report` becomes "report to the manager".

**T5 — Every action returns its result.** *Recommended:* the next decision sees
`last_action: {tool, outcome: done | refused | waiting, code, detail, message}`. Examples: "sent
as message 7", or refused with code `point_settled` and the quote. Refusal codes are fixed names,
added to the failure catalogue, so Insights can count which refusals happen most.

**T6 — The decision carries no memory writing.** With the points memory, each decision is
thinking plus one action. The notes and question readings the decider rewrites today go away;
the memory writer and the points hold what is known. The report writer reads the points, the
quotes and the messages instead of the notes. *Alternative:* keep the notes alongside the points
(bigger answers, two memories that can disagree).

**T7 — Tool versions.** *Recommended:* the tool list (each tool's schema and description) gets
its own hash. It is part of the prompt version and the release fingerprint, and recorded on each
traced decision, so a tool change shows on its own.

**T8 — How it is introduced.** *Recommended:* the new tools come with the points memory, under
the same `coordination_memory = "points"` setting (default off). The two depend on each other:
the lighter ask names a point, and T6 needs the points. That makes one new design to compare
with the old one, not four combinations. Built and tested offline first; no live run until you
say so.

**T9 — Not now.** MCP (our tools are internal to one app), native function calling (T1's
alternative), and new data tools (none is missing for the stories we have).

## Cost and size

**Building:** free (offline tests with scripted models).

**Running:** each decision's answer gets shorter (no notes or readings to rewrite; a lighter ask),
and refused actions should mostly disappear. Live comparison later, on your go-ahead, together
with the memory redesign: about USD 0.30 for the failed stories, then about USD 0.60 for all 23.

## Risks

- **The report loses detail** when it reads points instead of notes. Mitigations: the quotes are
  exact; the report writer still gets the full messages; the scorecard's `must_say` checks catch
  gaps.
- **A stage list hides a tool the case really needs.** "Hand to staff" is always offered; a
  missing tool shows up as a handoff, not a silent failure.
- **Model handling of a tagged list.** Luna answers structured output well today; an offline schema
  test and the live comparison check it.

## How it is tested

- Offline: each stage offers exactly its tools; a tool not offered is impossible in the schema;
  every action returns its result; refusal codes are in the failure catalogue; the report from
  points covers every report part; the tool-list hash changes when a tool changes.
- The existing 132 investigator tests keep passing with the setting off.
- Live, later and only with your go-ahead: the same stories as the memory redesign.

## Files a build would reserve (for later)

App:
- `wasel_core/coordination/investigation/agent.py` (tool shapes, stage lists, results);
- a new `investigation/actions.py` (the tool shapes and stage lists);
- `prompts/decide.md` and `decide_points.md` (tool descriptions);
- `prompts/write_report.md` (reads points);
- `points.py`, `failures.py` (refusal codes), `version.py`;
- their tests, `docs/coordination.md`, `README.md`.

Workspace: a decision ledger entry, the plan status, the progress dashboard.

## Choices to approve

| | Choice | Recommended |
| --- | --- | --- |
| T1 | Tool form | Thinking + one action from separate tool shapes, in the existing structured answer |
| T2 | Tools per stage | Code offers only the tools the stage allows |
| T3 | Lighter `ask` | `to`, `point`, `question`, two likely answers with what each changes |
| T4 | No overlaps | Drop `check order_steps`; clear wait / watch / hand-to-staff; split tell into answer a person and update the manager |
| T5 | Action results | Every action returns done, refused or waiting, with a fixed code |
| T6 | Memory writing | Not in the decision; points hold it; the report reads points and messages |
| T7 | Tool versions | A hash of the tool list in the prompt version and fingerprint |
| T8 | Introduction | With the points memory, same setting, offline first |
| T9 | Not now | MCP, native function calling, new data tools |

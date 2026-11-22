# Coordination agent memory redesign — plan, 2026-11-22

**Approved** (owner, 2026-11-22): AM1–AM9 as recommended ("agreed" AM9, "Approve AM4" with
3 rounds per person and a safety stop at 8 per case, "Approve the six"). Recorded as M156 in
`stage4_coordination_discussion.md`.

**Built 2026-11-22, offline only** (owner: "yes build but do not go for live testing yet"; app
`3ff8392`, 2,718 pass). Departures from the plan:
- "answered" and "settled" are one state (`settled`).
- The core points are: cancellation A1 holder's account, A2 why delivery failed, A3 the
  customer's account, A4 this trip; delay A1, A2, and A5 the holder's next step. A6 (the next
  delivery limit) and the playbook's tests are optional. Why delivery failed is a core point, so
  a reply that only repeats the recorded reason still allows probing.
- The decider still writes its notes (the report writer reads them). The view keeps them and
  adds the points; the messages are trimmed to the newest six plus those open points cite.
- Rounds are counted by the role the question finally went to.
- The safety stop flags the case `question_limit` (new failure code).
Not done: any live run; the report writer does not read the points yet.

Owner, 2026-11-22: "this is the time for the redesign and improvements of the agent", then a
read-through from the root, a review against the course chapter C6 Agent Memory ("are we good
practitioners of memory or not?": 5 out of 10), and "Yes, plan it".

## Why

**Measured** (`experiments/scorecard/runs/2026-11-22-measure.md`, one try each): 13 of 23 stories
failed. 10 failed by asking the same person too often. 4 "solve it yourself" stories went to the
manager instead of watching and closing. 2 stalled after a vague answer.

**Seen in the code:**
- Every decision rebuilds the whole case file: about 5,300 fixed tokens plus a file that grew from
  2,200 to 7,700 tokens over 26 decisions in one case.
- What is settled lives only in the decider's own notes and "known / partial" readings. These are
  re-judged on every call and checked by nothing.
- The per-person question cap is 50, so in practice there is none ("no limit for now", owner,
  2026-11-04). The rules "do not rephrase an answered question" and "one follow-up per open point"
  are only instructions.

**C6's verdict on this:** good persistence; weak state; no selection, summarising or verification.
"Feeding it an ever-growing raw log of events on every run is not the answer, curated memory is."

## What stays

The memory that code already keeps is good and stays as it is:
- every message (in and out), saved and numbered;
- each reply saved as an attributed claim (M14);
- company steps and lookup results;
- the questions sent, and whether a reply came;
- deadlines, reports and decisions.

Also unchanged: routing, reminders and silence rules, the details check, the writers and readers,
the report and decision flow, the stories and their approved endings. This builds on M55 ("code
does the routine reads, claims and comparisons"). It does not reuse the frozen
`coordination-facts` contract (Moustafa's folder, "no demonstrated unmet need", 2026-11-12). The
repeated questions are now that need, but this design is narrower: points, not a full fact model.

## The design: four tiers of memory

**1. Record (unchanged).** Everything that happened, kept by code. This is the source of truth
for reports, audit and staff.

**2. Case points: a structured case state.** A short list of the facts this case needs. Each
point has a state:

| State | Meaning |
| --- | --- |
| open | not yet asked |
| asked | asked of someone, with the question id; waiting |
| answered | a reply addresses it: an exact quote and its message number |
| vague | a reply touches it but does not answer it (a bare "ok", an open "tomorrow") |
| disputed | two first-hand accounts differ |
| unavailable | the person who could know said they do not, or nobody reachable can know |
| settled | answered, and not changed by later messages |

The points come from what the report must cover: the holder's own account, the customer's
account, why delivery failed, whether this trip is possible, any limit for the next delivery,
any agreed next step. They also come from the playbook's tests for the case's reason, such as
which number was called, or whether the parcel is with the driver now.

**3. A memory writer.** After each reply, one small model call updates the points touched by that
reply. It sees only the open points, the question that was asked and the new reply. Code checks
what it writes:
- each quote must be found word for word in the cited message;
- a point may only move forward (open → asked → answered or vague → settled), unless a newer
  message is cited.

This is C6's Memory Writer, kept apart from the decider.

**4. A working view for the decider.** Instead of the whole file, the decider gets:
- the points table: open points in full, settled points one line each with their quote;
- the messages since its last decision, plus the messages that open points cite;
- the playbook, rules card and role limits (unchanged).

The full transcript stays one lookup away (`check: transcript`), the way MemGPT pulls old memory
back when it is needed.

**Guards in code**
- Every `ask` must name the open point it serves.
- Code refuses a question on a point that is settled or unavailable.
- Each point gets at most one follow-up to the same person.
- When every point needed for the next decision is settled, unavailable or disputed, code refuses
  any further `ask`: the decider must report, quietly watch an agreed step, or close. This is the
  "enough to act" test the "solve it yourself" stories need.

## Choices

**AM1 — Where points come from.** *Recommended:* a fixed list per case kind (the report topics,
plus the playbook's tests for the recorded reason), drawn up by code when the case opens.
*Alternative:* the model proposes the points (more flexible, but the list itself becomes
unchecked memory again).

**AM2 — Who writes memory.** *Recommended:* one small model call per reply (Luna, low reasoning),
checked by code as above. *Alternatives:* code-only rules (too weak for free text), or the decider
writes it as today (the cause of the problem).

**AM3 — Settled is locked.** *Recommended:* a settled point reopens only when a newer message is
cited that changes it. The decider can ask to reopen it, but must cite that message.

**AM4 — Question limits in code.** *Recommended:* a question must name an open point; at most one
follow-up per point per person; at most 3 questions per person before the report, after which
the point is marked unavailable and goes into the report. Revises "no limit for now"
(2026-11-04). *Alternative:* point guards only, with no per-person cap.
*Per person or per case (owner asked, 2026-11-22).* Recommended: **per person**, because that
is where the burden lands (one driver getting six questions). It also matches the approved
story budgets (driver 2–3, merchant 1–2, staff 2), and a case with more people does not starve
one person to question another. A per-case limit would force those trade-offs. The point guards
already bound the case as a whole (each point is asked once, plus one follow-up). On top of
that, a per-case safety stop: 8 questions in all before the report hands the case to staff, as
a runaway guard rather than a working limit. The manager is not counted: reports and manager
tasks follow their own rules.
*Rounds, not one message (owner asked, 2026-11-22).* "3 questions" means up to three separate
messages to that person, each asking one thing, as today: one question per message and one open
question per person at a time. The details check in the first message, reminders after silence,
and plain thanks or updates do not count.

**AM5 — Working view.** *Recommended:* points table, plus new messages, plus messages cited by
open points; the full transcript only by lookup. *Alternative:* keep the full transcript but put
the points table first (smaller change, less saving).

**AM6 — "Enough to act" in code.** *Recommended:* yes, as above. *Alternative:* tell the decider
which points are done and leave the choice to it.

**AM7 — Vague answers.** *Recommended:* "vague" allows one follow-up that names what is missing.
If the next answer is still vague, the point becomes unavailable ("said 'tomorrow' without a
time") and the case moves on.

**AM8 — How it is introduced.** *Recommended:* on `main`, behind a setting
(`coordination.memory = "points"`, default off), so the old and new designs run on the same
stories. The new one becomes the default only when it scores better. No branch.

**AM9 — Memory across cases** (C6's episodic memory and reflection: lessons about people and
kinds of cases). *Recommended:* not now; a separate plan later, with your rules on what may be
remembered and for how long.

## Cost and size

**Building:** free (offline tests).

**Running:** one extra small call per reply (about 2,000 tokens). The decider's input drops from
up to 13,000 to about 7,000 tokens, and fewer questions mean fewer wakes. We expect a cheaper case
overall; the reruns will measure it.

**Checks (paid, each run with your go-ahead):**
- the 13 failed stories, one try each: about USD 0.30;
- then all 23, old and new design side by side: about USD 0.60 for the new one;
- graded wording on the quick set if wanted: about USD 0.45.

## Risks

- **The writer marks something settled too early**, so the agent stops asking. Mitigations: an
  exact quote is required; the reopen rule (AM3); the scorecard's "first asked", "ending" and
  `min_questions` checks catch it.
- **A fixed point list misses a case-specific fact.** Mitigation: the decider may add a point with
  a reason, which is traced. AM1 decides how freely.
- **Fewer questions, thinner reports.** The report writer still reads the full record, and points
  marked unavailable go into the report as unknown, with who could know.

## How it is tested

- Offline tests: each guard; the writer's checks (quote not found, moving backward without a
  newer message); the "enough to act" refusal; the working view's size.
- Replays of today's failed transcripts as offline fixtures where possible.
- Then the paid reruns above, compared with `2026-11-22-measure.md`. Success means: question
  budgets kept in most stories, "self" stories watch and close, vague answers asked once more and
  then moved on, and no new failures in the 10 stories that passed.

## Files a build would reserve (for later)

App:
- `wasel_core/coordination/investigation/agent.py` (working view, guards);
- a new `investigation/points.py` (point list, writer checks, "enough to act");
- a new prompt `prompts/write_memory.md`;
- `prompts/decide.md` (asks name a point; the points view);
- `base.py` (the per-person cap);
- `wasel_core/memory/coordination.py` (point storage, as trace events or a small table);
- settings, their tests, `README.md`.

Workspace: decision ledger entries in `stage4_coordination_discussion.md`, the plan status and
the run write-ups.

## Choices to approve

| | Choice | Recommended |
| --- | --- | --- |
| AM1 | Where points come from | Fixed list per case kind (report topics + playbook tests), by code |
| AM2 | Who writes memory | A small model call per reply, checked by code |
| AM3 | Settled points | Locked; reopen only by citing a newer message |
| AM4 | Question limits | Ask names an open point; one follow-up per point; 3 per person before the report; safety stop at 8 per case |
| AM5 | Decider's view | Points table + new messages + cited messages; full transcript by lookup |
| AM6 | "Enough to act" | In code: no more asks once the needed points are done |
| AM7 | Vague answers | One follow-up, then marked unavailable |
| AM8 | Introduction | Behind a setting on `main`, old and new compared on the same stories |
| AM9 | Cross-case memory | Not now; separate plan later |

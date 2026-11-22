# Staff actions on the case page — plan, 2026-11-22

**Status:** S1–S9 accepted 2026-11-22 (owner, Moustafa's session: "Yes, all nine"); S5 (b) is
M155. Step 1 is being built. Settled with them (the review note's four gaps):
- Hand back takes an optional short note, saved as an attributed staff claim (M14), not a fact.
- Replies that arrive while a case is held are saved and show on the case; the case stays in
  "needs you"; the agent takes no step until hand back.
- Revised 2026-11-22 (owner, "Yes, fix both", after the second review): at hand back only
  missed reminders are dropped; every other missed check runs as usual. Original wording:
  at hand back, checks that fell due during the hold are dropped and listed on the timeline,
  except that a missed "manager has not answered" check still raises its flag (it sends
  nothing). One fresh agent check then runs at once (a normal, paid agent wake).
- A hold older than 2 hours is flagged "held too long" (owner, revised from 3 hours the same day).
- After a staff-recorded decision the agent wakes at once to tell people, or at hand back when
  the case is held. A phone decision shows as "said by phone, recorded by (name)".

Owner, 2026-11-20 (`implementation_plan.md`, "Operations dashboard direction"), "yes that is
right": the case page gets logged actions: take over / hand back, send as staff, check now,
re-send the report, record the manager's decision for them, change the next check, close with a
reason or clear a flag. Also accepted on 2026-11-20 ("Add my top picks"): a short handover
summary when staff take over. Owner, 2026-11-22: "go ahead" (plan them).

## Step 1 result — 2026-11-22 (Moustafa's session)

Built in app `dacfd60` (`wasel_runtime/case_actions.py`): take over / hand back with the handover
summary, clear the flag, move the next check, close with a reason, record the manager's decision.
Differences from the text below: a hold is read from the latest take-over/hand-back action, not
saved in `controls.py`; the hand back note is a trace record shown to the agent as `staff_notes`
(the claim record only allows case roles); "move the next check" refuses when no check is
pending; a decision can be recorded only after the report reached the manager. 2,677 pass, the same 2 fail as before. One
live run (USD 0.006). Step 2 is not built.

**Fixes after the second review (2026-11-22, owner: "Yes, fix both").**
`experiments/reviews/2026-11-22-staff-plan-review.md` points 1 and 2, app `fd9b137`: hand back drops
only missed reminders (a missed silence, follow-through, decided-step or manager check moves the
case on, so it now runs as usual); "move the next check" moves a person's reminder and final
check together and applies the night rule. Points 3–5 are for step 2 and are now settled below.

## Step 2: review points 3–5 settled — 2026-11-22 (Moustafa's session)

Checked against app `b951428`. Already fixed in app `01ac613`: a plain reply during a hold is no
longer filed under the person's other open case (held cases count as waiting), and a watched
decision closes on a new company step whatever woke the case (point 5's main risk). Staff
actions already wake the agent through a scheduled wake, not inside the operations lock.

Owner choices (Moustafa, 2026-11-22, all three as recommended):
- **S10, staff message to a busy merchant:** it waits like the agent's messages (CR4 unchanged),
  and the case page says plainly "Waiting: the merchant is placing an order" until it is sent.
- **S11, stale report:** "Re-send the report" re-reads the order first and refuses when a newer
  company step or a newer case reply exists: "The report is out of date: use Check now so the
  agent reports again."
- **S12, Check now limit:** refused while a wake is queued or running on the case, and at most
  once every 10 minutes per case.

Routine, decided from the evidence (no owner choice needed):
- Staff messages are tagged (a `staff:` key) so message-rule checks, "Quality on real cases",
  ratings and Langfuse scores skip them; they show in the timeline as "Staff (name) → role".
- "Re-send the report" refuses while the report's first send is still listed as unsent and points
  to the existing "Resend once" (one path for unsent messages, so no double send).
- "Check now" schedules a wake due now with its own wake reason, like hand back.

Build outline (offline first, scripted models and the pretend channel): one test per rule above
fails before the change; then the three actions in `case_actions.py` and `case_pages.py`; then
`README.md`, the dashboard item and the handoff. Known limit: in the points design, a staff
question is not an agent question, so a reply to it is not counted against a point. Before
building, check that no one has reserved the coordination files it touches.

**Step 2 result (2026-11-22, Moustafa's session).** Built in app `f027aa5` as settled above:
send as staff, re-send the report, check now. 7 new tests fail before the change; full suite
2,793 pass; browser-checked with invented data. Offline only (S8); no live run.

## What is there today

- The case page (`case_pages.py`) can be read and rated. It has no case actions.
- The operations page already has recorded actions: resend once or mark as sent for a case
  message that may not have arrived (G3–G7), pause and hand back one *person* (shared number,
  P10), mark broken rules as reviewed, and the agent switches. Each is saved in
  `operations_actions` with the typed name and the time; the name is a record, not a sign-in
  (G1, G2: this machine only).
- The store can already: close a case (`close_case`, which cancels its pending checks), clear a
  flag (`clear_flag`), schedule and cancel checks (`schedule_deadline`, `cancel_deadline`),
  and decide a report (`decide_proposal`). Deciding a report needs the manager's own message
  (M12, M33: silence is never agreement, and every decision cites the manager's words).
- The agent's wake can already be refused through the `may_act` gate (used by the switches).

## The actions

Each action is a small form on the case page with a "Your name" field, recorded once (a fresh
action id per form, as today), written to the case's timeline and to "What is happening", and
counted as "a person stepped in" for the streak. All are refused on a closed case.

| Action | What it does | Sends a message? | Model call? |
| --- | --- | --- | --- |
| **Take over** | The agent takes no step on this case until handed back. The case shows in "needs you" as "Held by staff (name)". A handover summary appears at the top of the page. | No | No |
| **Hand back** | The agent may act again; its next due check runs as usual. | No | No |
| **Send as staff** | Staff write a message to one person on the case (merchant, driver, branch staff, manager). It goes through the same safe sending as the agent's messages and shows in the timeline as "Staff (name) → Merchant". | Yes | No |
| **Re-send the report** | Sends the latest report to the Branch Manager again; its reply reminder starts again, as after a first send (G7). | Yes | No |
| **Record the manager's decision** | Accept or reject the pending report, citing the manager's words (S5). The agent then carries out the decision as it does today. | No (the agent may send next) | Later, when the agent acts |
| **Change the next check** | Move the earliest pending check to a new time. | No | No |
| **Check now** | Wake the agent on this case now. | Maybe | **Yes, paid** |
| **Close with a reason** | Closes the case with the typed reason; pending checks are cancelled. | No | No |
| **Clear a flag** | Removes the flag; the case leaves "needs you" if nothing else keeps it there. | No | No |

## Choices to settle

**S1 — Build order.** *Recommended:* two steps. Step 1, actions that send nothing: take over and
hand back with the handover summary, clear a flag, change the next check, close with a reason,
record the manager's decision. Step 2, actions that send or call the model: send as staff,
re-send the report, check now. *Alternative:* all at once.

**S2 — What "take over" holds.** *Recommended:* the case only. The agent takes no step on it
(the existing `may_act` gate refuses its wakes), and its checks still fall due but do nothing
until hand-back. Other cases with the same people carry on. *Alternative:* pause the person
(the existing shared-number pause), which also stops the agent in all of that person's other
conversations.

**S3 — Who may send as staff.** *Recommended:* only while the case is taken over, so staff and
the agent never talk over each other. The message goes to one person on the case, starts no
reply reminder (staff own the case while it is held), and the agent sees it in its case file
after hand-back. *Alternative:* any time, with the agent told at its next wake.

**S4 — Re-send the report.** *Recommended:* allowed while a report waits for the manager, at
most once an hour, recorded; the reply reminder and silence clock start again from the re-send.

**S5 — Recording the manager's decision.** This touches M12/M33 (every decision cites the
manager's own words). *Recommended:* two ways, both citing words. (a) Pick the manager's message
from the case (for when the manager answered and the agent did not take it as a decision). (b)
Type the manager's words when the answer came another way, such as a phone call; recorded as
"told to (name) by phone", with the typed words. Way (b) is a revision of M12/M33's evidence
rule (words heard, not a saved message); it needs your yes. *Alternative:* only way (a).

**S6 — Change the next check.** *Recommended:* any future time within 7 days, in Beirut time.
The existing working-hours rule still applies when the check would send a message. Recorded with
the old and new times.

**S7 — Close with a reason.** *Recommended:* a reason of at least 10 characters is required;
nothing is sent to anyone (staff tell people themselves); pending checks are cancelled.
*Alternative:* the agent sends a short closing note to the people still waiting.

**S8 — Check now.** *Recommended:* build it, shown only when the agent is switched on for the
merchant and the case is not taken over, with its cost noted next to the button. Test offline
only (scripted model) until there is budget for paid runs.

**S9 — Handover summary.** *Recommended:* built from saved records, no model: stage, who is
waiting and since when, the last message each way, open questions, the report and decision if
any, and the next check. Shown at the top of the case page while the case is taken over.
*Alternative:* a model-written summary (paid, more natural, less predictable).

## Safety and limits

- Same access as today: this machine only, the page token on every form, the same-origin check.
  The typed name is a record, not proof of who acted.
- Each action takes the case's lock, so it never runs at the same moment as an agent wake on that
  case; a wake that started first finishes, then the action applies.
- Nothing is resent or woken automatically by these actions except where the table says so.
- No change to what the agent decides; only what staff may do around it.

## How it is tested

- Python tests for each action: the recorded row, the timeline entry, refusals (closed case,
  not taken over, too soon to re-send, bad time), and that a held case's wake does nothing.
- "Check now" and "send as staff" with the scripted model and the pretend channel only.
- Browser check of the forms at desktop and phone width with the demo data.
- No paid runs (no budget). Real messaging stays unverified until Frinzo answers (T009).

## Files a build would reserve (for later)

App: `case_pages.py`, `case_views.py`, `operations.py` (new actions), `http.py`,
`wasel_core/coordination/agent.py` (hold gate and staff send), `wasel_core/memory/coordination.py`
(staff-recorded decision, if S5 (b) is accepted), `controls.py` (the case hold), their tests,
`README.md`. Reserved when the build is approved.

## Choices to approve

| | Choice | Recommended |
| --- | --- | --- |
| S1 | Build order | Step 1 sends nothing; step 2 sends or calls the model |
| S2 | Take over holds | This case only, through the existing agent gate |
| S3 | Send as staff | Only while taken over; no reply reminder |
| S4 | Re-send the report | While a report waits; at most once an hour; reminder restarts |
| S5 | Manager's decision | Pick the manager's message, or type words heard by phone (revises M12/M33) |
| S6 | Change the next check | Any future time within 7 days, Beirut time |
| S7 | Close | Reason required; nothing sent; checks cancelled |
| S8 | Check now | Build it, paid, tested offline only for now |
| S9 | Handover summary | From saved records, no model |
| S10 | Staff message to a busy merchant | Waits like the agent's, shown as waiting (owner, 2026-11-22) |
| S11 | Stale report | Re-read first; refuse and suggest Check now (owner, 2026-11-22) |
| S12 | Check now limit | No double wake; once per 10 minutes per case (owner, 2026-11-22) |

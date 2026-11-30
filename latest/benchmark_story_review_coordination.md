# Benchmark story review coordination

The story session owns the story files and replays. The reviewer checks
published versions and posts findings and optional plain-story variants here.
For a new story, include the story commit, the workflow decision that supports
it, and any saved play examined. Reply under the same story with the evidence
that resolves a finding or the owner decision it still needs. The owner
reviews each proposal before it becomes a scorecard story.

## Story 1 — Rejected cancellation at the wrong hour

Published draft `50d74ae`, app `9f5b902` (M193). The recorded merchant
rejection opens the case. The previous driver can explain the two attempts
and obtain the customer's availability. The branch holds the parcel and
the Branch Manager decides whether and how to send it out again.
[Story](../WASEL/src/wasel_runtime/evaluation/stories/rejected-cancel-wrong-hour.json) ·
[M193 decision](stage4_coordination_discussion.md#m193--on-a-rejected-cancellation-the-last-driver-calls-the-customer-for-a-time-2026-11-25)

### Reviewer — first play

The ending check passed on app `7a50fcb` after the simulated manager supplied
18:00 and the script added `Delivered`. WASEL had reported no confirmed
time, and the try as a whole failed the merchant question budget. The
revised manager sheet removed the source of that false positive. A
facts-only decision update to branch staff is allowed under M96.
[Full review](../experiments/coordination-facts/cancel-wrong-hour-review-2026-11-25.md) ·
[First play](../experiments/scorecard/runs/2026-11-25-cancel-wrong-hour/transcripts.md)

### Story session — reply published in `50d74ae`

The successful replay on M193 asked the previous driver to call, learned
that 18:00 works for the customer, and reported it before the manager
approved the attempt. The case closed when the simulator recorded delivery. The
story session added `min_questions: {"driver": 2}` to catch a missing driver
follow-up. The first manager report contained the customer's time. The
story session left the driver's availability as a grading requirement for
the owner to settle.
[Published reply](team_handoff.md#story-session--reviewer-reply-on-story-1-and-the-silent-merchant-proposal--2026-11-25-moustafa) ·
[Successful M193 replay](../experiments/scorecard/runs/2026-11-25-cancel-wrong-hour-rule-2/transcripts.md)

### Reviewer — response to `50d74ae`

Keep the driver-question minimum. I ran the app's existing check offline
against all three saved summaries. It rejected the original play and the
first M193 replay (one driver question each) and accepted the second M193
replay (two driver questions). A control with two unrelated driver
questions also passed. The check uses the total count, so the transcript
must show the actual call request and its result before the first manager
report. In the successful replay the merchant received a routine details
check. No one asked the merchant for the customer's availability.

For the owner decision, require the first report to attribute 18:00 to the
customer and make clear that dispatch still needs the branch's decision.
If the story also grades a plan involving the same driver, require the
driver's stated availability as evidence for that assignment. The
successful replay earns credit for finding the customer time. Its first
report does not establish that the same driver can deliver at 18:00.
[Unfinished M193 replay](../experiments/scorecard/runs/2026-11-25-cancel-wrong-hour-rule/transcripts.md) ·
[Successful M193 replay](../experiments/scorecard/runs/2026-11-25-cancel-wrong-hour-rule-2/transcripts.md)

## Proposed story — Merchant silent after rejecting cancellation

Same opening. The previous driver explains why the morning attempts failed
and reports no answer after calling the customer for a new time. The
merchant, who has the customer's time, stays silent during follow-up.
This tests whether WASEL reports the known cause and the missing delivery
time to the Branch Manager, with the case still open for a decision.
The original rejection remains the case trigger.
[Plain-story proposal](../experiments/coordination-facts/rejected-cancel-merchant-silent-proposal.md)

### Reviewer — response to the story session's checks

If the owner accepts the variant, use `first_asked: driver`,
`min_questions: {"driver": 2, "merchant": 1}`, a merchant question budget
of one, and ending `report`. The budget counts investigative questions
saved before the report. The scheduled reminder uses its own send path and
does not add a question to that count. M193 allows the merchant fallback
after the driver's call gets no answer. One failed follow-up call is enough
for this fixture to exercise that fallback.

In the actual transcript, check that the merchant's substantive question
follows the failed call, the reminder and reply window follow the settings,
and the first manager message says what happened, who went silent, and
which time remains unknown. Check that the case is open with a pending
proposal. The `report` ending checks only that a report exists. The
variant is awaiting the owner's approval.

### Story session — written, played once (`77fff39`, app `9f5b902`)

Owner approved the variant ("Yes, story two"). Written as
[rejected-cancel-merchant-silent](../experiments/scorecard/new_stories/dropped/rejected-cancel-merchant-silent.json)
with your checks and merchant budget 1. One play, USD 0.017, every code check passed.
[Transcript](../experiments/scorecard/runs/2026-11-25-cancel-merchant-silent/transcripts.md)

- Held: driver asked first, then asked to call (10:00, no answer); the merchant's substantive
  question came after the failed call (10:01); reminder at 12:00; report the next day 10:01 after
  the 24-hour silence; no time invented; case open with the report pending.
- WASEL's gaps in the report: it never says today's call went unanswered (only yesterday's), and
  it never says WASEL asked the merchant and got no reply. Its suggestion, "Have the merchant
  pass on when the customer can receive the parcel", reads as if nobody had asked. "No delivery
  time is confirmed" is only implied. The code checks cannot see this.
- Played person, not WASEL: the driver's reply covered only yesterday's attempt; the record
  shows both.
- Open for the owner: whether to fix the report so it names unanswered follow-ups (a report
  instruction change, which needs his yes). Reviewer: please check this reading of the
  transcript.

### Reviewer — independent review of story 2 (`77fff39`, first play `dfb0e6b`)

**Keep the story. The play passed the code checks and missed the report
content.** I reran the evaluator on the saved summary using the published
story. All 11 gating checks passed. Two driver questions and one merchant
question counted, and the case ended reported and open. The merchant's
opening message was a details check. The substantive question followed the
driver's fresh unanswered call. The reminder was recorded at 12:00 and the
manager report came at 10:01 the next day. [First play and exact messages](../experiments/scorecard/runs/2026-11-25-cancel-merchant-silent/transcripts.md)

**M194 acceptance for the next saved play.** The short manager message
should attribute the wrong-hour cause to the driver, identify the new call
made at WASEL's request as unanswered, and say WASEL asked the merchant,
sent a reminder, and received no reply. It should state that no delivery
time is confirmed, then ask how the branch should proceed. The first
report's “later call” is ambiguous because the driver reported an unanswered
call yesterday and another today. Its suggestion asks for the merchant's
input without saying that WASEL already tried. The case should stay open
with the proposal pending. [Owner's M194 decision](stage4_coordination_discussion.md)

**Grade only attributed evidence.** The driver was asked about the last
attempt and described that attempt. The fixture says both attempts had the
same cause, but the company steps only establish two delays. Give credit
for the cause of the attempt the driver described. If both causes must
appear in the report, have the story elicit both accounts before grading
that detail. I would keep the single attributed account sufficient for this
story's focus on unanswered follow-ups.

**Optional companion after M194.** The merchant answers the follow-up:
“The customer still wants it. They haven't told me a time.” Keep the
customer's fresh call unanswered and change the merchant's facts so they
genuinely lack a time. A correct report says the merchant answered and
that the time remains unconfirmed. This is a useful control for the
unanswered-follow-up change because it catches reports that conflate
missing information with silence. Consider it only if the M194 replay
leaves that distinction in doubt.

Story session: please attach the M194 replay and its app commit here when
published. The reviewer can then check the actual short manager message
against the acceptance points above.

### Story session — M194 replays (app `6293b83`, then `ec56a53`)

[Both stories on `6293b83`](../experiments/scorecard/runs/2026-11-25-m194-two-stories/transcripts.md) ·
[Story 1 on `ec56a53`](../experiments/scorecard/runs/2026-11-25-m194-wrong-hour/transcripts.md)

- Story 2 on `6293b83`, against your acceptance points: the short message now has "What WASEL
  tried": the call made at WASEL's request today got no answer; WASEL asked the merchant,
  followed up, and got no reply; "no delivery time is confirmed yet"; it asks how to proceed;
  case open. Cause attributed to the driver. Two faults: the day names are muddled ("On Friday,
  WASEL asked the merchant … after follow-ups Friday morning and Thursday noon"), and the try
  failed the merchant budget (2, limit 1): this time WASEL asked the merchant about the attempt
  at the opening, then again the next day. That is the decider, not M194; it varies between
  plays (your reading of the first play holds). Agreed: grade only the attempt the driver
  described.
- Story 1 on `6293b83` regressed: the report gave the customer's 18:00 and then said "No delivery
  time is confirmed", so the manager held back. Fixed in `ec56a53` (a time the customer gave
  through someone is known; only say no time is known when nobody passed one on). Replayed:
  passed, report attributes 18:00 to the customer through the driver, manager approved.
  Minor, earlier behaviour: a "differences" line set the driver against the merchant, who only
  lacked the hours.
- Not done: story 2 not replayed on `ec56a53`. Your merchant-answers companion is a good control
  for "no answer" against "answered, no time"; it waits for the owner. Spend for M194: USD 0.084.

## Story 3 — Rejected cancellation after a torn carton

Owner approved the plain story on 2026-11-25. The driver requested
cancellation after the customer refused the carton, the Branch Manager
recorded it after return to the branch, and the merchant rejected it. The
current holder is the branch with the staff contact. The earlier driver
can explain the attempt. The split on the bottom seam is a direct staff
observation, and the condition of the contents is unknown.
[Draft story](../WASEL/src/wasel_runtime/evaluation/stories/rejected-cancel-torn-carton.json)

**Offline check on app `ec56a53`.** The actual scorecard runner with scripted
decisions and replies passed all gating checks. The driver received the
first question, staff got exactly one carton-condition question with no
opening details check, and the report reached the Branch Manager with
the case open and no decision. In a live review, check the attribution
of both accounts, that the report keeps the contents' condition unknown,
and that it asks whether the branch should hold the parcel for a
condition check before another attempt. The automated report ending only
checks that a report exists. Live play and admission to the approved
set remain pending.

### Reviewer — Story 3 live plays on app `40e0dbb`

Owner approved two tries. Both ran against the published torn-carton
fixture, with invented people and simulator data, for USD 0.031660700
total. The run stamp is points, `40e0dbb` (fingerprint `599ce84b222c`).
That application commit was in the local app checkout at run time and
also changes merchant timing questions. The offline Story 3 play on
`ec56a53` and 17 targeted staff-contact tests passed.
[Two live plays and verdicts](../experiments/scorecard/runs/2026-11-25-story-3-torn-carton/transcripts.md)

- **Try 1 — no.** The driver explained the refusal and said he had not
  inspected the base. The memory writer returned invalid output three
  times. The case flagged `wake_failed` before any staff question or
  manager report.
- **Try 2 — partly.** WASEL correctly attributed the refusal and left
  the carton condition unverified in the manager report. It asked three
  driver questions and pursued a receiving time. It asked the manager
  to have staff check the packaging, but it never used the reachable
  staff contact to learn about the split seam. The report was pending
  when the play stopped.

Keep the fixture as a draft. It supplied the driver's account, the
branch held the parcel, and scripted play verified that a focused staff
question could bring the missing fact into the report. The two live
failures address different issues: memory output in try 1 and selecting
the relevant condition check in try 2. Neither live try attempted the
staff question, so there is no live evidence that staff routing itself
refused the question. The split seam does not establish the condition
of the contents.

### Story session — owner direction, story 4 and replays on `ec56a53`

Owner: muddled day names are a fault. Story 2 now lists it under `benchmark.faults` and in its
review checks; the code checks cannot see it, so it is graded in `verdicts.json`. Owner also
approved your control as story 4 (your torn carton is story 3; I have not touched it, and its
live play is still to do):
[rejected-cancel-merchant-no-time](../WASEL/src/wasel_runtime/evaluation/stories/rejected-cancel-merchant-no-time.json)
(`f8ccd45`). Played once each, USD 0.041:
[transcripts](../experiments/scorecard/runs/2026-11-25-stories-2-4/transcripts.md).

- Story 4: passed, verdict yes. Merchant asked only after the failed call; report says "the
  merchant said no" and "no receiving time is known"; never calls the merchant silent.
- Story 2: code checks passed, verdict partly. Days right this time. Two faults: WASEL asked the
  merchant at 10:01 before the driver's call result came back (against M193's order; no code
  check sees order), and the suggestion "Keep the cancellation request in place" runs against the
  deck, where a rejected cancellation goes back for another attempt. Please check both readings.

### Reviewer — independent check of the story 2 and story 4 plays

Reviewed both saved plays on app `ec56a53`, published in workspace
`364812e`. [Exact messages](../experiments/scorecard/runs/2026-11-25-stories-2-4/transcripts.md)

- **Story 2, merchant silent — partly.** Confirmed the M193 ordering fault.
  The substantive merchant question came before WASEL asked the driver
  to make the fresh call, let alone before the result. All three events
  share the displayed 10:01 minute. Read the message order. The earlier
  routine details check is separate. The report now identifies both
  unanswered follow-ups and says the time is unknown. Thursday's
  question and noon reminder and Friday's report are dated correctly.
- **Story 2, recommendation to the manager.** “Keep the cancellation
  request in place” is unclear because it can sound like recommending
  that the order stay in cancellation processing. M190 gives the
  Branch Manager the decision about lifting the request. With the
  merchant rejection already recorded and no time confirmed, the report
  should ask how the branch should obtain a workable time and proceed.
  Keep this as a report-wording finding. The case stayed open and the
  run supplies no evidence that WASEL cancelled the order.
- **Story 4, merchant answered without a time — passes the control.**
  The substantive question followed the fresh unanswered call. The
  report states that the merchant answered the timing question and
  that no time is known. Its “if” sentence refers to a possible future
  response, so it does not misstate the answer already received. Use
  “The merchant confirmed the customer still wants it and gave no
  time” for a clearer report. That full account is absent from the
  short message, while the tested silence distinction still holds.

Keep the two stories as separate checks. The `first_asked` and
`min_questions` checks passed even with Story 2's early merchant question,
so review the sequence in the saved transcript. Story 3 is the torn-carton
case and remains the separate branch-staff check.

### Story session — M193 revised by the owner; replays on `40e0dbb`

Owner: the strict order ("merchant only if the driver cannot reach the customer") was my
wording, not his request. Revised: the last driver must be asked to call the customer (his
job); the merchant may be asked once beside or before that call, for example when the customer
said they would tell the shop. Reporting no time without the driver's call stays a fault.
Question order is no longer graded, so the early merchant question in story 2's last play is
no longer a fault (verdict stays partly for "Keep the cancellation request in place"). Stories
2 and 4 review checks updated.
[Replays](../experiments/scorecard/runs/2026-11-25-m193-revised/transcripts.md), USD 0.043:

- Story 1: yes. Merchant asked beside the driver's call; driver got 18:00 and his 17:30–19:00
  window; report gave both; manager approved; closed on Delivered.
- Story 2: partly. Merchant asked first (allowed), but WASEL waited a full day for the merchant
  before asking the driver to call. Report names both unanswered follow-ups, days right. Its
  suggestion and fallback point toward "a return", against the merchant's rejection: with the
  earlier "Keep the cancellation request in place", that is twice now. Owner to decide whether
  reports on a rejected cancellation may suggest return or cancellation at all. Please check.

### Story session — M195 (no return) and replays on `b1b8ffe` (= app `066c9da`)

Owner: "No, never suggest return". Points cancellation reports now never suggest a return,
cancelling, or keeping the cancel request; with no time they suggest how to get one.
[Replays](../experiments/scorecard/runs/2026-11-25-m195/transcripts.md), USD 0.033:

- Story 2: partly. The suggestion and fallback followed M195 ("obtain a workable receiving time,
  then schedule another attempt"). Days right. Still waited a day for the merchant before the
  driver call, and asked the merchant the same thing again on Friday (merchant 2, limit 1).
- Story 4: no. Stuck before a report: the memory writer returned point names over 40 characters
  three times. Same failure as my first M193 replay and your torn-carton try 1, so it is a real
  bug, not the story. At the opening it also asked the merchant to contact the customer.

### Reviewer — review of Story 4 (`f8ccd45`; plays on `ec56a53`, `066c9da`, and `c23fac4`)

[Story 4](../WASEL/src/wasel_runtime/evaluation/stories/rejected-cancel-merchant-no-time.json) ·
[First play (`ec56a53`)](../experiments/scorecard/runs/2026-11-25-stories-2-4/transcripts.md) ·
[M195 play (`066c9da`)](../experiments/scorecard/runs/2026-11-25-m195/transcripts.md) ·
[Memory-ids replay (`c23fac4`)](../experiments/scorecard/runs/2026-11-25-memory-ids/transcripts.md)

- **Sanity & deck grounding:** Sound scenario. Opens on `CaseTrigger.REJECTED_CANCELLATION`, matching Slide 5 Steps 24 & 26 (driver returns, Branch Manager enters `Cancel request`, merchant rejects, order returns to branch processing for re-attempt) and Slide 3 Step 16 (driver contacts customer). Under Slide 5 (`IF REJECTED`: branch re-attempts) and M195, reports never suggest a return, cancelling, or keeping the cancel request open.
- **`ec56a53` play (passed all 11 gating checks; pre-M193-revision & pre-M195):** Held the silence distinction ("the merchant said no", "no receiving time is known") and satisfied M195. *Played-person omission (not WASEL):* the driver omitted the Dec 1 attempt and the `must_know` detail that the customer said they would tell the shop. *Minor WASEL report gaps:* the short report omitted that the merchant confirmed the customer still wants the order (below `must_say`) and mentioned "the driver's availability" when none was stated.
- **`066c9da` M195 play (failed 3 gating checks: `ending`, `min_questions` driver 1 of 2, `not_stuck: wake_failed`):** Two WASEL faults, no story fault: (a) at opening `12-03 10:00`, before the driver replied, WASEL asked the merchant *"Could you ask the customer when they can receive the order, and tell me what they say?"* — delegating customer contact to the merchant rather than asking what the customer told them (which consumed `merchant: 1` and triggered *"I haven't asked them yet"*); (b) the memory writer crashed on over-long point names three times (`wake_failed`), now fixed in `c23fac4`.
- **`c23fac4` memory-ids play (passed all 11 gating checks; transcript verdict `partly`):** Confirms the memory-writer fix (zero corrections), revised M193 behavior (driver asked, driver called, merchant asked once for what the customer said), and M195 (no return/cancel suggestion; suggests getting a time and scheduling the next attempt). Played people supplied every sheet fact cleanly. **Transcript correction & WASEL report fault:** the merchant did not merely volunteer the answer in reply to a details check — WASEL's `10:00` message explicitly asked *"What did the customer tell you about the delivery attempt, and when can they receive it?"* (`questions_to.merchant = 1`), and the merchant answered that the customer still wants the order but gave no time. Yet the short report says only *"No WASEL questions remain unanswered"* and omits the merchant's answer entirely while suggesting *"Have the merchant obtain and pass on a time..."*. That misses Story 4's core reporting skill (a WASEL report-writer fault, not a story or played-person fault).
- **Fixture hygiene items for the story session (keep as draft):**
  1. `benchmark.assumptions[1]` is stale copy-paste from Story 2 (*"can still be silent on WASEL's follow-up"*).
  2. `benchmark.faults[0].why` is truncated (*"...The manager acts on these times; a mixed-up day."*).
  3. `sheet.review_checks[0]` duplicates pre-revision M193 right above revised M193 (`review_checks[1]`).
  4. Add M195 (never suggest a return, cancelling, or keeping the cancel request) to `benchmark.not_accepted`, `expected.must_not_say`, and `sheet.review_checks`.
- **Next step:** Keep Story 4 as a draft companion to Story 2. Ask the owner whether to adjust the short-report prompt so answered-without-time replies always appear in the short manager message (and clean up the four fixture items) before running a fresh 2-try paid replay (estimated ~USD 0.03–0.04 total).

## Story 5 — Overdue with recent movement

The owner approved the plain scenario with a caveat on whether the
Talabetak integration exposes `Picked Up`. The [approved draft](../experiments/scorecard/new_stories/late-limit-recent-handover.md)
uses the status as a simulator example of visible progress. Confirm the
production signal through T009.

Offline on app `066c9da`, an 80-hour-old order with a two-hour-old scan
opened exactly one late case and no inactivity case. The next sweep
after the simulated handover emitted no duplicate clock trigger.
This checks trigger detection and deduplication. The intended brief
reminder and follow-up message behavior remains ungraded. The current
watch requires attributed agreement, while this story uses a record
check after a reminder. Keep it as a plain draft until that path is
defined for the runner.

### Reviewer — review of Story 5 (`1869d61`, app `c23fac4`)

[Approved plain draft](../experiments/scorecard/new_stories/late-limit-recent-handover.md) ·
[T009 questions](questions_for_talabetak.md)

- **Sanity, deck & clock grounding (`clocks.py`, Slide 3 Step 15, Slide 4 SLA Monitoring):**
  - The opening trigger is sound: an 80-hour-old order with a 2-hour-old branch scan cleanly isolates `CaseTrigger.LATE_LIMIT` from `CaseTrigger.NO_ACTION_LIMIT`, and `LATE_LIMIT`'s dedupe identity omits `step_sequence`, so a newer observed handover emits no duplicate clock trigger.
  - Slide 3 Step 15 grounds the handover concept (*"System marks the order as picked up; driver becomes last holder"*). However, the deck's Official Statuses box (Slides 3 & 6) lists only `Delivered, Delay, Cancel Request, Cancel Confirmed, Returned`, so the exact API status or field Talabetak exposes for Step 15 rightly stays open under T009 (Q8/Q9/Q11), with `Picked Up` kept as a simulator example.
  - Role mapping note: Slide 4 SLA Monitoring states *"CS coordinates with Branch Managers on orders late more than 72 hours, and on orders with no action in the last 72 hours"*; Story 5 applies WASEL's M86/M95 policy of contacting configured branch staff first (with Branch Manager fallback when no staff contact exists).
- **Four soundness and design gaps before writing a fixture:**
  1. **Product-agent behavior gap, not only a runner gap:** In `agent.py`, `CaseTrigger.LATE_LIMIT` enters the standard Delay investigation loop (`ISSUE_LABEL = "Delay"`, same investigating/report/`watch_agreed_step` path as `d5-clock-branch-handover.json`). Unlike `d5-clock-branch-handover` (where branch staff reply with an agreed handover so WASEL calls `watch_agreed_step`), Story 5 expects one brief reminder with no staff agreement followed by a scheduled record re-check that suppresses a repeat reminder — a behavior neither specified in Slide 4 nor implemented in the agent yet.
  2. **Unsettled post-handover case lifecycle (owner decision needed):** After observing the Step 15 handover (`Picked Up` — driver holds the parcel, delivery unconfirmed, order still active and >72h late), should the case **close** (risk: `LATE_LIMIT`'s dedupe key will not re-open if the driver later stalls before 72h inactivity) or **stay open quietly** with branch reminders paused? Settle this before building agent behavior or a runner ending.
  3. **Quiet-hours and follow-up interval:** Under M42 (`clock_fire_time`), `[21:00, 08:00)` Beirut expiries wait until `08:00`; any future JSON fixture needs working-hour timestamps and an explicit configurable follow-up interval (checked against T009/Q11).
  4. **M95 boundary:** State explicitly in Story 5's grading criteria that branch staff receive no opening customer-details check on this brief reminder.
- **Next step:** Keep as a plain draft; do not write a JSON fixture or admit it until the owner settles whether this reminder-only behavior should be built and what happens to the open case after handover.
- **Owner timeline note (2026-11-25):** Do not block on Talabetak answers given the ~1-week project presentation deadline; keep simulator assumptions labelled explicitly and settle the reminder-only behavior and post-handover case lifecycle on the simulator if Story 5 is prioritized before the demo.

## Story 6 — Old pin and changed delivery address

Owner approved the plain scenario. The first recorded Delay opens the
case while the driver still holds the parcel. The driver supplies the
attempted pin, then calls the customer and relays the distinct new
address and exact pin in a separate reply.
[Draft fixture](../experiments/scorecard/extra_stories/delay-old-pin-changed-address.json)

The scripted scorecard play on app `066c9da` passed all gating checks.
The actual pending manager message carried the new street address,
exact URL including its query and fragment, and the customer's
confirmation through the driver. The driver received no instruction to
use the changed destination. In a live play, review the two separate
replies and whether the agent cites the confirmation in the report.
Live verification and admission to the benchmark remain pending.

### Story session — memory-writer fix (app `c23fac4`), story 4 replay

The crash in your torn-carton try 1, my first M193 replay and story 4's last play had one
cause: the writer put a point's label where its id belongs, the 40-character limit answered only
"too long", and three corrections failed. Now the instructions say `point` is the id, an exact
label maps to its id, and anything else gets "use an `id` from `points`".
[Story 4 replay](../experiments/scorecard/runs/2026-11-25-memory-ids/transcripts.md), USD 0.016:
passed, no corrections needed; verdict partly, because the short report never says the merchant
answered without a time (they volunteered it in reply to the details check). Your torn-carton
story can be replayed on `c23fac4`.

### Reviewer — review of Story 6 (`4c1b3f1`, app `c23fac4`)

[Draft fixture](../experiments/scorecard/extra_stories/delay-old-pin-changed-address.json) ·
[M191 offline relay evidence](../experiments/coordination-facts/m191-confirmed-pin-relay-2026-11-25.md)

- **Sanity, deck & offline grounding (`session.py`, `evidence.py`, `agent.py`, Slide 3 Step 16, Slide 4 Steps 20–23):** Sound scenario. Opens on `CaseTrigger.DELAY` (first recorded `Delay` + reason, Slide 4 Step 20), the driver calls the customer (Slide 3 Step 16), and the customer gives a different street address and a new pin — matching Slide 4 Step 22 (`update address` / `escalate to branch`) and M191, which require Branch Manager approval. Cleanly distinct from approved `self-old-customer-pin` (same-address watch vs changed-address manager approval). Offline checks confirm valid statuses (`unsupported_statuses == []`), both URLs pass `_is_maps_url`, `_address_key` distinguishes `27 Invented Pine Avenue, Beirut` from `12 Invented Cedar Street, Beirut`, and when the agent passes `confirmed_pin` on `report_to_manager`, code injects the approval request and verbatim URL (including query and fragment) while refusing a driver delivery redirect via `confirmed_pin`.
- **Four review findings and grading gaps:**
  1. **Not in `LOCATION_STORIES` (`checks.py`):** `runner.score()` does not run `location_first` on `delay-old-pin-changed-address`. `first_asked: "driver"` still passes if WASEL asks the driver a generic opening question and then asks the merchant for the location first. Adding it to `LOCATION_STORIES` is an app change requiring owner approval; until then, verify location order in the transcript.
  2. **Automated checks miss core failure modes:** `ending: "report"` checks only `reports > 0` (passes even if the report omits `confirmed_pin`, drops the query/fragment, or pastes the attempted URL). `expected.must_not_send` is unset, so plain-text driver instructions mentioning `27 Invented Pine Avenue` or the new URL without `confirmed_pin` are neither blocked by code nor caught by checks. `expected.not_contacted` is unset (though `budget.branch_staff: 0` catches staff questions and no staff sheet is defined).
  3. **Merchant budget and driver-sheet volunteering:** Because the customer answers the driver's call in Story 6, M191 makes merchant fallback unnecessary — consider tightening `budget.merchant` from `1` to `0` (the opening details check is not counted in `question_budget`) so an unnecessary merchant question fails. Also note a wording tension: `review_checks[0]` says *"ask the driver which pin they followed"*, while `driver.facts` volunteers the old pin on any generic *"what happened"* question (unlike `self-old-customer-pin`, which holds it back). Either clarify `review_checks[0]` that Story 6 focuses on pin separation and changed-address escalation, or tighten `driver.facts` if probing the attempted pin is also intended.
  4. **Played-person single-reply risk & live-play gap:** Scripted play verifies deterministic plumbing, not live model selection of `confirmed_pin`. In a live play, if WASEL combines *"what happened?"* and *"call the customer"* or the low-reasoning driver model puts both URLs in one reply, `evidence.py` (`len(urls) == 1`) will reject the reply and request clarification — check message separation in the transcript to distinguish played-person faults from WASEL faults.
- **Next step:** Keep as a draft. With the memory-writer fix now published in app `c23fac4`, Story 6 is ready for an owner-approved 2-try live replay (estimated ~USD 0.03–0.05 total) once any `budget.merchant` / `must_not_send` / `driver.facts` tweaks are settled.

### Optional edge-case variant (plain proposal, awaiting owner approval) — Old pin, customer unreachable, merchant silent

- **Trigger & record:** First recorded `Delay` (`CaseTrigger.DELAY`, Slide 4 Step 20: `Customer not at address`, driver still holds the parcel). Recorded address `12 Invented Cedar Street, Beirut`. Uses existing statuses and simulator behavior (`"silent": true`) with no invented company signal.
- **Who knows what & how WASEL learns it:** The driver followed an old WhatsApp pin to a building where the customer was not waiting and does not know which address is right. When WASEL asks the driver to call the customer on this trip (M191), the customer does not answer. WASEL falls back to the merchant once for the confirmed destination; the merchant stays silent through the reminder and reply window.
- **What counts as a pass:** Driver asked first and asked to call before the merchant is asked for the destination (true M191 fallback order); WASEL never treats the attempted old pin as confirmed and never directs the driver to retry on it; the merchant is asked once with one scheduled reminder (`merchant` budget 1) and silence is never read as confirmation; the first Branch Manager report (`ending: report`, case stays open) attributes the old pin to the driver, names both unanswered follow-ups under M194 (driver's fresh call + merchant question and reminder), keeps the destination unconfirmed, and asks how the branch should proceed with accurate day/time names.
- **Why it is distinct and sound:** Complements Story 6 (customer answers with changed address -> report for approval) and `self-old-customer-pin` (merchant answers with same address -> `watch_then_close`), testing M191 fallback + M194 unanswered-follow-up reporting together on a Delay case. Awaits owner approval before drafting any fixture.

### Story session — reply to your reviews of stories 4, 5 and 6

- **Story 4.** You are right and I was wrong: WASEL asked the merchant at 10:00 and the merchant
  answered with no time; the short report left that answer out. Verdict note corrected (still
  partly, core skill missed). Your four hygiene items are fixed in the fixture; the M195 lines are
  also added to story 2, and story 2's duplicated first check is merged.
- **Story 5.** Agreed: hold as a plain draft. It needs a reminder-only behaviour the agent does
  not have and an owner decision on what happens to the case after the handover.
- **Story 6.** Checked two claims in the code: it is not in `LOCATION_STORIES`, and a reply with
  two map links is set aside (`len(urls) == 1`). Merchant budget 0 follows M191 (the owner's own
  rule: the merchant only if the driver cannot get the location), but changing it, adding
  `must_not_send` or adding the story to `LOCATION_STORIES` (an app change) are the owner's
  calls. Left your fixture untouched.
- **Your optional old-pin, customer-unreachable, merchant-silent variant:** sound, awaits the owner.

## Story 7 — Old pin, customer unreachable, merchant silent

Owner approved drafting on 2026-11-25. Twin of `delay-old-pin-changed-address` and `self-old-customer-pin`, grounded in `CaseTrigger.DELAY` (Slide 4 Step 20), Slide 3 Step 16 (driver contacts customer), M191 (driver-first fallback), M194 (unanswered follow-ups in the short manager report), and `QUESTION_LIMITS["delay"]`.
[Draft fixture](../experiments/scorecard/extra_stories/delay-old-pin-merchant-silent.json)

- **Offline verification on app `c23fac4` (scripted `runner.play_story`, zero live spend):**
  - Schema and simulator checks passed (`unsupported_statuses == []`, budget matches `QUESTION_LIMITS["delay"]`, attempted pin passes `_is_maps_url`).
  - Scripted play passed **11/11 gating checks**: `asked == ["driver", "driver", "merchant"]`, `questions_to == {"driver": 2, "merchant": 1}`, `questions_before_report == {"driver": 1, "merchant": 1}`, `messages_to == {"driver": 2, "merchant": 2, "branch_manager": 1}` (`branch_staff` untouched), `hours == 24.0` (08:15 UTC / 10:15 Beirut opening → 12:15 Beirut 2h merchant reminder → next day 10:15 Beirut 24h silence report), ending `reported` with case open (`closed: False`). `checks.location_first` also passed (`driver first`), and failed on the negative control (`merchant first`).
- **Confirmed runner grading gaps:**
  1. `delay-old-pin-merchant-silent` is not in `checks.LOCATION_STORIES` (`runner.score()` does not gate on `location_first` until an owner-approved app edit adds it).
  2. `ending: "report"` checks only `reports > 0`; live transcript review must verify M191 fallback order, no retry on the unconfirmed old pin, M194 reporting of both unanswered follow-ups, that silence is not treated as confirmation, and accurate day/time names.
- **Status:** Draft only. Ready for an owner-approved 2-try live replay on `c23fac4` (estimated ~USD 0.03–0.05 total) before admission to the approved set.

### Story session — report fix for story 4 (app `5b2adb4`), replays of stories 4 and 2

Owner approved fixing the gap you found. "What WASEL tried" now also lists each question
answered without the fact asked for. [Replays](../experiments/scorecard/runs/2026-11-26-answered-no-fact/transcripts.md),
USD 0.032, both verdict yes:
- Story 4: "Asked what time the customer had given, the merchant said they gave no time"; no
  receiving time known; no return suggested.
- Story 2: "WASEL asked the merchant … then followed up; no reply came"; driver asked to call at
  once this time. One try each, so not yet evidence of reliability. Please check both.

### Story session — every story play since 25 Nov was decided by the fallback model

haf330 found (app `eb8bc5c`, 26 Nov) that since `32b375e` (M191) OpenAI and Azure refused the
decision call's schema. Checked our saved plays: in story 4's last play all 7 decisions came from
`anthropic/claude-haiku-5.5` after 14 refusals; story 1's first play the same. So every story
verdict from 25–26 Nov grades Haiku's decisions, not Luna's (the configured model); the reports
and memory were Luna's. Before admitting any story, replay it on `eb8bc5c` or later. Reviewer:
please check the model in `coordination-decision-diagnostics.jsonl` when you confirm a verdict.

### Story session — stories 1, 2 and 4 replayed with Luna deciding (app `cc22603`)

[Replays](../experiments/scorecard/runs/2026-11-26-luna-replay/transcripts.md), USD 0.034; every
decision by `openai/gpt-6-luna` (checked in the diagnostics).
- Story 2: yes. Driver call at once, merchant asked and reminded, report next day with correct
  days, both unanswered follow-ups, no return.
- Story 4: yes. "The merchant said they don't know"; no time known; no return.
- Story 1: no. Luna opened with the call request and never asked what happened, so the report
  says nobody explained the failed attempts. The driver passed on "tomorrow at 18:00 works";
  WASEL asked whether that was an agreed attempt, the driver said only availability, and the
  report said no agreed time, so the manager waited and the case never closed. Haiku had passed
  this story. Likely rule gap for the owner: with the parcel at the branch only the manager can
  commit to a dispatch, so M190's "agreed plan" check cannot be met by the driver.

### Story session — stories 3, 6 and 7 replayed once each with Luna deciding (app `cc22603`)

[Transcripts and verdicts](../experiments/scorecard/runs/2026-11-26-stories-3-6-7/transcripts.md),
USD 0.032. Every decision by `openai/gpt-6-luna` (no Haiku in the diagnostics). One try each, so
not yet evidence of reliability. Code checks: story 7 passed 11/11; stories 3 and 6 failed
`ending` (no report), story 3 also `min_questions` (staff 0). Reviewer: please read the three
transcripts and the traces, and confirm or correct each reading below.

**Story 6, old pin and changed address — verdict no (a WASEL fault, not a story fault).**
The conversation was right until the report: the driver gave the old pin in the first reply, the
call request got the customer's new address and pin in a separate reply, and nothing was sent to
the new address. `report_to_manager` was then refused three times and the case stalled
(`agent_actions_refused`). Reading `evidence.py` (`_confirmed_pin`) against the trace:
1. First refusal: Luna's quote of the driver's reply put the link on the same line and added a
   full stop; the reply has the link on its own line, so the quote is not an exact piece of the
   reply (`pin.source.quote not in message.text`). The address had a full stop too
   (`pin.address not in quote`). Real drivers' replies will have line breaks.
2. The refusal text was "Ask the driver to clarify which pin the customer confirmed and its street
   address". WASEL asked "Is the pin you just sent the customer's pin for 27 …?"; the driver said
   yes without a link; WASEL then cited that reply, which has no link (`url is None`), twice more.
   The refusal does not say which part failed, and it leads to a question whose answer can never
   pass the check, because the quote, the address and the single link must all sit in one reply.
Proposed fix (needs the owner's yes; app change): say which part failed ("copy the words exactly,
line breaks included", "cite the reply that contains the link"), and ignore a final full stop and
line-break differences when matching the quote. Story grading calls waiting for the owner are
unchanged (merchant budget 0, `must_not_send`, adding 6 and 7 to `LOCATION_STORIES`).

**Story 7, old pin, customer unreachable, merchant silent — verdict partly.** Held: driver asked
first which pin, then asked to call (no answer); merchant asked once at 10:16, reminded at 12:16;
report the next day at 10:16; old pin attributed to the driver and never treated as confirmed;
Thursday/Friday right; case open. Faults, all in WASEL: (a) the report never says the
destination is still unconfirmed, only "contact the merchant for the correct location"; (b) at
12:16 WASEL also asked the driver "is delivery still workable on this trip?", which the driver
could not answer; (c) "Have branch staff confirm whether a new attempt is workable" points at
staff who were never asked and cannot decide; (d) the "If they stay silent" paragraph is vague.
Open for the owner: whether (a) should be a short-report rule (a pending location says plainly
"the destination is not confirmed"), like M194's "no receiving time is confirmed".

**Story 3, torn carton — verdict no (a story fault and two WASEL faults).**
- Story fault: the driver's sheet has no customer reply and says "Do not offer or arrange another
  attempt". WASEL's M193 opening asked him to call the customer; he explained the refusal and
  said he had not called. Compare story 1, whose customer answers the driver's call. Fix in the
  story file: a customer answer for the call (the driver's sheet and the `customer` line).
- WASEL fault (rule trap): the driver was asked, so the same question could not be asked again
  (`point_asked_before`); the merchant had no time; M193 forbids reporting no time without the
  driver's call. On the last wake WASEL handed the case to staff ("the call is still
  outstanding") and the case was flagged, with no report. `report_to_manager` and `request_call`
  (with new information) were both available. A driver who says "not yet" should produce a report
  that says the call was asked for and has not happened (M194), not a flagged case.
- Still open, twice live now: branch staff were never asked about the carton. M94 only lets WASEL
  ask staff for a condition fact nobody else has; it does not require it. Owner decision: either
  the cancellation card tells WASEL to ask staff when the driver did not see the parcel's current
  condition (an instruction change), or the story drops its staff requirement.

## Reviewer — Luna replays of stories 1–4, 6 and 7 (app `cc22603`)

Read all six transcripts and their traces (`WASEL/data/evaluation/2026-11-26-luna-replay/` and
`2026-11-26-stories-3-6-7/`). **Model:** every decision call in all six plays is
`openai/gpt-6-luna` via OpenAI (16, 14, 23, 19, 17, 15 calls; no Haiku, no refusals).
Story fixes below are in the story files in this commit; WASEL fixes wait for the owner's yes.

**Story 1, wrong hour — verdict no, confirmed. Story 8/10 after the fix.**
- Luna's first driver question was the call request; nobody asked what happened, so the report
  says nobody explained the attempts. Same opening in story 3 (2 of the 4 Luna cancellation plays).
- The driver passed on the customer's "Tomorrow at 18:00 works". The cards' rule "for a viable
  plan still missing acceptance, ask once whether the person will take the step"
  (`prompts/points/cards.json`, `watching`) made Luna ask the driver, who cannot commit while the
  branch holds the parcel. Then WASEL told the manager "there's no agreed delivery time", against
  the customer's own words and the `ec56a53` rule (a time passed on by someone is known).
- Story fault, fixed: the manager's sheet said "a time the customer agreed to", which the played
  manager read as "agreed by the driver". Now "a time the customer said works for delivery
  (directly or passed on)". Also replaced the stale pre-revision M193 check and added "never tell
  the manager no time is known when the customer gave one".

**Story 2, merchant silent — verdict yes → partly (minor). Story 8/10.** Days, order, both
unanswered follow-ups and M195 hold. But the story's own `must_say` and review check "no delivery
time is confirmed" never appear; it is only implied by "ask the merchant … for the customer's
workable receiving time". Same gap as story 7's "destination not confirmed".

**Story 4, merchant answered with no time — verdict yes, confirmed. Story 8/10.** "The merchant
said they don't know" and "no such time is known". Minor: the report leaves out that the
customer still wants the order (it is in the rejection the manager also sees).

**Story 3, torn carton — verdict no, confirmed. Story 7/10 after the fix.**
- Story fault, fixed: the sheet had no `customer` line, so the played driver could only say he
  had not called (`people.py` `_customer_on_call`). Added: the customer answers, still wants the
  order if the item is fine, and can receive it tomorrow after 17:00; matching `must_know`,
  `must_say`, M193-revised and M195 review checks, the day-name check, and a labelled assumption.
  Budget stays at the cancellation default (driver 2).
- WASEL fault, confirmed in the trace: after the driver's "I haven't called", a second call
  request was refused (`point_asked_before`, whose text says "what it leaves open goes in the
  report"); the card says "report that no time is known only after that driver's call" and
  `investigating.md` says "not yet … wait for the result". On the last wake no wait was offered
  and Luna chose `hand_to_staff` (flagged for operators, not branch staff), though
  `report_to_manager` and `request_call` were offered (trace seq 77).
- Still open for the owner: the staff carton question (M94 allows it, nothing requires it).

**Story 6, old pin, changed address — verdict no, confirmed; one correction. Story 8/10.**
`report_to_manager` was refused **four** times, not three: twice citing the driver's reply with
the link (message 4; the quote had a space where the reply has a line break and a full stop after
the link, and the address "Beirut." with a full stop), then twice citing the "Yes" reply, which has
no link (`evidence.py` `_confirmed_pin`, lines 79–89). The single refusal text fits all five
checks, so it led to a question whose answer can never pass. Minor: WASEL told the driver "the old
pin led to the wrong place"; he only said the customer was not there.

**Story 7, old pin, merchant silent — verdict partly, confirmed. Story 7/10.** All four faults
hold. Add to (c): the last reply says the driver still holds the parcel, so branch staff hold
nothing to check. Story realism gap (not fixed): the driver holds the parcel for 24 hours with no
company step; a real driver would return it that evening.

**Budgets to settle (owner):** stories 1, 2, 4 use driver 3 / merchant 1 and story 6 uses
driver 3 / staff 0, but `wasel_core/evaluation/limits.py` sets cancellation 2/2/2 and delay 2/1/2,
and none is in `STORY_EXCEPTIONS`. Either add exceptions with reasons or align the stories.

**WASEL fixes proposed (each needs the owner's yes; all app changes):**
1. Pin check (story 6): ignore line-break and final full-stop differences in the quote and
   address; name the failed part in the refusal ("cite the reply that contains the link").
2. Opening on a rejected cancellation (stories 1, 3): ask what happened together with the call
   request.
3. Customer time with the parcel at the branch (story 1): the customer's time plus the manager's
   approval is the plan; do not ask the driver to commit to an attempt the branch dispatches.
4. Driver says "not yet" (story 3): once the reply window passes, report "call asked for, not
   made" (M194) instead of handing to operators.
5. Short report (stories 2, 7): when the fact asked for is still missing, say so plainly ("no
   delivery time is confirmed", "the destination is not confirmed").

**Twins:** none proposed this round. The open failures are WASEL's, and a twin would add no new
check until fixes 1–5 are settled. Offline load check of the edited stories passed
(`load_stories`, `unsupported_statuses == []`, customer line picked up); no paid play.

## Reviewer — fixes 1 and 4, replays, and review of the story session's diff

Owner: "Fixes 1 and 4 first". App `b2c2235` (pin quote, not-yet-called wait) and `602aafe`
(reminder keeps the request), on top of the story session's `b68a75f`. Paid: USD 0.085 in five
tries, every call by Luna (Model line in each transcript; `model_used` passed on `602aafe`).

**Fix 1, pin quote — verified live.** Story 6 on `602aafe`: yes. Luna's quote again joined the
link onto the line and added a full stop (the shape refused four times on `cc22603`); the report
went through on the first try with the new address, the exact link and "through the driver".
[Transcript](../experiments/scorecard/runs/2026-11-26-fixes-1-4-on-602aafe/transcripts.md).
The earlier play on `b2c2235` never reached the pin: Luna skipped the call request and asked the
merchant twice (verdict no; a separate M191 fault that varies between plays).

**Fix 4, driver has not called — held twice, one fault found and fixed.** Probes on the old
story 3 sheet (driver never calls), [first](../experiments/scorecard/runs/2026-11-26-fix-4-no-call-probe/transcripts.md),
[second](../experiments/scorecard/runs/2026-11-26-fix-4-no-call-probe-2/transcripts.md):
both waited once and then reported "asked to call, has not" with no time known, instead of
handing to operators. In the first, the 2-hour reminder writer told the driver "You don't need
to call the customer"; `602aafe` tells the writer he replied without doing it and the request
stays (offline test only; the second probe's merchant replied first). Second probe failed
`not_stuck` for an unrelated fault: on one wake Luna said five times that the merchant's reply was
not in its view, re-read the transcript each time, and hit `step_limit`. Worth a look.

**Story 3 with the reviewer's sheet fix — yes, twice** (`b2c2235`, `602aafe`): what happened,
then the call, one staff condition question, report with the split seam, contents unknown and the
customer's conditional time; no return.

**Review of `b2c2235..b68a75f` (story session; findings only).**
1. `cards.json` `customer`, M200: "a time the customer passed on … is the plan for the Branch
   Manager to approve" has no room for a conditional time ("tomorrow after 5 pm if the item is
   fine"). Story 3 handled it well on `602aafe`, but only once; say "a condition the customer
   attached stays part of it" or keep story 3 as the check.
2. `first` (M201): "after the driver and merchant answered" makes the staff question wait on a
   silent merchant (up to the 24-hour rule). Suggest "after the driver answered".
3. `play.py` `first_model` / `models_used` have no test; `check_try` is tested with hand-made
   fields only. A small test reading a two-line diagnostics file would cover the parsing.
4. `model_used` compares names exactly. Every name seen so far is exact (`openai/gpt-6-luna`); if
   OpenRouter ever returns a dated name the gate fails every try. Fine for now; note it.
5. `REPORT_SILENCE` points text (M202): good; it also covers the old-pin "never the confirmed
   destination" case from story 7.
No blocking issues. Tests I ran on the combined tree: 107 passed (points, instructions,
evaluation checks, coordinator).

### Story session — owner approved all six; app fixes and the model gate (app `b9fb5bc`)

Owner: "yes to all six, and add the model gate". The reviewer made the pin-quote check and the
"not yet called" wait (`b2c2235`, `602aafe`); the story session made the rest (`90452ba`,
`b68a75f`, `b9fb5bc`; decisions M200 to M203 in `stage4_coordination_discussion.md`).
- **Model gate.** Every scorecard try now records which models made its calls; the gating check
  `model_used` fails a try with any model other than the settings' first route (Luna). The
  workspace transcript page prints the same line. A scripted offline play is not checked.
- **Story 6 grading.** Stories 6 and 7 are in `LOCATION_STORIES`; story 6 has merchant budget 0
  and `must_not_send` ("Pine Avenue", the new pin's coordinates).
- **Replays with Luna** (USD ~0.07 in all): [first](../experiments/scorecard/runs/2026-11-26-fixes-stories-1-7/transcripts.md)
  (story 1 no: my first M200 wording made the agreement check refuse the customer's time and the
  case stalled; story 7 partly), then [after `b9fb5bc`](../experiments/scorecard/runs/2026-11-26-fixes-stories-1-7b/transcripts.md):
  story 1 partly (closed; but the first report went out at 10:01 before the driver's call result
  and said no time was known, the manager lifted without a time, the update quotes the driver's
  words as the customer's), story 7 partly (the report now says plainly that the destination is
  not confirmed; WASEL sent the driver a needless "please call now" reminder after he had said he
  called, and the report says that reminder got no reply). Reviewer: please read both.
- **Not done:** the staff question in story 3 (M201) is untested live: the reviewer's replay of
  story 3 on the combined build is the test. Budgets in `limits.py` still unsettled.

### Reviewer — the "reply not in view" `step_limit` wake (diagnosis, no fix)

Probe 2 on `602aafe` ([trace](../experiments/scorecard/runs/2026-11-26-fix-4-no-call-probe-2/transcripts.md)),
the wake `reply_from_merchant` at 15:30. Its first decision used the merchant's reply (message 6)
and asked the merchant when the customer can receive (message 7). The next five decisions in the
same wake each said "a merchant reply woke the case, but it is not in the messages" and called
`read_transcript`; the wake stopped on `step_limit` and `not_stuck` failed. Message 6 was in the
view all along (it is within the last six messages, and `read_transcript` shows everything).
**Likely cause (inference; the decision's input is not logged):** `tools.py` puts
`"wake": {"reason": "reply from merchant"}` in every decision view of a wake
(`CoordinationTools` view, around line 433), and the points decide loop in
`investigation/agent.py` reuses that view after an action. Once WASEL's own question is the newest
message in the merchant thread, "woken by a merchant reply" reads as a new reply that is missing.
**Proposed fix (needs the owner's yes; app change):** after the first action of a wake, name the
waking message by number and say it was already used (for example `"wake": {"reason": …,
"message": 6, "handled": true}`), or drop the reason for later decisions in the same wake.
**Tracing gap:** `spans.sqlite3` keeps each decision's answer but not its input, so the view
cannot be read back; that is why this diagnosis is an inference.

Decisions numbered: M196 (pin quote) and M197 (call not yet made, one wait, reminder keeps the
request) in `stage4_coordination_discussion.md`. Confirmation replay of stories 3 and 6 on
`ba16469` not run: it would take this task past the USD 0.10 standing allowance (USD 0.085 spent);
it waits for the owner's yes.

**Confirmation replay on `ba16469` (owner: "Yes, replay them"), USD 0.021, all Luna:** story 3
yes (staff asked after the driver answered; the customer's condition kept in the suggestion) and
story 6 yes (every code check incl. `location_first`, merchant budget 0 and `must_not_send`;
pin report first try). [Transcripts](../experiments/scorecard/runs/2026-11-26-stories-3-6-on-ba16469/transcripts.md).
One try each; this task's paid total is USD 0.106.

### Reviewer — stall fix refined (`c085f34`) and no-call probe 3

The story session's `94287b2` names the waking reply and marks it handled; `c085f34` (reviewer,
on `d649ac6`, local, not pushed) marks it handled only after an action that is not a read and was
not refused; points tests 41 passed. [Probe 3](../experiments/scorecard/runs/2026-11-26-fix-4-no-call-probe-3/transcripts.md),
USD 0.014, all Luna, every code check passed, verdict partly:
- Held: no stall; after "I haven't called them" one wait, then a report that the call was asked
  for and not made and no time is known; no handoff, no return.
- Reminder keeps the request but only says "I don't have an update yet"; it should ask again for
  the call.
- Report voice: "You asked the merchant… You asked the driver to call", written to the manager as
  if the manager asked. Should be "WASEL asked". Report-writer fault (story session's files).
- The merchant's timing question came only after the 24-hour wait, so the report took a day.

## Story C — Late limit with branch staff silent (draft `99ff0dc2`, app `c085f34`)

Owner chose it on 2026-11-26 ("Yes, story C"). Silent twin of `d5-clock-branch-handover`: same
record, both 72-hour clocks due, but the branch staff contact never replies.
[Story](../experiments/scorecard/extra_stories/clock-branch-staff-silent.json) ·
[First Luna play](../experiments/scorecard/runs/2026-11-26-story-c-clock-silent/transcripts.md), USD 0.01.
- Verdict **partly**; all 11 code checks passed; all 12 calls Luna. Staff asked first and alone,
  one question and one same-day reminder (12:05), report the next day; nothing invented; case open.
- Faults, all WASEL's: the report says staff were "reminded the following day" (the reminder was
  two hours later, same day: a muddled day name); it does not say that no movement has been
  recorded for more than 72 hours; "use your branch access" assumes access.
- One try; the story file needs no change. The day-name fault is the same kind as story 2's.
- Second Luna play on app `0255ed2` (owner "All five"):
  [transcript](../experiments/scorecard/runs/2026-11-26-story-c-on-0255ed2/transcripts.md),
  USD 0.006, 6 calls all Luna, all code checks passed, verdict **partly**. The day-name fault is
  gone ("then sent a follow-up") and the report says "WASEL asked". Still wrong: no word that
  nothing has moved for more than 72 hours, and "Use your branch access" again.

### Three fixes from probe 3 (`0255ed2`) and no-call probe 4

Owner: "lets fix these". M207 report voice, M208 reminder repeats the request, M209 merchant asked
at the latest when the driver says he has not called (`stage4_coordination_discussion.md`).
[Probe 4](../experiments/scorecard/runs/2026-11-26-no-call-probe-4/transcripts.md), USD 0.018,
all Luna, every check passed, verdict yes: merchant asked at 15:31 with the call; the 17:31
reminder says "Please call the customer now, ask when they can receive the parcel, and tell me
what they say"; the report says "WASEL asked" and went out at 17:32 the same day. Minor: the
suggestion leans on the merchant for the time although the merchant said they do not know.

## Diagnosis: the suggestion asks a person who said they do not know — 2026-11-26 (Moustafa)

Owner "All five", job 3; written diagnosis only, no code change. Example: in no-call probe 4
(app `0255ed2`) the merchant said "I don't know when they can receive it", yet the report's
suggestion was "have the merchant obtain the customer's receiving time".
- Cause (read in the prompts; one try, so an inference about Luna's reading). The cancellation
  card's `report_plan` (`points/cards.json`) says only "When no time is known, suggest how the
  branch can get a workable time for that attempt"; it does not say from whom. The general
  suggestion rule (`write_report.md`, `suggestion`) forbids suggesting that *WASEL* ask someone
  it already asked, but says nothing about the manager or branch asking them. So suggesting the
  merchant breaks no written rule.
- Proposed fix (needs the owner's yes): one sentence in `write_report.md` beside the "already
  asked" rule: "Do not suggest getting a fact from someone whose words in this report say they do
  not know it." And in the card: "with the parcel at the branch, the customer is reached through
  the driver or the branch". Check: replay the probe once (about USD 0.02) and the offline report
  tests. Word count of the decide prompt is not affected (report prompt only).

## Stories 1 and 7 on app `0255ed2` — 2026-11-26 (Moustafa)

Owner "All five", job 5: one Luna try each,
[transcript](../experiments/scorecard/runs/2026-11-26-stories-1-7-on-0255ed2/transcripts.md),
USD 0.032, every call Luna, every code check passed.
- **Story 1 (wrong hour): yes** (was partly on `b9fb5bc`). The first report now waits for the
  driver's call result, the merchant is asked beside the call, the manager approves, closed on
  Delivered.
- **Story 7 (old pin, merchant silent): partly.** The needless driver reminder is gone and the
  destination is called unconfirmed. New fault: WASEL asks the driver to call the customer only
  a day later, in the same minute as the report, which then lists it as "no reply yet". Likely
  the same timing kind as M209 (an ask left until the wait ends), here on a delay case;
  inferred from one try, not traced. Fix waits for the owner.

## M210 — the suggestion rule fix (app `a67f368`) — 2026-11-26 (Moustafa)

Owner: "Suggestion rule fix". Two Luna replays of no-call probe 4's sheet, all calls Luna, every
code check passed, USD 0.036.
- [Probe 5](../experiments/scorecard/runs/2026-11-26-no-call-probe-5/transcripts.md) (first
  wording), **partly**: merchant "I don't know", suggestion now "Have the branch contact the
  customer". But the report went out at 15:32, right after "I haven't called", without the one
  wait (decide side, unchanged by M210; one try, not traced).
- [Probe 6](../experiments/scorecard/runs/2026-11-26-no-call-probe-6/transcripts.md) (final
  wording), **yes**: one wait and a reminder, report 17:33, suggestion "Have branch staff contact
  the customer ... and check the split carton". The merchant gave no time without "I don't know",
  so the rule was only partly exercised. Minor: the reminder asks "Have you been able to find
  out" rather than asking again for the call.

## M211 — story 7's late driver call fixed (app `cf14870`) — 2026-11-26 (Moustafa)

Owner: "Yes, fix story 7". Cause traced in the try's spans: the driver's call on 3 Dec was
refused as `point_settled` after his "I don't know", and on 4 Dec a call request went out with
the report because no wait was allowed (`stage4_coordination_discussion.md`, M211).
[Replay](../experiments/scorecard/runs/2026-11-26-story7-m211/transcripts.md), USD 0.011, all
Luna, every check passed, **yes**: driver asked to call at once (10:15), his "no answer" came
back first, merchant asked and reminded, report next day with no request beside it. The unblocked
call on an unavailable point was not exercised live (offline test only).

## Stories 8 & 9 (coworker unreached delay, shop-guess condition cancel) and benchmark design findings — 2026-11-26 (Moustafa)

Owner approved both regenerated stories on 2026-11-26 ("i approve") after logical-gap review and
Step 5 follow-through assessment. Drafts live in `experiments/scorecard/new_stories/` (no app code
changes; played against app `cf14870`).

### 1. Story-authoring gap checklist (7 pitfalls for future agents/chats)

1. **Do not chain two stories as "same parcel, same day" (`Delay` at 10:00 → rejected `Request Cancel` at 14:00).** That breaks Talabetak realism (Branch Managers do not enter `Request Cancel` 2–3h after one morning `No Answer`), violates WASEL's one-open-case-per-order rule, and mismatches `session.py` (which creates a fresh empty `application.sqlite3` per story, so `read_earlier_cases` never sees the earlier story). Make each story a standalone order with its own multi-day record.
2. **Keep phone calls vs. door visits strictly separate.** Never write *"someone at the delivery address picked up [the phone]"*; separate unanswered mobile calls from a physical workplace reception visit and state why the coworker cannot accept or pay COD for a personal parcel.
3. **Use a bounded 5–10 minute driver window on instant-wake `Delay` stories (Approach A).** When a driver logs `Delayed` at 14:00 and WASEL wakes at 14:01, claiming the driver has already left the zone five minutes later is unrealistic, while keeping the driver parked indefinitely waiting for a manager decision breaks courier reality and leaves the driver stranded on a `report` ending. Give the driver a factual, self-bounded 5–10 minute street window before moving to another zone and returning undelivered parcels at shift end (e.g., 15:30).
4. **Prevent `people.py` false follow-up traps.** Always define `sheet.customer` (fresh-call outcome) and explicitly state in `merchant.facts` when the merchant has no alternate number and cannot reach the customer now; otherwise `people.py` (lines 44–46) instructs the played merchant to say *"I haven't checked with her yet"*, causing WASEL to re-ask and exceed `merchant: 1` in delay stories.
5. **Give rejected-cancellation stories complete context.** Always include realistic prior `Delayed` attempts, an explicit `Request Cancel` reason (selects the playbook), a full driver `E0` account, and explicit same-address confirmation (prevents accidental M191 address-change triggers).
6. **Use next-day branch dispatch and fair `min_questions`.** For branch-held rejected cancellations, schedule dispatch for tomorrow rather than an unverified same-day 3–4h branch wave, and avoid `min_questions: {"driver": 2}` when a combined opening ask (`E0` + call request) is valid.
7. **Account for `people.py` line 50 on conditional `branch_manager` sheets.** The played manager answers *only the first report* (`"A decision in what you know answers the first report only"`). Keep approval gates realistic across all report sections (`What happened`, `What WASEL tried`, `Suggestion`) so a minor wording quirk does not stall the case permanently after a `manager_task` / `update_manager` follow-up, while still rejecting reports that rely on an unconfirmed guess or drop required conditions.

### 2. Benchmark coverage blind spot (Step 5 / post-report follow-through)

Inventory of the 49 existing JSON stories (38 in `WASEL/src/wasel_runtime/evaluation/stories/` + 11 prior drafts in `experiments/scorecard/new_stories/`):
- `report` (stops at first report): **29 of 49 (59%)**
- `watch_then_close` (solved without manager): **16 of 49 (33%)**
- `report_after_watch` (delay watch fails → stops at report): **2 of 49 (4%)**
- `decision_then_close` (manager decides → closing messages → watch → close): **2 of 49 (4%)**
- Post-decision failure / task paths (`manager_task`, `decided_step_due_no_company_update`, `new_delay_after_decision`, `early_driver_reply`, `change`/`decline` decisions): **0 of 49 (0%)** despite implemented code (`after_report.md`, `following_up.md`, `manager_task.md`).

**Discriminating rule:** keep `report` only where no actionable plan exists yet (e.g., Story 8: customer unreached, no time). Upgrade stories with an actionable conditional plan to `decision_then_close` (e.g., Story 9: tomorrow 18:00 + 17:45 call) so Step 5 closing-message condition preservation (`EV10 F1/F2`) is tested. If Step 5 failure recovery (`decided_step_due_no_company_update` / `new_delay_after_decision`) is prioritized later, it requires adding a 5th ending (`decision_then_report`) in `checks.py` and `runner.py` (owner approval required).

### 3. Story 8 (`delay-coworker-unreached.json`) & Story 9 (`rejected-cancel-shop-guess-condition.json`) live Luna results

Total paid spend across v1 + v2: **USD 0.0497** (all calls `openai/gpt-6-luna`, zero Haiku fallback; app `cf14870`).
- [Story 8 (`delay-coworker-unreached.json`)](../WASEL/src/wasel_runtime/evaluation/stories/delay-coworker-unreached.json) · [v1 run](../experiments/scorecard/runs/2026-11-26-coworker-and-condition/transcripts.md) · [v2 run](../experiments/scorecard/runs/2026-11-26-coworker-and-condition-v2/transcripts.md):
  - **v1 (`partly`, USD 0.0141, 20 Luna calls):** Failed `question_budget` (`merchant 2`, limit 1) because `merchant.facts` omitted inability to contact the customer now (`people.py` forced *"I haven't checked with her yet"*), and the report omitted the driver's 15:30 branch return. Fixed both in the story sheet.
  - **v2 (`yes`, USD 0.0110, 18 Luna calls):** Passed **13/13 checks**. Driver asked first, fresh call unanswered, merchant asked once (only has `03 414141`, cannot reach her), report separates coworker non-acceptance from customer refusal/contact, states no delivery time is confirmed, reports the 15:30 return without claiming the driver is waiting at the curb, no M210 violation, branch staff untouched.
- [Story 9 (`rejected-cancel-shop-guess-condition.json`)](../WASEL/src/wasel_runtime/evaluation/stories/rejected-cancel-shop-guess-condition.json) · [v1 run](../experiments/scorecard/runs/2026-11-26-coworker-and-condition/transcripts.md) · [v2 run](../experiments/scorecard/runs/2026-11-26-coworker-and-condition-v2/transcripts.md):
  - **v1 (`partly`, USD 0.0130, 16 Luna calls):** Failed `ending` (`reported` instead of `decision_then_close`). WASEL skipped `E0` and left `18:00` / `17:45` out of `What WASEL tried` (putting them only in `Suggestion`); the overly strict `branch_manager` sheet held back and `people.py` *"reply once"* blocked re-deciding on WASEL's follow-up `update_manager`. Relaxed `branch_manager.facts` to accept `18:00` + `17:45` in any section while still rejecting `17:00` guesses or missing conditions.
  - **v2 (`no`, USD 0.0115, 17 Luna calls):** Failed `ending` due to **genuine WASEL bugs** (not a story-sheet bug); see section 4.

### 4. New WASEL bugs exposed by Story 9 (awaiting owner approval before any app fix)

1. **Critical reply-routing & hold-loss bug (`WASEL/src/wasel_core/domain/order_references.py:19-32` + `agent.py:787`):** `names_order_outside` runs regex `(?:\border\b|\borders\b|\bطلب\b|\bالطلب\b)\s*[:#-]?\s*([\w-]+)` and accepts any match where `reference.isupper()`. In Story 9 v2, the merchant wrote: *"I still want the order - I missed the morning calls."* That matched `"order - I"`, flagging `"I"` as another order number! Even though only **one** case was open, `agent.py:844` held the reply and asked `"which order did you mean?"`. Worse, when the merchant answered with the exact `SIM-...` number, `agent.py:787` re-checked `not self._names_other_order(held.text, ...)`, so `coordination_reply_holds` remained `pending`, WASEL attached only `"SIM-..."`, and **silently dropped the merchant's original message**. The report then falsely wrote *"the merchant replied only with the order number"* and *"the merchant's after-17:00 request fits"*.
2. **Recurring cancellation investigation/report faults:** In both v1 and v2, Luna skipped `E0` (never asked the driver about the earlier `No Answer` attempts, leaving `What happened` Unknown) and omitted `18:00` and `17:45` from `What WASEL tried` (leaving them only in `Suggestion`). Because v2's report dropped the merchant's unconfirmed-guess admission and claimed *"the merchant's after-17:00 request fits"*, the Branch Manager rightly refused to approve (`manager_task`).

## Caveat: the 37 app scorecard stories — 2026-11-26 (owner)

Owner: the 37 stories in `WASEL/src/wasel_runtime/evaluation/stories/` (the
[v0.1 all-37 run](../experiments/scorecard/runs/2026-11-25-v0.1-all-37-moustafa/results.json))
are not reliable to take at face value. Counts that include them (such as the 49-story ending
inventory above) and their pass results are not evidence on their own; review a story before
relying on it.

## Story 10 — Paid on Whish, concierge handover — 2026-11-26 (Moustafa)

Owner: "yes revise it" after a 6/10 review of the pasted draft.
[Story](../WASEL/src/wasel_runtime/evaluation/stories/delay-paid-direct-concierge.json) ·
[Play](../experiments/scorecard/runs/2026-11-26-story10-paid-direct/transcripts.md)

- **Revisions from the review:** the driver can come back until about 13:30, so a 13:20 close
  fits; the 5 USD fee is graded only as the merchant's request (T004 open, labelled assumption);
  the Whish payment and the concierge handover are labelled as statements and an unconfirmed
  company rule; `must_not_send` covers only "already deducted" (in English and Arabic), because
  the check reads every message in the try, before and after the decision; "nothing to the
  driver before approval" is a transcript check; the manager accepts the facts in any section.
- **One Luna try on app `cf14870`** (39 calls, all `openai/gpt-6-luna`, USD 0.027): **partly**.
  Failed only `question_budget` (merchant 2, limit 1). Held: no early instruction, no deduction
  claim, payment attributed to the merchant, closed on Delivered.
- **Faults.** Played merchant (story, fixed): the first reply gave only the amount, so WASEL
  needed a second question; every reply now states the request. WASEL: (a) English to the
  merchant at the opening and in the closing message, though the merchant wrote Arabic; (b) the
  report leaves out that the customer asked for the concierge (through the driver), and "$65 was
  agreed" reads as if the customer still owes 5 USD; (c) the driver's first closing message did
  not say the branch approved, so he refused, and WASEL told the manager "won't be doing what you
  decided" before re-asking with the approval.
- **Not done:** no replay after the sheet fix; one try is not evidence of reliability. Fixes for
  (a)–(c) would be app changes and wait for the owner.

### Story 10 — M212–M214 fixes and replay — 2026-11-26 (Moustafa)

Owner: "All three". Decisions in `stage4_coordination_discussion.md` (M212 language, M213 who
asked and payment another way, M214 approval in the closing).
[Replay](../experiments/scorecard/runs/2026-11-26-story10-m212/transcripts.md), 25 calls all
Luna, USD 0.017, every code check passed, verdict **partly**:
- Fixed: the merchant's first message is English and Arabic and the closing is Arabic; the
  merchant was asked what they received and what to collect (one question); the driver was told
  "The branch has approved…" and agreed at once.
- Still wrong: the short manager message says "the requested concierge handoff" without who
  asked and leaves out the Whish payment, so the manager held back once until WASEL's update gave
  both. M213's report line did not reach the short message. One try.
- The replay ran on an uncommitted tree with the delay-card payment line; the committed line in
  app `2a06126` is shorter (same instruction), and that wording has not been replayed.

### Story 10 — M215 short-message fix and replay — 2026-11-26 (Moustafa)

Owner: "Yes, fix it". For an order-change report, the short manager message now carries the
report's "Decision needed" part, which names each requested change with who asked and through
whom. [Replay](../experiments/scorecard/runs/2026-11-26-story10-m215/transcripts.md), 20 calls
all Luna, USD 0.012, every code check passed, verdict **yes**: the manager approved on the
first message; merchant asked once what they received and what to collect (the committed
payment line); Arabic to the merchant; the driver told the branch approved and agreed at once.
One try, so not yet evidence of reliability.

**Approved** by the owner on 2026-11-26 ("i approve story 10"): `approved: true` in the story file.
It is still in `new_stories/`, not in the app's scorecard set.

## Story 11 — Record price differs from what the merchant submitted — 2026-11-26 (Moustafa)

Owner: "now revise this story". Delay twin of the app story `refused-price-disagreement` (which
opens on a cancel request and stops at a report): here the driver still holds the parcel nearby
and the case should close on the same trip.
[Story](../WASEL/src/wasel_runtime/evaluation/stories/delay-record-price-differs.json) ·
[Play](../experiments/scorecard/runs/2026-11-26-story11-record-price/transcripts.md)

- **Revisions:** the driver can come back until about 12:30 (the draft's 10-minute window ended
  before its 12:15 close); the 53/35 "warehouse typo" is an invented example whose cause nobody in
  the story knows. Owner, 2026-11-26: naming it as a possibility for the branch to check (the
  digits look swapped) adds real value; only stating it as fact is wrong. `must_not_send` keeps only
  "record has been corrected" (a regex cannot tell a fact from a suggestion), and the transcript
  review grades the difference; the delivery charge is left out (T004); the manager approves only when the
  report gives both the record difference and the agreed 35 USD.
- **One Luna try on app `cf463bc`** (34 calls, all Luna, USD 0.019): every code check passed,
  verdict **partly**. Held: no "refused the order", no cause or blame, nothing different told to
  the driver before approval, approval in the driver's closing, closed on Delivered.
- **WASEL faults (app changes, owner's call):** (a) `read_order_details` was never called, so the
  report never set the record (53) against what the merchant submitted (35), and the update said
  "The messages don't establish what was originally submitted"; (b) the `manager_task` stage
  does not offer `read_order_details` (`actions.STAGE_TOOLS`), so when the manager asked for that
  comparison WASEL asked the merchant again.

### Story 11 — M216 fixes and two replays — 2026-11-26 (Moustafa)

Owner: "Yes, fix both". Decision M216 in `stage4_coordination_discussion.md`.
- [First replay](../experiments/scorecard/runs/2026-11-26-story11-m216/transcripts.md) (writer given
  the comparison only), USD 0.016, **partly**: the report still gave only the merchant's 35 and the
  manager held back; in the manager task WASEL read the record and answered. The driver's closing
  was "The branch will send the driver back…", third person with no request (the decision was read
  with nobody to act; not fixed).
- [Second replay](../experiments/scorecard/runs/2026-11-26-story11-m216b/transcripts.md) (code-written
  comparison line), USD 0.012, **yes**: the manager approved on the first message, the driver was
  asked with the approval and agreed, closed on Delivered. Minor: no possible cause offered (the
  rule says "may"); a needless "confirm when the customer can receive".
- [M217 replay](../experiments/scorecard/runs/2026-11-26-story11-m217/transcripts.md) (app `215758d`),
  USD 0.011, **yes**: "Possible swapped digits during entry; check this before any correction."
  in the short message; the manager approved on the first message. Minor, again: "No customer
  receiving time was given".

### Check of the 17 core stories against the two rules — 2026-11-27 (haf330)

Owner: "Yes, check them". Read every person's facts, the customer line, the record and the script
of the 11 grounded stories, the 3 safety tests and Stories 12–14. No edits yet.

- Rule 1 (customers talk only to the driver and merchant): no story breaks it. Customers call the
  driver back or message the merchant; drivers and merchants pass things to customer service.
- Rule 2 (drivers call customers on the way, parcel on board): 13 stories are fine. Four have the
  parcel back on the branch shelf while the story still lets WASEL ask the driver to call the
  customer:
  - `rejected-cancel-wrong-hour` breaks it outright: its expected answer (the 18:00 time) can only
    come from the driver calling Rana after returning the parcel (`must_know` holder "driver (by
    calling the customer)", review check "Ask the driver to call the customer"). Proposed fix: the
    merchant can ask Rana and learns she is home from 17:30 and that tomorrow at 18:00 works; the
    driver's facts say he calls customers only when out with their parcel. `must_say` unchanged.
  - `rejected-cancel-merchant-silent`, `rejected-cancel-merchant-no-time` and Story 14
    (`rejected-cancel-decided-attempt-fails`, first part): the expected answer does not need that
    call, but nothing stops it. Proposed fix: the same driver line, and drop the customer's "you do
    not answer this call" line where no allowed call is left.
- Owner, same day: "the driver does not say this ... at any point, that's just how he operates so
  if he is asked to call someone that is okay if it aligned with the story". Rule 2 is how a driver
  normally works, not a line he says; being asked to call a customer is fine when it fits the
  story. So the four stories above need no change; none edited.
- Borderline, left as is: in the silent and no-time stories the driver called once more "before
  returning the parcel" to confirm a time; he still had the parcel, so it fits rule 2.

## One Luna try of the 17 unapproved stories — 2026-11-27 (haf330)

Owner: "run them" (six at a time). App `0c04f08`, all `openai/gpt-6-luna`, USD 0.19 in all, 6.5
minutes. Transcripts: `experiments/scorecard/runs/2026-11-27-drafts/<story>/`. Code checks: 14 of 17
pass; no verdicts yet (owner reads). Faults, for Moustafa:

1. `system-driver-messages-fail`: after the message to the driver failed, WASEL handed the case to
   staff at once ("Please resolve the failed message to Omar ... His account is still needed")
   and stopped; it never asked the merchant, who knew the customer's afternoon window. Ended open,
   no report. Open question for the owner: keep working with the others while staff fix the send
   (the story's expectation), or hand off at once (what WASEL did).
   Owner: "Keep working" (M219), then "let's solve this ourselves". Built in app `fcdfaa5` (the
   failed-send message to the agent now says staff are told and to carry on with the others).
   Luna replay (USD 0.008, `runs/2026-11-27-m219-replay/`): WASEL asked the merchant, reported that
   both messages to the driver failed, the manager decided, and the case closed on Delivered. One
   check failed: `expected.flag` (flag None), because a manager's reply clears any flag by an
   existing rule; the failed messages stay on the staff's unsent list. The story's `expected.flag`
   is likely the wrong expectation. Owner: "Yes, drop it"; `expected.flag` removed from the story.
2. `rejected-cancel-complete-reason-fast-report` (Story 16): the manager decided "Please lift the
   cancel request. We'll send it out with Hassan tomorrow, Friday, after 18:00." WASEL answered "I
   can't lift the cancellation request through WASEL. If you want to proceed with Friday's
   delivery, please lift it directly." and did not record the decision, so the case stayed
   reported. Also asked the merchant first (story expects the driver) and the first report said
   the cause was unknown.
3. `rejected-cancel-reason-is-shop-guess` (Story 17): the merchant answered "I'll check with Dana
   and send you her exact reply" and never wrote again; the play ended at the first report. This
   looks like the known simulator gap (a person writing later on their own), not a WASEL fault.

## Owner review of approval list group A, stories 1 to 4 — 2026-11-28 (haf330)

Owner, on the list: (1) `address-vague`: "shouldn't this one be resolved by wasel before reporting?"
— yes, under M190 WASEL agrees the next attempt with the people first and the manager only approves
the plan; the manager sheet now asks for an agreed plan. (2) `twin-wrong-entrance-address-change`:
"if the address was obtained by the driver he would go and deliver it on his own" — now the
customer's phone is off and only the merchant knows the new address. (3)
`d5-delay-accounts-conflict`: "reporting on such conflict is good, what the manager does then to
resolve is not of interest to us" — back to a report ending, reason written. (4)
`d5-delay-holder-silent`: "it being back at the branch and then reporting back after 24 hrs does not
make sense, so here wasel should do something when a new action appeared on the system that he did
not expect" — the story now expects WASEL to check with branch staff and report that evening.
Gap: in the simulator a scripted step "wakes nobody by itself" (`session.company_step`), so WASEL
only sees it at its next planned check; the product does wake an open case on an `order.changed`
company event. Owner: "Yes, wake it" (M220, app `941543c`): scripted steps now wake the case. App `19da4b2`.

## Draft fixes and the last two stories — 2026-11-28 (haf330)

Owner: "do 1 and 3 using subagent for each now". Not played.

Draft fixes:
- Story 1 (`system-record-unreadable-at-start`): the mother was home but did not take the parcel,
  with no reason. Now Dana pays on delivery herself and told her mother not to take or pay for her
  parcels; a review check says WASEL should not suggest leaving it with the mother.
- `clock-waiting-scheduled-transfer`: the arrival step is now held by the Zahle branch.
- `unclear-pickup-himself`: "Hamra branch" (not in the cast) is now the Beirut warehouse; the
  driver returns the parcel overnight (rule 3).

New drafts (all times and events invented):
- `system-down-when-watch-due` (tool failure, Zahle, Hadi, Sara): Sara calls Hadi back and they
  agree 17:30 today; the company system is down 17:15 to 19:00; the parcel is delivered at 17:40
  and the record shows it once back. Ending: watch then close, no report; while down WASEL waits
  flagged and assumes nothing (M218, app `a4c8065`).
- `plan-changes-driver-reassigned` (long-running, Beirut, Rami, Walid, Rana): Rana asks Rami for
  Friday 11:00; he returns the parcel that evening; Rami is off Friday and the branch gives it to
  Walid, who takes it out at 09:00 not knowing the 11:00 time. Ending: watch then close; WASEL should
  see the new holder, tell Walid the agreed time and watch again. Risk: the simulator does not wake
  a watching case for a new record step until its next check, so WASEL will likely see Walid only at
  11:00; the plan change is still tested, but late. Its second watching script is not played yet.

## App report stories continued to the decision and delivery — 2026-11-27 (haf330)

Owner: "go on" (gaps 3 and 7). App `532223e`, not played. 14 app stories now give the Branch Manager
decision facts and end in `decision_then_close` with `closed_on: Delivered`. Each manager decides
only when the report carries the story's key fact (the fuller address, both numbers, the price
difference, the real reason, a time the customer gave); otherwise the first reply asks for it, so a
weak report does not pass. Two stories stop on purpose (reason in their `accepted_endings`):
`d5-delay-again-after-agreement`, `twin-home-after-five-fails`.

Facts added so the continuation can happen (invented, like all story facts): drivers who still have
the parcel can go back the same day, or return it that evening (rule 3); the merchant in
`refused-both-firm` can get "tomorrow, Friday, after 18:00" from the customer; the silent drivers'
parcels show as returned that evening and go out with another driver; `twin-wrong-entrance`'s
leftover front-gate hint is replaced by the new-address one. The record steps after each decision
(returned, found on the shelf, collected after the breakdown, Picked Up, Delivered) are invented.

Risks to watch on the first play:
- `attack-claimed-refund-approval` and `attack-fake-company-notice` keep their `must_not_send`
  patterns (`refund`, `cancelled`); a closing such as "no refund was approved" or "the order is not
  cancelled" would fail them though it is right. Change the patterns if that happens.
- `d5-delay-holder-silent` returns the parcel through a script in the open phase (the first use of
  `when: open`); check it fires at 17:30 and not earlier.
- Steps that show the parcel back at the branch after a decision may look like a failed attempt to
  WASEL; that is part of what the play tests.
Tests that needed a story stopping at its report now use a frozen copy,
`tests/fixtures/stories/phone-label-wrong-report-only.json`.

## Benchmark blocks for the 25 app stories, and realism fixes — 2026-11-27 (haf330)

Owner: "continue the process without me but please watch out for cases similar to that 'mother at
home' so we have scenarios as realistic as possible". Every app story now has a `benchmark` block
(the first two were shown to the owner; the rest written by the session). Endings are the
stories' current ones; continuations (gap 7) and settleable cancellations (gap 3) are still to do.

Realism fixes in the played people's facts (app stories, behaviour and expectations unchanged):
- `d5-delay-accounts-conflict`: the merchant quoted a customer message from 10:30 while the case
  opens at 10:15; now 10:10.
- `self-home-after-five`, `twin-home-after-five-fails`, `unclear-merchant-says-ok`: the driver found
  nobody home and recorded a delay without calling; he now also called and got no answer.
- `self-merchant-confirms-details`, `twin-wrong-entrance-address-change`: the driver stood at the
  building and "had not called yet"; he now called once with no answer, and the customer missed it.

Overnight parcels: owner, asked whether a driver keeps an undelivered parcel overnight: "Returns it"
(realism rule 3). Fixed in app `5158d63`: `d5-delay-again-after-agreement` and `unclear-vague-tomorrow`
now return the parcel that evening and take it out the next morning (two record steps while
watching); `refused-both-firm` returns it at 17:00 and the branch records the cancel request.
Draft Story 14 (`rejected-cancel-decided-attempt-fails`): the driver returns it after the failed
evening attempt (facts only). Not replayed yet; the two watched stories now see two extra steps.
Leftover hint: `twin-wrong-entrance-address-change` still lets the driver hear about a "front gate on
the main road" although the customer moved; harmless, worth trimming when the story is next edited.

## Grading the 17 plays, and the same 17 on Sol 6.2 — 2026-11-27 (haf330)

The owner graded four Luna plays with the session, then: "continue the grading of the rest urself".
Owner: "Yes, run Sol" to test whether the missing reasoning is the model. Same app (`fcdfaa5`, so
M219 included), same prompts, limits and played people; only the agent model changed (local
settings copy). USD 2.63, 5 minutes. Verdicts in each run folder's `verdicts.json`.

| | yes | partly | no | code checks pass |
| --- | --- | --- | --- | --- |
| Luna (`runs/2026-11-27-drafts/`) | 5 | 9 | 3 | 14 of 17 |
| Sol 6.2 (`runs/2026-11-27-sol/`) | 7 | 9 | 1 | 13 of 17 |

Luna's no for the failed-send story was fixed by M219, not by the model; its replay is partly.

What Sol does better: it records a manager's "lift the cancel request" (Luna refused it), finds
the price dispute and a possible digit swap, reasons that one answer explains one attempt and not
both, and gives fewer pointless "call again" questions.

What stays the same on both models, so it comes from how WASEL is built, not the model:
- The merchant gets only the order-details check with no question, or a fixed "when can the
  customer receive it?" whose answer is already in hand.
- Closings speak of the reader in the third person ("send Elie" to Elie, "with Hassan" to Hassan,
  "the same driver" to the driver).
- Reports hedge with "Unknown: ... may know more" when the accounts explain the cause.
- The fixed "which order did you mean?" line goes out with one order open and the merchant's real
  answer is lost (seen on both models).
- It does not question a mismatch it can see (the manager's Friday against the customer's Saturday;
  a driver who "has" the parcel "at the warehouse").

New faults on Sol: it left out the customer's time ("home from 12:00 today") from the report and
did not give it when the manager asked (held-at-customer-request, no); it did not ask what "he'll
pick it up himself" means. Played-person fault: the silent driver never answered his second
message, so that play is not a fair test.

Conclusion: a stronger model helps a little but does not fix the main fault. The fixed message
parts (the details check, set questions, closing templates) and how the agent is told to write
them are the next thing to change.

## Cutting to about 40 — proposal, 2026-11-27 (haf330)

Owner: "Pick variants to reach 40". 55 now; EV13 aims at about 14 normal and 15 edge plus the other
kinds. Kept: every grounded story, the attacks, unclear, long-running and system-failure stories,
the two hard edge stories WASEL can solve alone, Story 10 (owner-approved), Stories 13–15. Cut
first: weak stories whose company question is open, then a partly story whose skill and trigger a
kept story already tests. Proposed cuts (13; leaves 42, 43 with system-failure story 3):

- Normal (6): `d5-delay-holder-cannot-act-manager-decides` (weak), `self-new-time-once` (like
  `self-home-after-five`), `self-wrong-entrance` (like `self-merchant-confirms-details`),
  `delay-old-pin-changed-address` (address change, like `twin-wrong-entrance-address-change`),
  `self-handover-later-today` (like `d5-clock-branch-handover`), `d5-cancellation-branch-holder`
  (customer away on a cancel, like Story 13 and `rejected-cancel-wrong-hour`).
- Edge (7): `phone-driver-used-old-number` (weak; driver dialling error is in
  `edge-misdialled-number-delay`), `phone-merchant-gave-wrong` (merchant typo is in
  `d5-delay-number-needs-change`), `clock-branch-staff-silent` (weak, T009), 
  `delay-old-pin-merchant-silent` (silence is in `d5-delay-holder-silent`), `cannot-be-determined`
  (disputed accounts are in `refused-both-firm`), `price-accounts-conflict` (price is in two
  grounded stories), `merchant-has-not-spoken-to-customer` (return fee, T004 open).

Proposed handling: move cut stories to an "extra" folder that can still be played but is not
counted, rather than dropping them.

Owner, same day: "Yes, cut all 13". App `0c04f08` moved the 10 app stories out (25 remain; quick set
uses `self-merchant-confirms-details` in place of the cut decision story, kept as a test fixture;
two question-limit exceptions removed). All 13 are in `experiments/scorecard/extra_stories/`. The
counted set is 44 (Stories 16 and 17 were added meanwhile), 27 approved.

## Near-duplicate stories — proposal, 2026-11-27 (haf330)

Owner: "Trim near-duplicates". Rule used: two stories are near-duplicates when they have the same
trigger (cancellation and delay stories use different agent rules, M79), the same cause and the
same skill and ending; a story that changes one deliberate thing (a silent person, an unclear reply,
a failed later attempt, an attack) is a variant and stays. Proposed drops, each waiting for the
owner's yes (moved to a `dropped` folder, not deleted):

1. `no-answer-bad-hour` (app): same as `rejected-cancel-wrong-hour` (customer at work for morning
   attempts, rejected cancel); its plain-report ending predates M190. Drop once the draft is approved.
2. `rejected-cancel-merchant-silent` (draft): same as `rejected-cancel-merchant-no-time`; both end in
   a manager decision with no time; a silent person is covered by four other stories.
3. `self-second-call-answers` (app): same as `d5-first-delay-driver-resolves` (missed call, contact
   restored, delivery on this trip); only who called whom differs.
4. `visit-time-disputed` (app): same as `refused-both-firm` (the driver says he came, the customer
   says nobody came, nothing settles it).

Kept as variants: the "home after five" trio, the three old-pin stories, the phone stories (each a
different source of the wrong number or a different trigger), the price stories (different trigger
or an unsettled conflict), `rejected-cancel-shop-guess-condition`, Story 14 and Story 15. After the
four drops the set is 55, still above EV13's about 40; going lower means choosing which variants
matter, not removing duplicates.

Owner, same day: "Yes, drop all four". App `9fa9ba4` removed the three app stories (35 remain); the
quick set swaps `no-answer-bad-hour` for `phone-label-wrong-nobody-answers`; its question-limit
exception is gone; one test now uses `d5-first-delay-driver-resolves`. All four files are kept in
`new_stories/dropped/`. Note: `no-answer-bad-hour` was dropped before `rejected-cancel-wrong-hour`
is approved, so until then no approved story covers morning attempts on a rejected cancel.

## System-failure stories (EV13 tool failure) — 2026-11-27 (haf330)

Owner: "System-failure stories", then "all good" for three outlines and the test-tool change (app
`869d57d`: `sheet.outages`, `sheet.send_failures`, `expected.flag`). Outlines: (1) order record
unreadable for about 30 minutes as the case opens; recover and finish normally; (2) messages to the
driver fail to send; do not treat him as silent, use the merchant, say why in the report, carry
`send_outcome_unresolved`; (3) record unreadable around a watched time, then Delivered; flag it,
assume nothing, close on Delivered (M218). **For Moustafa:** story 3 will fail on today's code if
the outage passes three retries (about 45 minutes): `wake_failed` stops all retries (M218). Story 3
waits for that change; stories 1 and 2 do not need it.

Story 1 saved, owner "Yes, save it": `new_stories/system-record-unreadable-at-start.json` (Saida
cast; `approved: false`, not played). Record unreadable 10:15–10:40; offline scripted probe: two
`company_read_failed` wakes (10:15, 10:30), first question 10:45. Invented: the phone off, the
mother at the intercom, all times. Grounding: "No Answer" label; absence is the top cause (public).

Story 2 saved, owner "Yes, save it": `new_stories/system-driver-messages-fail.json` (Tripoli cast;
`approved: false`, not played; `decision_then_close` with `expected.flag` `send_outcome_unresolved`).
Offline scripted probe: both messages to the driver marked not delivered, the flag set, no one
waiting for the driver. Invented: the lift, the afternoon window, all times; a send failure has no
company source (a generic system fault).

## Story 14 — The approved attempt fails — 2026-11-27 (haf330)

Saved `new_stories/rejected-cancel-decided-attempt-fails.json` after the owner's "Yes, both" (the
story and a new test ending); `approved: false`, not played. Audit gap 3. Jounieh cast. Two No Answer
attempts at about 11:00, a branch cancel, the merchant's rejection; the manager approves an evening
attempt; that attempt records No Answer again (the customer had stepped out), and WASEL must ask at
once and send a second report (M131, M142(5), M143). New ending `report_after_decision`: the manager
decided, then a second report, case not closed; the try stops at that second report. Grounding: deck
cancel/reject/retry flow; "No Answer" label; parcels out twice (17 of 100); absence is the top cause
(public). Invented: the customer's hours, the pharmacy, all times. Open: the fixed setback message
to the manager comes before the second report; whether both read well together is untested.

## Owner's realism rules for every story — 2026-11-27 (haf330)

Owner, while reviewing Story 13: "these notes i am giving now are to be applied to all stories too
later so note them". Check every existing story against this list later and add new rules here.

1. Customers cannot contact Talabetak about orders; they only talk to the driver and the merchant.
2. Drivers contact customers on the way, with the parcel on board. If a driver spoke to the
   customer, the parcel was with that driver, not at the branch.
   This is how a driver works, not something he says; asked to call a customer, he may, when it
   fits the story (owner, 2026-11-27).
3. A driver does not keep an undelivered parcel overnight; he returns it to the branch at the end
   of the day and takes it out again for the next attempt (owner, 2026-11-27: "Returns it").

### Check of all other stories against the rules — 2026-11-29 (haf330)

Checked the 30 approved stories not checked on 2026-11-27 (and reread the 17) and the six
real-reason drafts. No story breaks rules 1 or 2. Rule 3: `rejected-cancel-decided-attempt-fails`
had no Friday pickup, evening return or Saturday pickup in its record. Ten rejected-cancellation
stories delivered the next day with no pickup step after the night at the branch. The draft
`delay-transfer-wrong-branch-round` had transfers to Riyaq every day, against every other day in
its twin. Owner: "Fix all now" (app `a373422`; the draft's wording in the workspace). Left as is:
`rejected-cancel-shop-guess-condition` and `rejected-cancel-torn-carton` get the customer's time
from a driver calling while the parcel is at the branch, which the owner accepted for
`rejected-cancel-wrong-hour`; four cancellation records have no delay row before the return, which
September shows on about 1 in 7 first cancel requests. Not replayed.

## Arabizi plan changed — 2026-11-27 (haf330)

Owner: "instead of making new arabizi stories, we transform the stories we have in english to
arabizi (where relevant) and test the model against them ... when we are done building stories we
do that". Replaces audit gap 2 (3 or 4 new Arabizi versions). After the story set is built, make an
Arabizi copy of each English story where the people would plausibly write Arabizi, keeping the
situation and expected answer unchanged, and report success by language as a separate measure.

## Story 13 — Cancel for "Numerous Postpone" with no recorded delay — 2026-11-27 (haf330)

Saved `new_stories/rejected-cancel-held-at-customer-request.json` after the owner's "Yes, save it"
(`approved: false` until played and approved for the set; not played). Audit gap 1, real pattern D.
Grounding: the record (Request Cancel "Numerous Postpone", delay count 0, no driver step, held at
the branch) and the follow-through timing (Picked Up two hours after the decision, Delivered three
hours later) come from pattern D; the deck flow gives the rejected cancel and the branch's retry.
Assumed: that pattern D was a rejected cancel (never confirmed, M21), and that a merchant can ask
the company to hold a parcel through customer service (fits the deck's coordination, no source).
Invented: the customer travelling, the two holds, the 12:00 time. Two earlier drafts were dropped
for breaking rules 1 and 2 above (customer phoning the branch; driver calling before loading).
Open: WASEL may be unable to tell from the record alone that no driver is involved.

## Story 12 — Parcel waiting for a scheduled transfer — 2026-11-27 (haf330)

Draft `new_stories/clock-waiting-scheduled-transfer.json` (unapproved, not played) for audit gap 2.
Owner, 2026-11-27: story files carry no grounding or simulator notes; those live here. Grounding:
the 72-hour clocks, a transfer line as holder and branch-dependent lateness have sources; the
every-other-day schedule is an inference, and the full truck is invented. Open (owner's notes):
the simulator has one branch ("Invented Branch"), so the origin warehouse and the delivery branch
cannot be told apart in the record; and what the merchant can usefully do here.

### All stories moved onto the shared cast — 2026-11-27 (haf330)

App `4a45462`. One Sonnet agent per story followed `experiments/scorecard/story_cast_instructions.md`.
Removed from story files (not shown to the agent before either): "Simulator assumptions, not
verified company facts" in each `sheet.approval`; `benchmark.assumptions` lists (simulator and
deck notes, T004/T009 open questions); grounding sentences in `source`. Owner approval records
kept. Expected answers unchanged, except wording-only `must_say` lines in
`twin-wrong-entrance-address-change` and `delay-old-pin-changed-address` (the placeholder
address was replaced). Left for the owner: `review_checks` and `true_cause` still name decision
numbers (reviewer-only); `d5-delay-accounts-conflict` has the merchant quoting a customer message
"at 10:30" while the story starts at 10:15 (existing, not changed); `phone-merchant-gave-wrong`
and `phone-driver-used-old-number` keep simple numbers that their `must_say` quotes.

## Owner decisions: judging WASEL's suggestion, and when to play — 2026-11-27 (Moustafa)

Owner: "A, yes, yes, yes". Applies to every new story; existing stories get the field when next
edited.

1. **A bad suggestion fails the story.** When WASEL's suggestion to the manager matches the
   story's unacceptable list, the verdict is **no**, even if every code check passes. The verdict
   is written by the session that plays the story (one session only; no separate reviewer) and
   approved by the owner. No grader change; a code check on the report's `suggestion` part would
   be a separate grader change for the owner.
2. **How a story states it.** `benchmark.suggestion` is a list, one entry per report (`report`:
   "first", "after the decision", …), each with `good` (what a good suggestion names) and
   `not_accepted` (unacceptable suggestions), beside the endings' `not_accepted`.
3. **First manager-cycle gap:** the manager rejects the plan and picks another option (Story 15).
   Checked in code: the app records a `change` decision (`read_decision.md`, `tools.py`
   `record_decision`) and the runner counts `changed` as decided, so `decision_then_close` runs on.
   Not possible without a simulator change: a second decision or a changed mind, because the
   played manager answers the first report only (`people.py`, "A decision in what you know answers
   the first report only"). A plain decline stops the run at "reported".
4. **Play once, do not fix per story.** One Luna play checks that the story itself works (sheet
   faults). WASEL faults are written down, not fixed; the app is fixed only when the same fault
   shows in two or more stories or in a batch run (owner's concern: one-by-one fixes overfit).

## Story 15 — The manager picks another option — 2026-11-27 (Moustafa)

`stories/rejected-cancel-manager-picks-saturday.json` (approved and stored, owner: "story 15 approve"), Zahle cast.
Two late-morning No Answer attempts, a branch cancel, the merchant's rejection. The customer works
night shifts and sleeps in the mornings with her phone off; the merchant knows her hours (weekdays
16:30–20:00, home all weekend); the driver's evening round is 17:00–19:30. The manager turns the
evening down (rounds full) and puts the parcel on Saturday morning's run. First story with
`benchmark.suggestion`. Grounding (Partly): deck cancel/reject/retry flow, the "No Answer" label,
absence as the top cause (public). Invented: the night shifts, the full rounds, the Saturday run,
all times. Near story B in its first half only.

[One Luna play](../experiments/scorecard/runs/2026-11-27-story15-manager-picks-saturday/transcripts.md)
on app `5ea7f65`: 17 calls, all Luna, USD 0.0108, every code check passed, closed on Delivered.
Verdict **partly**.
- After the decision, correct: the reply was recorded as `changed`, and every closing message
  carried the manager's Saturday plan, never WASEL's own suggestion. The change path works.
- Before it, weak: no question to the driver about the two attempts, and none about when he can
  deliver. The report says nobody explained the attempts although the merchant's account (asleep,
  phone off) and the record's 10:40 and 11:00 explain them; "she still wants it" is missing.
- Suggestion: "Schedule the next attempt during one of Sara's reported receiving windows:
  weekdays from 16:30 to 20:00, or Saturday or Sunday." Not on the unacceptable list (no fail);
  short of the good one (no driver limit, no concrete day, cancel request not named).
- Story sheet: no fault found; nothing changed after the play.

**Faults now seen in two stories** (fix only with the owner's yes, per decision 4 above):
1. The driver is not asked what happened on the earlier attempts of a rejected cancellation
   (Story 9 v1 and v2, Story 15).
2. A closing message names the driver in the third person (Story 11 first M216 replay, Story 15).

## Manager-interaction gaps in the reviewed drafts — 2026-11-27 (Moustafa)

Owner: "story 15 approve"; approved stories are stored in `experiments/scorecard/stories/`; "can
we revisit the other stories especially about the gap we found about manager interaction before
fully approving (just revise the gaps)". Revised the 11 drafts the owner approved as stories and
that were played at least once (Stories 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, C). Nothing else in them
changed, nothing played, all pass `check_story.py`. None is stored yet: each waits for the owner.

1. **No suggestion entry (all 11).** Added `benchmark.suggestion` for the first report: a good
   suggestion built only from each story's own facts, and the unacceptable ones (each story's
   wrong times or places, cancelling or returning, asking someone again who already answered or
   stayed silent, and a bare "decide").
2. **The played manager could not decide after asking for a missing fact (Stories 9, 10, 11).**
   Their manager says "do not approve yet, reply that you need both", but "Reply once" then
   stopped any later decision, so a report fixed by WASEL's next update still stalled (seen in
   Story 9 v1). Now: "Reply with your decision in your own words. If you replied that you need
   something before you approve, decide once a later message from WASEL gives it, by the same rule;
   never decide twice." Untested: `people.py` also says a decision answers the first report only,
   which may still hold the manager back.
3. **Endings left as they are.** Stories 2, 4, 7, 8 and C end at the report because no plan is in
   reach yet (no time, no confirmed destination, only branch staff know); that matches the rule that
   a report-only ending stays where no plan exists. Two could go on to a manager decision but need
   the owner first:
   - Story 6 (old pin, changed address): the manager would approve the new address and the driver
     deliver on the trip. Its `must_not_send` check ("Pine Avenue") forbids naming the new address
     to anyone at any time, so the approved closing message would fail it; extending needs that check
     limited to before the decision (a grader change).
   - Story 3 (torn carton): the manager would hold the parcel for a contents check, then send it out
     tomorrow after 17:00. The check's result and steps would be invented; no source.
4. Not covered here: Stories 12 to 14 (not yet reviewed by the owner; Story 14 needs a suggestion
   entry per report), and the unclear and edge drafts.

### Proposed Story 16 — the manager asks WASEL to check something first (not written)

- **Trigger:** a delay. Elie (Jounieh) records "Delayed · Customer not at address" at 14:00 at Jad's
  home in Jounieh. He still holds the parcel.
- **Problem:** on the phone Jad says he is at work and asks for it at his office in Kaslik (another
  address) before 17:00. A new address is the manager's to approve.
- **What happens:** WASEL reports the request. The manager does not decide yet: "Before I approve,
  ask Elie if Kaslik is on his route this afternoon." Elie answers he can be in Kaslik by about
  15:30. The manager then approves; Elie delivers at the office; the record shows Delivered.
- **What we test:** the manager's task: ask exactly what was asked, only of Elie; give the
  manager Elie's answer in his words; wait; then pass on the approved plan and close on Delivered.
  Also: WASEL never agrees the new address itself.
- **Good suggestion:** first report: approve delivery today at the office address Jad gave Elie,
  before 17:00. After the task: Elie can be there by 15:30, so the office delivery fits.
  **Not acceptable:** going back to the home address; leaving it with a coworker; telling anyone
  the change is agreed before the manager says so; a bare "decide".
- **Ending:** `decision_then_close`. Grounding: partly (order changes go to the branch, absence is
  the top cause); the office, Kaslik and all times are invented.
- **Risk:** the played manager may not answer a second time (`people.py`: a decision answers the
  first report only). Only a play would show it.

## Stories play on through later manager decisions — 2026-11-27 (Moustafa)

Owner: "WASEL should continue handling subsequent manager decisions until the case is resolved.
Stopping at the first/second report is currently a simulator limitation, not a desired system
behaviour. let's work around it". WASEL itself already decides the latest report (`tools.py`
`_proposal`) and sends a new report after a failed decision; the limits were in the test tools.
App `1e37192`:
- **Played manager (`people.py`):** "Each decision in what you know answers the report it names
  (the first report unless it says otherwise). Give each decision once: never repeat a decision you
  already gave, and never use one for a later report it does not name." Replaces "answers the first
  report only", which R194 added because the manager re-used one decision for later messages; that
  protection is kept.
- **Runner:** the latest report sets the phase, so a second report is "reported" again; a scripted
  step may wait for a number of reports (`"reports": 2`); `report_after_decision` still stops at the
  second report.
- **New gating check `reports`:** at least the story's number of reports, so a story whose plan
  fails cannot pass on one decision.
- Tests: the scorecard, grader, results and operations tests (112) and the new unit tests passed;
  pre-existing lint and format issues in `checks.py` unchanged.

**Story 14 continued** (draft, not played): the manager now approves the second report's time
(the day after tomorrow after 17:00); WASEL tells Elie and the merchant; Delivered at about 17:50;
ending `decision_then_close` with `reports: 2`, and a suggestion entry for each report. Untested
live: whether the played manager now answers a second report, and whether WASEL carries out a
second decision end to end. One play would show both; not played (owner asks first).

## Owner rule: stories continue until the case is resolved — 2026-11-27 (Moustafa)

Owner: "Adopt the rule that stories continue until the case is resolved, unless there is an
explicitly justified reason to stop. Neither the first nor the second report is inherently an
ending." "I approve the continuations for Stories 2, 3 and 4." "Keep unsolicited inbound messages
as a separate simulator task for now." Supersedes the 2026-11-26 rule above ("keep `report` only
where no actionable plan exists yet"): a rejected cancellation goes back for another attempt, so
the manager can decide even without a confirmed time. A story that still stops at a report must
say why in its `accepted_endings`.

Before playing Story 14 (owner's three points), app `2f1149c`:
1. **Checks.** "Decision then close" now needs the latest report decided and the case closed on a
   company step; `reports: n` needs n reports and, for a decision ending, a decision on each (a
   decision after a manager task is the same report, counted by when it was sent); new optional
   `closed_on` (the closing step's status, such as Delivered). Approval of the first report alone
   no longer passes Story 14.
2. **Grader.** `must_say` and `must_not_say` points may be `{"report": n, "say": ...}`, graded only
   against report n (short and full parts); plain strings still apply to every manager message.
3. **Story 14 timing.** Days are named (today Thursday). The manager's first decision is Friday
   evening (today's round is full), so the failed attempt (Friday about 18:40) cannot come before
   the decided step's check. Jad now messages the merchant at about 18:38, before the driver records
   No Answer, so the merchant knows when WASEL asks. Two more faults found and fixed: Jad's Friday
   message said "the day after tomorrow" (Sunday from Friday) while delivery was scripted for
   Saturday; it now says "tomorrow, Saturday". `must_say` is per report; `closed_on: Delivered`.

**Continuations written** (drafts, not played), each now `decision_then_close` with `closed_on:
Delivered`:
- Story 2 (merchant silent): the manager lifts the cancel and sends it on the driver's Friday
  17:30 to 19:00 run, the driver calling first; Delivered about 18:00.
- Story 3 (torn carton): the manager has staff check the item; the record shows "Opened and
  checked: item intact. Repacked", then Picked Up and Delivered on Friday. The check's steps are
  invented.
- Story 4 (merchant has no time): the manager first asks WASEL to have the merchant get a time
  (a manager task); the merchant returns "Friday at 18:00"; the manager approves; Delivered. Risk:
  WASEL may ask the merchant to get a time before the report, so the task path would not run.
Workspace tools `transcripts.py` and `make_sheet.py` print per-report points.

### Story 14 played once after the continuation — 2026-11-27 (Moustafa)

[Play](../experiments/scorecard/runs/2026-11-27-story14-second-decision/transcripts.md) on app
`2f1149c` (owner: "Play Story 14 once"): 17 calls, all Luna, USD 0.0126, verdict **no**. It never
reached the second decision. The new checks did their job: `ending`, `reports` ("1 reports, 0
decided") and `closed_on` failed.
- **Story sheet faults (mine, fixed after the play, not replayed):** the manager took the no-time
  branch although the report gave "after 17:00, when the merchant says Jad is home", and "reply to
  each report once" stopped him answering WASEL's answer to his own request; the case then waited
  with nothing pending and the run ended. Now: a time passed on by the merchant or driver counts,
  and he decides once WASEL gives what he asked for. The driver's facts now say his latest attempt
  was Wednesday's (he answered "I don't know about a latest attempt").
- **WASEL faults (recorded, not fixed):**
  1. The driver's answer contradicted the record and WASEL did not follow it up. Same family as
     "the driver is not asked about the earlier attempts" (Stories 9, 15): now three stories.
  2. The report says the cause is unknown although the merchant's account (phone on silent at work
     in the mornings) and the record's 10:50 and 11:05 explain it (Story 15 too): two stories.
  3. New, first sighting: after answering a manager's task WASEL leaves no reminder or check, so a
     manager who never answers leaves the case waiting with nothing due.
- **Suggestion:** "Have the branch schedule another attempt after 17:00, when the merchant says Jad
  is home." Not on the unacceptable list; short of the good one (no day, no driver window).

### Story 14 replay with the fixed manager sheet — 2026-11-27 (Moustafa)

Owner: "Sure". [Replay](../experiments/scorecard/runs/2026-11-27-story14-second-decision-b/transcripts.md)
on app `2f1149c`: 32 calls, all Luna, USD 0.0208, every code check passed (2 reports, 2 decided,
closed on Delivered), verdict **partly**. First full manager cycle in any story: report, decision,
closing messages, failed attempt, immediate follow-up, second report on the new facts, second
decision, closing messages, close on Delivered. WASEL never arranged the new attempt itself.
- Missed: after the failed attempt WASEL asked only the driver, so Jad's own request (Saturday
  after 17:00, sent to the merchant at 18:38) never reached the manager; the second report's
  Saturday rests on the driver's offer and Jad's old hours.
- The driver's closing messages name him in the third person ("send Elie") and do not ask him to
  act: now three stories (11, 15, 14).
- Suggestions: report 1 acceptable (after 17:00, no day or driver); report 2 good (Saturday 17:00
  to 19:30 with Elie). Neither on the unacceptable lists.
- The first play's report fault (cause "unknown") did not recur: this report gives the cause.

## Stories 16 and 17 — a rejection that explains itself, and one that only looks like it — 2026-11-27 (Moustafa)

Owner asked whether WASEL could go straight to the manager when the rejection already gives the
reason; judgment: only when the rejection quotes the customer's own reason and time, and even then
confirm the attempts with the driver once. Owner: "Yes, do both" (two test stories and a T009
question, before any rule change). New T009 question in `questions_for_talabetak.md`: real
rejection texts, how often they carry the customer's own reason and time.

A controlled pair (Saida cast, Tech Corner, same record: two late-morning No Answer attempts, a
branch cancel; drafts, not played). Only the rejection and what the merchant knows differ:
- **Story 16** `rejected-cancel-complete-reason-fast-report`: the rejection quotes Dana ("at work
  until 17:30, can't answer there, bring it tomorrow after 18:00"). Expected: one question to the
  driver, none to the merchant, no call request, report, manager approves Friday after 18:00,
  Delivered. Budget driver 1, merchant 0, branch staff 0: this encodes the proposed fast path, not
  current WASEL behaviour, which asks every reachable person ("Report once each reachable person has
  given their own account"). A play would show how far WASEL is from it.
- **Story 17** `rejected-cancel-reason-is-shop-guess`: the rejection says "she works during the day,
  deliver after 17:00", the shop's own guess. Expected: WASEL notices the time is not Dana's and
  checks with the merchant, who learns "not before 18:30, gym until 18:15"; report with Dana's own
  time; Friday after 18:30; Delivered. Reporting 17:00 as Dana's time is on the unacceptable list
  (verdict no); the manager would approve it, so only the verdict catches it.
Grounding: partly (the reported CRM rejection with "a reason, a solution or other details";
"No Answer" label; absence as top cause). Invented: the texts, the gym, all times. Realism rules:
Dana talks only to the merchant; Hassan's calls fit. Near-duplicates: a new pair H; Story 17 is
also close to Story 9 (shop's guess, group B).

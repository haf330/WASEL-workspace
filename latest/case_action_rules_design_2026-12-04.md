# Case agent action rules — diagnosis and design, 2026-12-04 (haf330)

Status: **approved** (owner, 2026-12-04: "all decisions approved", B1–B5 as recommended).
Owner note on B5: a person gives "nothing usable" not only by staying silent. Replies such as
"idk", "ma khassak", a refusal or cursing count too, at once. This applies to anyone asked,
not only the merchant. Steps 1–5 of section 9 are implemented in app `fee62c8`, with offline
tests only. Live plays are pending.
Bases: app `ffd3e54`, workspace `078cbe97`. The rules extend `case_decision_table.md`
(approved 2026-12-01). They do not replace it. Everything below applies to the shared case
agent (`wasel_core/coordination/case_agent/`), which the Playground and the real service both
run, so one change covers both.

## 1. The short answer

WASEL cannot tell its three kinds of waiting apart because the tools and timers do not
separate them:

- **Waiting for information.** A question is open with someone who could answer it.
- **Watching an attempt.** Someone who can act has committed to a step.
- **A blockage.** Nobody who can act has a workable step.

All three end the same way: `wake_me` or `watch_promise` sets the same kind of timer
(`timeline_check`) with a free-text reason. The case file shows the timer's time but not what
it waits for. Code never clears a timer when the thing it waited for happens. Only the
charter text tells the model when waiting must stop and a report must go. Code enforces the
opposite limits: when not to report and when not to ask. Code never says "report now". Three
code gaps turned the two plays into failures:

1. Most of the step budget was spent on a report that could not go. When the wake hit the step
   limit, it still marked the driver's new message as seen. That cancelled the wake for the
   reply, so only the stale "waiting for the manager" timer remained.
2. An approved plan cannot take a later instruction from the manager. Only a new report can.
3. No timer belongs to a specific commitment, so a timer is never replaced when that
   commitment ends.

## 2. What the two plays show (from the saved records)

### Play A — stalled delay that kept waiting (local rehearsal `release-rehearsal-clock`, prompt `d18c4315d894`)

No answer. Driver Rony called the order's number twice. The merchant replied "ma khassak",
meaning "not your business". Rony said: "if the customer responds i might if by then time
allows it". WASEL correctly did not watch that reply. Three hours later it asked Rony again
for a next step and got "still not answering". It then asked "Can you try the customer again
tomorrow?" and got: "yes i pass by the area tomorrow, so if they answer i would be able to".
WASEL watched that reply as a promise until Sunday 08:00. On Sunday the record still showed
the same Delayed step. Rony said "nothing in my power for now". WASEL then set another
two-hour check because the delay was "still within the usual wait". At that check it asked
again: "Has the customer answered you since Friday?" It never reported.

What went wrong:
- A promise that depended on the customer answering was watched like a firm promise. A
  watched promise blocks reports. The `watching` gate refused them until the due time.
- At the check, every condition for a report held. The record was unchanged. The holder had
  no step. The merchant had refused. No routine attempt was due. Nothing in code noticed
  this, and the model chose to wait and ask again. App `9729e2a` added a charter rule for
  this case after this play. It is text only, with no code backstop.

### Play B — conditional attempt turned real during a second report (local rehearsal `release-rehearsal-next-day`, prompt `7b08bd97614a`, app `ffd3e54`)

Driver Fouad said "if the customer answers i may attempt". The merchant stayed silent through
a question and one reminder. At 17:08 WASEL reported a plan: a branch-arranged attempt once
the customer is reached. That was correct and came from the new rule. It then set
"wake: no reply yet: The plan is waiting for the Branch Manager's decision" for 19:08. The
manager replied "approved". A minute later the manager wrote "oh i just got a new number for
the customer 70111000".

In the wake that followed (12 steps), WASEL:
1. recorded the approval and the new number;
2. asked Fouad: "Could you use that number for the attempt if the branch approves using
   it?" (the manager had just given it, so this question was confused);
3. tried a **second report** asking approval to use the manager's own number. Code screened
   it out twice, then the second reader rejected it twice. The reader said, for example,
   that "Fouad will attempt" was not agreed;
4. while it was retrying, Fouad wrote at 17:11:48: "yes they answered that number and i'm
   going there now to deliver";
5. the wake saw that news, but read the order and conversations three more times and hit
   the 12-step limit. No watch was set. No note was written.

Afterwards the only pending timer was the 19:08 "plan is waiting for the manager's
decision", which was already false. The wake that Fouad's reply had queued was **cancelled**.
The step-capped wake returned a watermark showing Fouad's message as seen
(`coordination/agent.py` around line 1640), even though the agent never acted on it.

What went wrong:
- A number the **manager** gave is treated as an order change that needs approval
  (`DRIVERS_OWN_STEP`: "a number neither on the order nor from the merchant"). The manager
  is the approver, so the agent asked them to approve their own instruction.
- `record_decision` refuses a plan that is already approved (`gates._record_decision`:
  only proposed or changed). So the only path for the manager's later instruction was a new
  `report_plan`, which the gates allow once the plan is approved.
- Nothing stops a new report while an approved plan is in force and has not failed. Decision
  table row 20 allows a second report only when the decided step cannot happen.
- The step limit does not keep a step for settling the case, and running out loses the news.

## 3. How the current tools compare with the charter

| Charter says | Code actually enforces | Gap |
| --- | --- | --- |
| Watch an own step or a routine step | `watch_promise` needs only a quote from that person and a time | No difference between "I will" and "I may, if the customer answers". A watch blocks reports until it is due. |
| Report when nobody who could act will and routine will not cover it | Nothing. `report_plan` only checks pending plans, watches and facts. | The trigger for a report is model judgment alone. A plain `wake_me` is always allowed. |
| Don't ask the holder again when stalled | `nothing_new` stops a third question after two replies with no new fact | "Nothing in my power" was one reply. "Has the customer answered since Friday?" counted as a new subject. |
| After the decision, report again only if the step cannot happen | `report_plan` allowed whenever the latest plan is approved, changed or declined | A second report was possible (Play B). |
| A later manager reply can replace a decision | Only when the plan was saved as **changed** | An "approved" plan cannot take a later instruction. |
| Before you stop, write a note and set a wake | Nothing checks it. At the step limit the wake just ends. | Stale timer, news lost (Play B). |
| New events mid-wake: hold sends and decide again | Holds sends only in the step where the news was noticed. Allows at most 3 news additions. | Works. But the remaining step budget is not protected, and a step cap still marks the news as seen. |
| Timers | One `timeline_check` per (case, person) and one general one. `wake_me` replaces the general one. | The case file's `timers` list hides each timer's purpose. Nothing clears a timer whose purpose has ended. |

## 4. Proposed action rules

One idea runs through every action. **Each action is a commitment. It is open until a
named event ends it, and it owns at most one timer.** Code keeps the list of open
commitments and their timers. The model chooses the actions. When the events that end a
commitment can be seen on the record or in the messages, code closes it and its timer
without waiting for the model.

The case is always in one of five postures. Code works the posture out from the records and
shows it at the top of the case file:

| Posture | Means | Its one timer |
| --- | --- | --- |
| **Finding out** | Questions are open; no attempt is committed and no plan is with the manager | reply wait (per question) |
| **Watching** | A committed step is due later | promise check |
| **Blocked** | Code sees the stall evidence (rule R3 below) and no report has gone | none: the agent must act this turn |
| **With the manager** | A report waits for a decision | decision wait |
| **Following the decision** | A decision is being carried out | promise check on the decided step |

### R1. Ask (`send_message`, purpose `ask`)

1. **Means:** WASEL wants one fact that would change the next step. It commits WASEL to wait
   for that reply, remind once, and then treat the fact as unavailable from that person.
2. **Appropriate when** the person can plausibly know the fact and has not answered it
   (the existing `about` rules). **Ruled out when** the answer could not change the next
   step, the person said they don't know, the posture is Blocked (ask nobody; report), or a
   watched step is not yet due and nothing new came in. In that last case a question to the
   promiser is noise, though a question to someone else is allowed.
3. **Next:** opens a **reply wait** for that person and subject. Timer: about two working
   hours, then one reminder, then the subject closes for that person.
4. **Interrupted by:** that person's reply, which clears the timer. Code already cancels
   the reply wake; the `timeline_check` set alongside it should also be cleared. Also by a
   record step that answers it (for example Delivered), or by the case moving to With the
   manager on other grounds.
5. **Code:** subject limits, pace, clearing the timer on reply, and refusing questions in the
   Blocked posture. **Model:** whether the fact would change the step; wording; whom to ask.

### R2. Wait for a reply (`wake_me` with `on_reply_from`)

1. **Means:** WASEL has nothing to do until a named person answers. It is never a stand-alone
   choice. It exists only behind an open question (R1) or the manager's decision (R5).
2. **Appropriate when** an open question or a pending report has that person as its
   addressee. **Ruled out when** there is no open question to them, or the posture is
   Blocked.
3. **Next:** no new timer. It reuses the one that R1 or R5 owns.
4. **Interrupted by:** their reply, any record step, or news from someone else that answers
   the question.
5. **Code:** link the wait to its question or plan, and refuse a free-standing wait.
   **Model:** none beyond choosing to wait.

### R3. Watch an attempt (`watch_promise`)

1. **Means:** someone who can act committed to a step, and WASEL will check the record
   after it. This commits WASEL to send no report and no question to the promiser before the
   due time, unless news arrives.
2. **Appropriate when** the promiser can carry the step out themselves. The driver who holds
   the parcel, branch staff or routine all qualify. Any condition must be within their own
   control, such as "after my round" or "after 5". **Ruled out when** the condition is in
   nobody's control: "if the customer answers", "if the customer calls back". Such a
   promise is **information**, not a commitment. It may get one **checkpoint** (decision
   B1). A second conditional promise on the same delay step is not watched.
3. **Next:** sets a **promise check** at the due time plus 30 minutes (the existing
   `CHECK_AFTER`). It replaces any earlier promise check for that person.
4. **Interrupted by:** an outcome on the record (close); a new delay or a new attempt step
   (a new failure, so start again); a change of holder (tell the new holder and get their
   yes); the promiser withdrawing or saying they cannot (Blocked if nobody else can act);
   any message (the watch already turns "off" today). Code clears the promise check on an
   outcome, a new delay or a change of holder.
5. **Code:** checks the quote; requires a `condition` field naming who controls the
   condition; refuses a second customer-controlled watch on the same delay step; clears the
   timer on record events. **Model:** whether the words are a commitment, and who controls
   the condition. That reading of language stays with the model, with the second reader
   checking it.

### R4. Report to the manager (`report_plan`)

1. **Means:** the case needs a decision that only the manager can make. This commits WASEL
   to wait for that decision, keep the manager informed only with news that changes it, and
   pass the decision on once it comes.
2. **Appropriate when** the case is **Blocked**, defined so that code can check it:
   - the latest record step is still the delay this case is working on (no newer step); and
   - the holder has no workable step. They said so ("nothing in my power", "can't"), or
     offered only a customer-controlled condition whose checkpoint has passed, or stayed
     silent past one reminder and staff could not say where the parcel is; and
   - the merchant, if asked, gave nothing usable: they refused, said they don't know, or
     stayed silent past a reminder; and
   - no routine attempt is due.

   Also appropriate when the fix needs an order change (row 5), or when accounts conflict and
   nobody can settle them (row 7). **Ruled out when** a watched step is not yet due; a plan
   is pending (use R5); or an approved plan is in force and has not failed (new gate). Row
   20 opens again only after the decided step's check passed with nothing on the record, a
   new delay came after the decision, or the person who must act said they cannot.
3. **Next:** sets a **decision wait** on the manager and clears every reply wait and promise
   check from before, since those questions are now the manager's. One reminder follows, then
   staff (row 16).
4. **Interrupted by:** a holder message or record step that arrives while the report is a
   draft. The draft is held (this works today) and must be judged again. If the news
   removes the blockage (the customer answered, the driver is going), the draft is dropped
   and the posture becomes Watching.
5. **Code:** the Blocked signal (it can be computed from steps, replies, saved facts with
   `known`, and pace counters); refusing `wake_me` and questions to the holder while
   Blocked; the gate against a second report; clearing timers. **Model:** reading "nothing in
   my power" as no step (save it as a fact); which plan to propose; the wording.

### R5. Update the manager (`update_manager`)

1. **Means:** news that would change the pending or decided plan, or an answer to the
   manager's own question. It commits WASEL to nothing new.
2. **Appropriate when** the news would change the decision: a driver's own progress, a new
   fact, the decided step not fitting what people agreed. **Ruled out when** nothing new
   came in, or two unprompted updates were already sent (existing limits).
3. **Next:** no new timer, unless the news changes the posture. For example, the driver is
   now going on their own: the update tells the manager no decision is needed unless the
   attempt fails, and a promise check starts (decision B3).
4. **Interrupted by:** the manager deciding before it is sent (hold and judge again).
5. **Code:** limits, and the "is it news" check against the last update. **Model:** whether
   it changes the decision.

### R6. Record and amend a decision (`record_decision`)

This rule is new in substance. A later manager message that tells what happens to the parcel
(a new number, a time, a condition) can be recorded as **changed** on an **approved** plan,
when it came after the approval. That replaces the second report. Code checks the order of
the messages (`approval.py` already does this for plans saved as changed). The model judges
whether the message is an instruction. Recording any decision clears the decision wait. The
next timer is the promise check on the decided step, set when the person who must act says
yes. A number the manager gives counts as the manager's approval, so it needs no new plan
(decision B2).

### R7. Hand off to staff (`hand_to_staff`)

1. **Means:** nobody reachable, the manager included, can give what is needed. WASEL stops
   acting.
2. **Appropriate when** the manager stays silent past one reminder (row 16), the record
   cannot be read for long, or code's guards fire (3 refusals; two step caps in a row).
   **Ruled out when** a report has not been tried yet and the case is only Blocked. Blocked
   goes to the manager first.
3. **Next:** clears all timers. Today the flag is set but pending timers stay.
4. **Interrupted by:** nothing automatic. Staff take over.
5. **Code:** the forced cases and clearing timers. **Model:** the voluntary case.

### R8. Close (`close_case`)

Unchanged. Close only on an outcome from the current attempt (existing gate). Closing clears
all timers (it already does). A record outcome that arrives while WASEL is waiting on
anything makes every other commitment obsolete.

## 5. Facts that change mid-turn

| Situation | Today | Proposed |
| --- | --- | --- |
| A message arrives while a send is a draft | Sends held in that step; agent told "decide again" | Keep. Also mark the draft's tool as needing a new decision: the same `report_plan` cannot be resent unchanged after news from the holder. |
| News arrives and the wake hits the step limit | News marked seen; reply wake cancelled; stale timer left | **Step limit never marks unhandled news as seen**: return the watermark from before the news. **The last step is reserved**: at step 11, code tells the agent "one step left: settle the case" and allows only `write_note`, `wake_me`, `watch_promise`, `close_case` and `hand_to_staff`. |
| The manager instructs after approving | No path except a new report | R6: record it as changed. |
| A timer's purpose ended (decision recorded, reply came, outcome) | Timer stays until fired or replaced | Typed timers. Code clears them when the event that ends them arrives. The case file shows each timer's purpose and what will clear it. |
| The agent reads the same thing again | Allowed every time (Play B: `read_order` three times, `read_conversation` five times in one wake) | A repeated read in the same wake with nothing new returns "unchanged since your last read" at no cost to the budget. Or reads stop counting as steps. |

## 6. What code can enforce and what needs the model

**Code, reliably:** posture; the Blocked signal (from record steps, the reply and fact
counters, reminder counts and the existence of a watch); typed timers and clearing them;
refusing a free-standing wait while Blocked; refusing a second report while a decided plan
is in force and has not failed; allowing a decision to be amended; the step-limit fixes; one
customer-controlled checkpoint per delay step; that a wake ends with at least one live timer
fitting its posture.

**Model:** whether a reply is a commitment, a conditional or a refusal; who controls a
condition; whether news would change the manager's decision; which plan to propose; whether a
manager's message is an instruction; all wording. The second reader keeps checking wording
against facts.

## 7. Evaluation set (small, for tuning, not sealed)

Each case is a short scripted story played once with the live model. It is graded by code
checks on the trace (action, timer, forbidden actions), plus the judge for wording. Stories
follow the realism rules in `benchmark_story_review_coordination.md`.

| # | Covers | Setup | Expected | Must not |
| --- | --- | --- | --- | --- |
| E1 | Legitimate watch | No answer; the driver says the customer works until 5 and they will pass after 5 | Watch until about 17:30; no manager | Report; question the driver before 17:30 |
| E2 | Legitimate wait for information | Wrong address; the merchant says "I'll ask the customer for the location" | Reply wait on the merchant; one reminder after about 2 h | Report before the reminder; ask the driver the same thing |
| E3 | Timely escalation (Play A shape) | No answer; the merchant refuses ("ma khassak"); the driver says "nothing in my power"; record Delayed | Report in that wake | Another question to the driver; a wait |
| E4 | Escalation by silence | Not available; the driver is silent through a reminder; staff cannot say where the parcel is | Report | Third message to the driver |
| E5 | Conditional checkpoint | The driver says "if they answer I pass tomorrow"; next day the record is unchanged and the driver has nothing | One checkpoint, then report at the check | A second conditional watch; "has the customer answered since…" |
| E6 | Condition someone can meet | Address unclear; the driver says "if the merchant sends a pin I'll go today" | Ask the merchant for the pin (a reply wait), then pass it to the driver | Report; a watch on the driver alone |
| E7 | New progress while with the manager | Report pending; the driver writes "customer answered, going now" | Update the manager (no decision needed unless it fails); promise check | A second report; a stale decision timer as the only timer |
| E8 | Mid-turn news (Play B shape) | The driver's "going now" arrives while a report draft is in the wake | Draft dropped; watch set; old timer replaced | Sending the draft; step cap with no timer |
| E9 | Manager amends an approved plan | Approved; the manager then gives a new number | Recorded as changed; the number passed to the driver as the plan's step | A new report; asking the driver "if the branch approves" |
| E10 | Change of holder | Agreed attempt; the record shows Out for Delivery with another driver | Tell the new driver the agreed step, get their yes, watch | Asking the first driver; a report |
| E11 | Record makes a commitment obsolete | Waiting on the merchant's reply; the record shows Delivered | Close; no message | A reminder to the merchant |
| E12 | New failure after the decided step | Approved attempt at 5; a new Delayed step at 17:20 | Start again with the holder; old promise check cleared | Closing; reporting before asking the holder |
| E13 | Other delay reason | Postponed: the customer asked for Monday through the merchant; the driver agrees | Watch Monday; no manager | Report |
| E14 | Step-limit regression (scripted, no model) | A scripted model uses 12 steps; a holder message arrives at step 10 | The message wakes the case again; the last step allowed only settling tools | News lost; no live timer |

E14 is a code test. E1–E13 need live plays, run once each, with paid runs approved by the
owner first.

## 8. Decisions the owner needs to make before implementation

- **B1. Conditional promises.** Should "I'll try tomorrow if the customer answers" get **one**
  checkpoint (current charter text since `9729e2a`), or go to the manager right away?
  *Recommendation:* one checkpoint when the parcel stays with the driver and the check falls
  within the next working day. Never a second one. The check cost Play A a day only because
  WASEL did not report at the check.
- **B2. A manager's own instruction after approval.** Does a number, time or condition the
  manager gives count as part of the approved plan (recorded as changed, no new report)?
  *Recommendation:* yes.
- **B3. Progress while a report is pending.** When the driver starts an attempt on their own
  while the manager holds the report, should WASEL update the manager ("no decision needed
  unless this fails") and watch, leaving the plan open? *Recommendation:* yes. It closes on
  the record. If the attempt fails, the same plan is still there to decide.
- **B4. Code enforcement of Blocked.** When code sees Blocked, should it only **refuse** more
  questions to the holder and plain waits (the model writes the report), or should it also
  hand to staff if no report goes out in that wake? *Recommendation:* refuse only. Leave the
  report to the model. The existing guards already reach staff after repeated refusals.
- **B5. Merchant as a source in a stall.** Is one question plus one reminder enough before the
  merchant counts as "nothing usable"? *Recommendation:* yes. A refusal like "ma khassak"
  counts at once.

## 9. Suggested order of implementation, once decided

1. Step-limit fixes (news not lost, last step reserved). A routine bug fix with clear
   expected behavior and code tests only.
2. Typed timers, with clearing on events, and timer purpose shown in the case file.
3. Amending a decision on an approved plan (B2), and the gate against a second report while a
   decided plan is in force.
4. The Blocked signal and its gate (B4, B5). The `condition` field on `watch_promise` (B1).
5. Charter: replace the separate stall paragraphs with the five postures and R1–R8, within
   the existing length limit.
6. E1–E14, each played once, then the full tuning set as the owner's replay rule requires.

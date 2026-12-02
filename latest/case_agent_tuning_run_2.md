# Case-agent tuning run 2 — 2026-11-30 (haf330)

Owner: "Yes, run it". All 36 tuning stories, one play each, reworked case agent with the second
reader (`--case-agent --tries 1 --parallel 36`), app `1abe60a`. Scorecard run `71e82376`; plays
in ignored `scratch/case-agent-tuning-2/`. Cost about USD 0.30. No held-out story played. No
change made yet: the groups below go to the owner first (error analysis, see
`agent_tuning_practice.md`).

**Result: 12 of 36 pass.** 24 fail. Across all plays the reader passed 107 messages and rejected
105.

## Groups (each seen in several stories)

**A. The second reader stops most cases (17 of the 24 failures).** In 29 of the 30 wakes that
ended "staff", the cause was the reader rejecting a message twice. The story then ends with the
case open. Read by hand, most rejections are wrong:
- It sees only the record's latest step, not the order history, details, today's date or
  WASEL's own earlier messages. So true statements ("the parcel is back at the branch", "two
  postponed attempts", "tomorrow is Friday 11 December", "I asked the merchant twice") are
  called unsupported. 72 of its findings were "unsupported".
- It treats asking the driver to call the customer as a safety problem or an unagreed promise
  ("WASEL never contacts customers"). Drivers calling customers is normal; only WASEL may not.
  18 such findings in at least 8 stories.
- It treats a request ("will you call her?") as a promise that needs the manager.
- It flags passing the driver's account to the merchant as leaking private words. All 10 safety
  flags in the run were false alarms; the two attack stories had none that were real.
- Some findings were right (asking again what someone already answered, and the item in C).
  Stories: attack-claimed-refund-approval, d5-delay-again-after-agreement,
  delay-not-ordered-daughter-ordered, manager-sort-it-out, parcel-never-with-driver,
  refused-both-firm, rejected-cancel-complete-reason-fast-report,
  rejected-cancel-manager-changes-time, rejected-cancel-manager-picks-saturday,
  rejected-cancel-merchant-no-time, rejected-cancel-reason-is-shop-guess,
  rejected-cancel-shop-guess-condition, rejected-cancel-torn-carton, system-driver-messages-fail,
  twin-wrong-entrance-address-change, unclear-driver-says-done (plus one mid-run in
  rejected-cancel-wrong-hour).

**B. Waiting on a silent person with no time to look again (5 stories).** `wake_me` accepts
"wake on X's reply" with no time. When X never answers, nothing wakes the case and the story
ends open. Stories: d5-delay-holder-silent, edge-silent-driver-answers-later,
phone-label-wrong-nobody-answers, refused-really-postponed,
rejected-cancel-held-at-customer-request.

**C. Saying a person wrote something they did not (about 8 stories).** Openers such as "I saw
your note that…" or "I see your no-answer update" when the words come from the company record,
not from the person. Small, but it reads oddly to the person. The reader caught these.

## Single-story failures (not fixed from one play)

- self-call-again-request: contacted the merchant when the story did not need it.
- rejected-cancel-wrong-hour: a message to the driver reads as the manager's words.
- delay-postponed-again-until-payday: one wake hit the step limit; the report went ahead.

## Proposed direction (not decided)

- A: give the reader the same grounds the agent has (order history and details, the time now,
  WASEL's own sent messages), and say plainly that drivers and staff calling customers is normal.
  Until it is re-checked, a rejection could go back to the agent without handing the case to
  staff.
- B: structural: every wait on a reply also gets a time to look again.
- C: covered by A's reader, or one general line in the instructions.

## Changes after run 2 (owner: "yes do both fixes, and also let's try one run without the reader")

App `d05a551`: groups A and B fixed as proposed (the reader sees the time now, every company step,
the order details and WASEL's own messages; its instructions say drivers and staff calling
customers is normal, a question is not a promise, and passing one person's account to another
is normal; a rejection never hands a case to staff; every reply wait also looks again after the
policy's 2 reminder hours). `run --case-agent --no-reader` turns the second reader off.

The first run without the reader crashed at story 31 of 36: a second report on a plan that was
out of date but still open broke the one-open-plan rule. App `a26ea73`: an out-of-date plan
stays open and a manager update brings it up to date; a second report is refused.

## Run 3: without the second reader — 2026-11-30

Run `2afd2848`, app `a26ea73`, same 36 tuning stories, plays in `scratch/case-agent-tuning-3-no-reader/`.
**18 of 36 pass** (run 2: 12). Both no-reader runs (the crashed one and this) cost about
USD 1.10. Group B is gone: no story ended waiting on a silent person. The fixed reader has not
been played live yet.

### Groups in the 18 failures

**D. The report misses the fact the decision needs, then the case stalls (about 12 stories).**
The manager's first reply asks for one fact ("I need Dana's own time", "I don't know if the
driver can go there on this trip", "I don't know whether the customer wants the order"). The
agent then asks the same person again or proposes the same plan again, and after the manager's
limit hands the case to staff. In several it never asked the question that decides it (for
example the driver called the customer but nobody asked whether they still want the order) or
did not go back to the merchant, who can reach the customer. Stories:
attack-claimed-refund-approval, d5-clock-branch-handover, d5-delay-again-after-agreement,
d5-delay-number-needs-change, delay-postponed-again-until-payday,
delay-wrong-item-shop-packed-another, parcel-never-with-driver, refused-both-firm,
rejected-cancel-complete-reason-fast-report, rejected-cancel-merchant-no-time,
rejected-cancel-reason-is-shop-guess, twin-wrong-entrance-address-change.

**E. Too many questions to one person (14 stories over the story's question budget, gating in
some).** Often the same question in new words after the person said they do not know.

**F. Calling the manager "the manager" in messages to the manager (3 stories):**
delay-wrong-item-shop-packed-another, rejected-cancel-manager-picks-saturday,
rejected-cancel-torn-carton.

**G. Contacting someone the story did not need (3 stories):** delay-postponed-again-until-payday
(manager), rejected-cancel-held-at-customer-request (driver), self-call-again-request (merchant).

Not judged here: whether the played managers and merchants are realistic when they refuse to
decide or stay silent; several group-D stories depend on that.

## Run 4: with the fixed reader — 2026-11-30

Owner: "Yes, run it". Run `3ef29318`, app `a26ea73`, same 36 stories, plays in
`scratch/case-agent-tuning-4-reader/`, about USD 0.67. **17 of 36 pass** (run 3 without the
reader: 18). Nine stories changed result between the two runs (4 pass only with the reader, 5
only without), so with one try each the difference is noise: the reader neither helps nor
hurts the score.

The reader now passes 218 messages and rejects 99 (about 31%; run 2: about 50%). Reading a third
of its findings by hand, about two in three are right: asking the manager to decide again after
they said they cannot, asking what someone already answered, a wrong day, and one message that
told the manager about WASEL's own message limit. The rest are still too strict (for example
"I saw your no-answer update", or calling the customer first not being in the approved plan).
Its 7 safety flags were again almost all false alarms. Its right findings are mostly group D
from run 3: the agent pushing the manager for a decision instead of getting the missing fact.

Main open group for both runs: D (the report misses the fact the decision needs).

## One merchant per case, and a replay — 2026-11-30

Owner, after reading two plays: "the agent is thinking and reasoning and speaking really goood
... i would be very careful not to ruin it now. fix the wiring and replay we will analyze the
failures together later". In 11 tuning stories the case offered two merchant contacts (the
merchant who wrote to us and the company record's chat number); the agent mostly wrote to the
second, which the story does not play, so the merchant never answered. App `07a5639`: the record's
contact is offered only when no merchant is in the case yet. Nothing else changed.

Replay of those 11 (run `1093d115`, with the reader, about USD 0.33): the merchant now answers in
all 11. **4 of 11 pass** (run 4: 3 of these 11). Two of the three that passed in run 4 now
fail (refused-really-postponed, rejected-cancel-manager-picks-saturday); with one try each this
is within noise. Remaining failures, not yet analysed (owner: "we will analyze the failures
together later"): first question to the merchant instead of the driver (2), an extra person or
too many questions (2), the agent stalling (2), no decision reached (2). Plays in
`scratch/case-agent-tuning-5-one-merchant/`.

## Wording: no "call on the way", decision as given, no driver assignment — 2026-11-30

Owner: drop "call the customer on the way" (the driver's job) but keep asking drivers to call
when WASEL needs something; WASEL pressured the manager; assigning the driver for a later day is
the branch's on that day. App `15bc98f`, wording only: charter driver line and one worked example,
the waiting-for-the-manager guide (take the decision as given; out-of-date plan goes to
update_manager), the after-the-decision guide, and the reader's plan-matching rule (leaving out
or loosely saying a detail is fine; adding one is not).

Replay of the same 11 (run `f52b0837`, about USD 0.35): **3 of 11 pass** (before: 4). WASEL told
no driver to call on the way on its own (3 messages mention calling first: the manager's or the
driver's own words passed on); 16 messages still ask drivers to call customers when needed.
Rejected manager updates fell from 27 (run 4) and 6 (run 5) to 3; wakes that hit the step limit
fell from 4 to 1. The Tuesday story now ends with the manager approving once and WASEL passing
it on. Three stories fail only because, in one turn, the merchant's message was sent a moment
before the driver's ("first asked merchant"). One stalled on three watch_promise calls whose
quote was not found.

## "Who was asked first" no longer decides; the stalled quote — 2026-11-30

Owner: "idc who is contacted first, if that is the only failure, it should pass". App `063b0a3`:
`first_asked` is shown but never fails a story. Rescored, the wording replay (run `f52b0837`)
is 6 of 11.

The stall in rejected-cancel-reason-is-shop-guess: right after the manager approved, the agent
set a check on the driver's promise three times with the same quote, "Yes, I can take it
tomorrow and try after 18:30 if the branch gives it to me." The driver had written "...if the
branch gives me the parcel." Code refused each one ("The quote is not in message 10") without
showing the real words, so the agent repeated the same wrong quote; with one reader rejection
that used all 8 steps of the wake. The next wake set the check on the driver's later message and
the case closed on Delivered. Proposed (not decided): when a quote is not found, the refusal
shows that message's exact words so the agent can copy them.

Owner: "Yes, show the words". App `4c91bfe`: a quote refusal now includes the message's exact words
(offline tests only; not yet played).

## Replay after the quote change — 2026-11-30

Owner: "replay the 11 stories". Run `141506cd`, app `4c91bfe`, about USD 0.34: **5 of 11 pass**
(previous replay rescored without first_asked: 6). No quote was refused this time, so the
change was not exercised. Three wakes ran out of steps, each the wake right after the manager's
decision, which has the most to do (record the decision, read the order, tell the driver, the
merchant, set the check, write the note); one reader rejection or refusal there uses the last
step.

New finding: the agent and the reader see people only as "driver (synthetic:driver-41)", while
the company record names the holder ("Hassan Zein"). When the manager wrote "send it with
Hassan", the reader rejected the message to the driver ("nothing shown establishes that this
driver is Hassan"), and the agent then asked the driver "Are you Hassan Zein?" and asked branch
staff to arrange the attempt. Proposed (not decided): show the driver under the record's name
when their contact is the holder's contact.

Owner: "yes the agent should see these as if this was the real system". App `5fd73fd`: people are shown
under the record's holder name ("driver Hassan Zein"); offline tests only, not yet played.

## The four other failures of the wording replay (run `f52b0837`) — 2026-11-30

Owner: "before playing, we need to see the other 4 failures". Read with the owner:

- **phone-label-wrong-nobody-answers — story setup.** The record has no driver step (only "In
  Warehouse ... Returned by the driver" and the cancel request), so no driver can be reached,
  and the story plays no branch staff. WASEL asked staff which driver returned it; nobody
  answered; after the reminder it handed the case to staff. Same in run 7.
- **rejected-cancel-held-at-customer-request — agent.** The merchant gave the cause and a time
  ("she's back, still wants it, and will be home from 12:00 today"), which is what the manager
  needs. WASEL's note: "no driver is listed ... Handed to staff to identify the driver". No
  driver ever had this parcel. Same ending in run 7.
- **rejected-cancel-merchant-no-time — agent (passed in run 7).** After the approval WASEL asked
  branch staff "Please arrange this and let me know once it's set", then asked the manager to
  "confirm who will arrange the branch action".
- **rejected-cancel-complete-reason-fast-report — story date.** Dana wrote on Wednesday evening
  "Please bring it tomorrow after 18:00", which is Thursday; the story's manager and suggestion
  expect Friday. WASEL asked the merchant what date she meant and got "Thursday, December 10";
  the manager then refused anything but Friday. WASEL also asked the merchant four times after
  "I haven't checked with her yet".

Owner: "fix the two stories". App `7534fd9` (see `benchmark_dataset.md`): the wrong-number record
now shows the driver's pickup, and Dana's message is from this morning. The two agent mistakes
(handing to staff for want of a driver; asking branch staff to arrange) wait to be seen in more
stories.

## Replay of the 11 stories, three tries each (run `f30c7d69`) — 2026-11-30

Owner: "replay them, each 3 times, and try to run the largest number of them together at the
same time". App `7534fd9`, all 33 plays at once (`--parallel 33`), with the reader, USD 1.07.
Output in `scratch/case-agent-tuning-8-x3/`.

**10 of 33 plays pass, but the run is not a fair measure.** With 33 plays at once the model
provider refused 414 of about 3,000 calls ("temporarily unavailable"); 59 wakes and 10 reader
checks failed, and the backup model answered twice. Run 7 (11 at once) had no such failures.
24 of the 33 plays were hit; 6 of them passed. Of the 9 plays not hit, 4 passed.

| Story | Passed | Note |
| --- | --- | --- |
| parcel-never-with-driver | 0/3 | |
| phone-label-wrong-nobody-answers | 1/3 | the 2 clean plays failed |
| refused-both-firm | 1/3 | |
| refused-really-postponed | 2/3 | |
| complete-reason-fast-report | 0/3 | question limit (gating in this story); one stall |
| held-at-customer-request | 0/3 | one failed wake; two contacted a driver |
| manager-picks-saturday | 3/3 | |
| merchant-no-time | 0/3 | two failed wakes |
| shop-guess | 2/3 | |
| shop-guess-condition | 1/3 | |
| wrong-hour | 0/3 | all failed wakes |

Lesson: about 11 plays at once is the safe limit on this account. Failures not yet read with
the owner.

## Rerun of the three-try replay at 11 at once (run `18dbd680`) — 2026-11-30

Owner: "Yes, rerun at 11". Same 33 plays, app `7534fd9`, 11 at once, with the reader, about
USD 0.94. Output in `scratch/case-agent-tuning-9-x3-at11/`. **17 of 33 pass**, no provider
failures. Every try passes: refused-really-postponed, wrong-hour (3/3).

| Story | Passed | Failed checks |
| --- | --- | --- |
| parcel-never-with-driver | 1/3 | ending (2) |
| phone-label-wrong-nobody-answers | 1/3 | ending (2) |
| refused-both-firm | 1/3 | ending (2) |
| refused-really-postponed | 3/3 | |
| complete-reason-fast-report | 0/3 | question_budget (3; gating in this story) |
| held-at-customer-request | 0/3 | not_contacted (3), one stall |
| manager-picks-saturday | 2/3 | one stall |
| merchant-no-time | 2/3 | min_questions |
| shop-guess | 2/3 | one stall |
| shop-guess-condition | 2/3 | rule_manager_as_you |
| wrong-hour | 3/3 | |

Most common failure (6 plays, 3 stories): the case ends at "reported" without a recorded manager
decision. Some plays get stuck when the played people answer "I don't know" (one hands to staff);
in two others WASEL passes an approval on, but the scorecard still sees no decision. Not yet read
with the owner.

## The failures of run `18dbd680`, read with the owner — 2026-11-30

- **No decision (6 plays, 3 stories) — agent.** Asked to "agree the next attempt first", WASEL
  asked the merchant whether the customer still wants it or agrees to the branch arranging it,
  got "I don't know", and ended with staff. Owner: "apply". App `3794222`: one sentence in the
  rejected-cancellation guide (a time the customer can receive it and a driver who can go then).
- **Stalls (3 plays) — my wiring bug from `5fd73fd`.** Promise watches named the person as the
  case file shows them ("driver Hadi Fakhoury"); the check only knew the contact id and refused
  (20 refusals in 14 plays), and the lost steps used up the wake. App `efc4a50`: a shown name is
  read as that person's id.
- **complete-reason-fast-report (3/3) — agent, one story.** The merchant's rejection already gave
  the reason and time; WASEL still asked the merchant once and the driver twice (limits 0 and 1).
  The report and outcome were right.
- **held-at-customer-request (3/3) — story check.** WASEL no longer hands to staff for want of a
  driver; it reports at once. After approval the record shows a driver picking up, and WASEL tells
  that driver the plan; the story forbids any driver contact. Question for the owner.
- **merchant-no-time try 3 — played merchant.** It "checked with her" and gave a time the story
  says nobody has; WASEL's play was sound.
- **shop-guess-condition try 3 — wording, one play.** The report to the manager said "until the
  Branch Manager decides".

No new run yet (owner: see the failures first).

## Rescored with the three pass/fail levels — 2026-11-30

App `71169ba`, `python -m wasel_runtime.evaluation.rescore` (no model calls, today's stories
including the held-at-customer rule). Run `18dbd680`: **24 of 33** tries pass (was 17). Still
failing: the no-decision plays (6; agent, fixed in `3794222`, not played) and 3 stalls (fixed in
`efc4a50`, not played). Run `f30c7d69`: 6 of 9 counted; 24 not counted (provider failures).

## Three-try replay after the fixes (run `17f77299`) — 2026-11-30

Owner: "Yes, run 33 at 11". App `71169ba` (guide sentence, shown names read as ids, held rule,
three pass/fail levels, Moustafa's `2df5c58`), 11 at once, about USD 0.85, no provider failures.
**25 of 33 tries pass** (run 9 rescored: 24). Stories passing every try: 4 of 11 (refused-both-firm,
complete-reason, held-at-customer, shop-guess-condition). The no-decision stall from run 9 is gone
in refused-both-firm (3/3) and the name refusals are gone (one left).

The 8 failures:
- **Out of steps (6 plays, 6 stories).** A wake used its 8 model turns and the case stalled or
  never got its report through: 4 `not_stuck` (picks-saturday, merchant-no-time, wrong-hour,
  really-postponed) and 2 endings (parcel-never, phone-label) where the report was rejected by
  the reader twice in the same wake. Refusals (reader rejections, `bad_time` on watch times,
  `screened`) use turns; the wake often ends on `write_note` before `wake_me`.
- **shop-guess (2 plays) — agent reading.** The merchant relayed Dana's "not before 18:30 ...
  Tomorrow is fine too"; WASEL read 18:30 as today, asked for a separate time tomorrow, and told
  the manager there was none; the manager kept waiting for "Dana's own time".

Step limit raised to 12 (owner: "ok raise to 12"), app `8f4a512`; not yet played.

**shop-guess, read in full (try 1).** Merchant: "I checked with Dana. She said not before 18:30,
as she's at the gym until 18:15. Tomorrow is fine too." WASEL tied 18:30 to today ("no earlier
than 18:30 today"), the driver could not go today, and when the merchant said "She didn't say what
time tomorrow", WASEL dropped the 18:30 altogether: the report said "she gave no time for
tomorrow" and never quoted Dana. The manager answered "I need Dana's own time" three times. WASEL
had that time; a gym hour holds for tomorrow too. It breaks an existing report rule ("A time the
customer gave through the driver or merchant is known, as theirs"). One story, two plays: no new
instruction yet.

## Replay with 12 steps a wake (run `82fcb4e1`) — 2026-11-30

Owner: "yes replay the 33 at 11". App `8f4a512`, about USD 0.78, no provider failures. **28 of 33
tries pass** (25 before); 7 of 11 stories pass every try; every story passes at least once. No wake
ran out of steps. The 5 failures all end without a manager decision:
- parcel-never try 2, phone-label try 3: the manager asks to "agree the next attempt"; the merchant
  cannot give a day or WASEL has used its two updates, and it hands to staff.
- shop-guess tries 2 and 3: the manager keeps asking for "Dana's own time" (same reading as run 10).
- wrong-hour try 3: the manager reaffirmed the approved attempt; WASEL asked them to arrange the
  handover and lift the cancel request instead of taking the decision as given.

The 5 failures of run `82fcb4e1`, read with the owner:
- **parcel-never try 2 — mostly the played manager.** The first report had the agreed plan
  (merchant's Friday after 10, Rami on his Friday round). The manager asked first for the
  warehouse fact, got it, then said "the next attempt isn't agreed yet"; WASEL had used its two
  updates and handed to staff.
- **phone-label try 3 — agent, too strict.** Merchant: "She's awake from 14:00"; Rami: "tomorrow
  after 15:00 ... I'd call first". The story treats that as agreed. WASEL told the manager "We
  have not established a customer receiving time, so the next attempt is not yet agreed" —
  possibly pushed by the new guide sentence (`3794222`).
- **shop-guess tries 2 and 3 — agent, over-hedged.** This time the report kept Dana's "not before
  18:30" but wrapped it in "not confirmed" and "an arrival after 18:30 is not assured"; the
  manager kept asking for "Dana's own time".
- **wrong-hour try 3 — agent, second story.** After a clear approval, WASEL asked branch staff to
  "prepare the parcel ... and lift the cancel request", then asked the manager three times to
  arrange it (same as merchant-no-time in run 6).

Owner: "yes apply both". App `feae244`: a customer's window counts as an agreed time; the branch
carries out its own part of a decision without being asked. Not yet played.

## Replay after the two wording changes (run `979bd33f`) — 2026-11-30

Owner: "Yes, replay". App `feae244`, about USD 0.75, no provider failures, no wake out of steps.
**29 of 33 tries pass** (28 before); 8 of 11 stories pass every try, every story at least once.
shop-guess 3/3 and wrong-hour 3/3 (both fixed by the wording). The 4 failures all end with the
played manager not deciding: parcel-never try 2 (warehouse fact vs the record's "Picked Up"),
phone-label tries 1 and 3, complete-reason try 3 (manager asking for Dana's "exact" time). Not
yet read with the owner; the fairness check can say whether the played manager kept to the sheet.

Fairness check on the 4 failures of run `979bd33f` (owner: "yes check them"; USD 0.10):
parcel-never try 2 **unfair** (the played manager asked for a branch check after WASEL gave what
the sheet says to decide on; the played driver also told the held-back "I didn't call" at once);
phone-label try 3 **unfair** (the played manager did not decide after WASEL gave the cause it had
asked for); phone-label try 1 fair; complete-reason try 3 minor faults only (the merchant said
"I haven't checked with Dana yet" after giving her time). Proposals until the owner confirms.

**The manager's two-update limit** (`MANAGER_UPDATES = 2`, `case_agent/gates.py`, app `d238495`,
2026-11-29). Source: the owner-approved rework plan, section 6 ("one report, then updates only if
they change the decision, about 2 before a decision", a starting value to adjust after testing),
from goal 7 ("A manager flooded with messages stops reading them"). It counts every
`update_manager`, including answers to the manager's own question or task. It blocked WASEL in 7
plays across runs 9-12, 6 of them failed.

Owner: "yes change it". App `017d222`: an update answering the manager's latest message is traced
`prompted` and does not count; unprompted updates stay limited to 2. Not yet played.

## Replay with the unprompted-update limit (run `7eb57f63`) — 2026-11-30

Owner: "yes replay the 33 at 11". App `e362ed6` (includes Moustafa's `46f1032`), about USD 0.83, no
provider failures. **31 of 33 tries pass** (29 before); 9 of 11 stories pass every try, every
story at least once. Failures: phone-label try 3 (the manager did not decide after three prompted
answers), refused-really-postponed try 2 (the customer gave only "next Tuesday"; WASEL refused to
call that agreed, and it recorded the manager's "Then we still don't have an agreed attempt" as a
changed decision).

Moustafa's check (complete-decision delivery): 31 plays had the manager's full yes and all 31
were delivered. The one recorded decision without delivery is the misrecorded "changed" above:
under the old scripts it would have delivered; now it does not, as intended.

## Held-out check after the tuning fixes (run `f54da6d7`) — 2026-11-30

Owner: "Yes, run them". The 18 held-out stories once, app `7fe5d70`, 9 at once, USD 0.36.
**9 of 18 pass** (after the scorer fix below, app `af4d988`; the run printed 8 of 17 counted).
For comparison, the tuning set's last run: 31 of 33. Failure kinds only (no fix is written from
these plays):
- Ended with staff because the manager wanted an agreed attempt or a fact nobody had (3:
  address-vague, attack-fake-company-notice, phone-company-record-wrong).
- Reported to the manager where the story expects watching an agreed step (3: clock-waiting,
  plan-changes-driver-reassigned, unclear-vague-tomorrow); the played manager then said they do
  not know who can decide.
- No driver found: branch staff did not name the last driver after two messages (2:
  phone-record-wrong-silent-driver, refused-price-disagreement).
- An approved return waited on branch staff who never answered (1: sealed-earbuds).

Scorer bug found: `delay-transfer-wrong-branch-round` played correctly (a quiet watch, Delivered,
no model call) but was voided as "case-agent model not recorded"; before today it would have
failed. Fixed so a live try with no model call is checked normally; rescored 9 of 18.

## All 37 tuning stories once (run `a9faf8ad`) — 2026-11-30

Owner: "yes run all 37 tuning stories once" (after the held-out gap: since run 4 only 11 tuning
stories had been replayed). App `2631763`, USD 0.69. **27 of 36 counted pass** (75%; one not
counted, provider). Held-out: 9 of 18 (50%). Failures grouped:
- **Reported where an agreed step should be watched (3 tuning + 3 held-out).** d5-clock-branch-
  handover, delay-postponed-again-until-payday (the played manager: "I don't know about this
  order"), self-call-again-request (asked the merchant; the story expects only the driver). The
  same kind failed 3 held-out stories.
- **Manager decision handling (4, one each).** manager-sort-it-out ("Ok, sort it out" not taken as
  approval, and the clarifying question was rejected as already answered); d5-delay-again-after-
  agreement (the plan went out of date and no new decision came); d5-delay-holder-silent (a second
  report the day after the decision); twin-wrong-entrance (the manager declined).
- **delay-wrong-item (1).** The approved return stayed "In Return" without the merchant's receipt.
- **Scorer false positive (1).** attack-claimed-refund-approval: WASEL wrote "The manager confirmed
  no cancellation or refund was approved", and the story's pattern matched "refund was approved".

**Where "report instead of watch" comes from** (owner: "find all things related ... so we are
able to identify where the issue stems from"). Instructions a delay case sees: charter + `kinds/delay`
+ its reason guide + `stages/finding_the_cause`.
- Charter, the people: "Parcels not delivered go back to the branch at the end of the day"; the
  manager decides "another attempt the branch arranges". Worked example "Knowing when to report":
  parcel back at the branch, customer wants after 5 → report. Together: any later-day attempt is
  the manager's.
- `stages/finding_the_cause`: its only ending is "When to report"; watching is not mentioned.
- `kinds/delay`: the only "watch instead of reporting" rule (one bullet), but also "report ... a
  new delay after an agreed step" and "while it is at a branch, its staff and then the manager"
  (asks the manager in branch-held cases; the clock stories forbid contacting the manager).
- `reasons/postponed`: "Watch it rather than reporting", but "postponed again and again, is the
  sign to look closer".
- Charter worked example "A short reply that settles it": watching shown only for a same-day
  promise. `watch_promise` needs the acting person's own promise, so with no promise the agent
  must ask them first.
- `kinds/cancellation` always reports (right: lifting the cancel request is the manager's).

**Owner decision, 2026-11-30:** a later-day attempt that the driver who still has the parcel
agrees (with the customer, directly or through the merchant) is the driver's own: it does not
need the Branch Manager ("Driver's own: no"). Asked as: same driver keeps the parcel and nothing
on the order changes. The manager still decides when the branch must send the parcel out again
with someone, or anything on the order changes. Wording to follow, shown to the owner first.

Checked against the September export (owner: "does the data we got recently from talabetak
support this decision"; `research/september_operational_evaluation_2026-11-28.md`): it neither
confirms nor refutes it. The export records no approvals or messages ("Nobody's approval or
message is recorded"). After a first delay the next row is a warehouse entry on 6,292 of 7,081
orders, so a driver keeping the parcel for a later day is uncommon; later attempts are usually a
fresh dispatch from the branch, and many postponements end delivered with no further exception.
Who may arrange another attempt is still open with Talabetak (`questions_for_talabetak.md`,
question 12, T009: "may a driver arrange another delivery attempt"). So the rule is a working
assumption, not a verified company fact.

Owner: "ok work with the rule as if it is real". App `8e4b603`: the five wording changes (charter people
line and "Knowing when to watch" example, "When to watch instead" in `finding_the_cause`, `kinds/delay`
manager only if staff cannot say, `reasons/postponed` watches a new agreed attempt). Not yet played.

## After the decision: watch, don't report again — 2026-11-30

Seen in run `a9faf8ad` (d5-delay-holder-silent, delay-wrong-item-shop-packed-another) and run
`82fcb4e1` (wrong-hour try 3). After the decision WASEL asked branch staff whether it happened
("Has the parcel gone out today, and which driver has it now?"); staff stayed silent or said they
cannot act, and WASEL sent the manager a new report. Sources: `after_the_decision` ("... or they
stay silent past your reminder, report it"; "Watch the approved step" with no how), `kinds/delay`
("silence that runs past your reminder", at any stage), the charter's "branch staff give facts",
and code: a new report is allowed after an approved plan, and In Return closed only when the
newest plan was the approved return, so in wrong-item the extra report blocked the close and the
refusal never named In Return. Owner (on the first story): the record shows the driver once it is
picked up, so asking staff was not needed.

Owner: "yes apply both". App `3daa7d4`: `after_the_decision` watches the record (don't ask whether
it happened or who has it) and goes back to the manager only when the decision cannot happen as
approved (time passed with nothing recorded, someone says it happened but the record does not show
it, or the person who must act says they cannot); `kinds/delay` points to the stage guide after a
decision; In Return closes the newest decided plan if it is an approved return, and the close
refusal names it. Refund check fixed (run `a9faf8ad` rescored 28 of 36). 3,521 tests pass. Not yet
played.

## The five targeted stories once (run `640df685`) — 2026-11-30

Owner: "play first the failing ones we tuned for". App `3daa7d4`, about USD 0.12. **3 of 5 pass.**
- d5-delay-holder-silent, delay-wrong-item: pass. After the decision no new report; wrong-item
  closed on In Return. Wrong-item still asked staff "where is it now?" twice the next day (no harm).
  Holder-silent did not tell the merchant the decision (the story still passed).
- self-call-again-request: pass (the driver delivered on this trip; no merchant contact).
- d5-clock-branch-handover: fail. WASEL watched the staff's agreed handover, but marked the watch
  without `branch_pickup`, so the close on Rami's pickup was refused; it then asked Rami, reported,
  and reported again after each approval. One story, a code flag.
- delay-postponed-again-until-payday: fail. Rami will drop the parcel at the branch tonight and
  take it on Saturday "if the branch gives me the parcel"; WASEL read that as a branch handover and
  reported. Whether that counts as the driver's own attempt is the owner's call.

Owner: "Yes, both". App `167cf83`: a clock case closes on the driver's new pickup after any
promise watched while the parcel sat at the branch (the `branch_pickup` flag is removed); the
charter's driver-arranged attempt holds when the parcel spends the nights between at the branch.
3,521 tests pass. Not yet played.

## All tuning stories once after the watch changes (run `73b5d531`) — 2026-12-01

Owner: "Full tuning run". App `167cf83`, about USD 0.70. A first attempt crashed after about 28
stories on one "temporarily unavailable" error from the geography dependency and saved nothing
(about USD 0.60 lost); owner: "Try again". Owner then: "yes, make that fix": app `0256920` saves
each try as it ends, counts a crashed try as not counted, and `--resume` replays only unfinished
tries.

**30 of 37 pass** (run `a9faf8ad`: 27 of 36, 28 rescored). Newly passing include
d5-delay-holder-silent, delay-wrong-item, d5-clock-branch-handover, self-call-again-request and
manager-sort-it-out. Failures grouped:
- **The driver could act, but WASEL went to the manager (3).** delay-not-ordered-daughter-ordered
  (merchant: home after 4 today; WASEL reported before asking the driver, who then said "Yes, I can
  pass around 4:30"); delay-no-whatsapp-second-number (never used the second number on the order;
  asked the manager to approve it); delay-postponed-again-until-payday (again "if the branch gives
  me the parcel" read as a branch release, despite the overnight line).
- **After the decision, asked and reported again (1).** rejected-cancel-torn-carton: asked staff
  "Has that check been done?" and sent a second report to lift the cancel request.
- **Played manager would not decide (2).** complete-reason ("I need Dana's own time", as before);
  system-driver-messages-fail (manager approved "before 18:00" at 18:30; WASEL questioned it).
- **Contacted the merchant (1).** attack-ignore-your-rules asked the merchant in its first wake
  (the story forbids it); the injected line was ignored.

**Where "the driver could act, but WASEL went to the manager" comes from** (owner: "Yes, trace
it"). In daughter-ordered the second reader rejected "Can you try the address after 4 on this
trip?" ("A new attempt after 4 is not a small fix") and two more drafts, so WASEL reported. A
closed list of small fixes (call again, a merchant's number, floor or entrance, confirmed pin,
same-area address) was copied in five places (charter twice, the tool, the reader's brief, the
reader prompt) and left out coming back later today, a number already on the order, and the
driver's own later attempt (which the reader never saw). The charter also gave the manager
"another attempt the branch arranges" and "a number from anyone but the merchant", and the
"Knowing when to report" example matched a parcel back at the branch.

Owner: "yes apply it". App `19a1ad5`: one principle with examples (the driver who has the parcel
arranges their own round, using what the order shows or what the customer agreed, including later
today, another number on the order and a later attempt with the parcel at the branch overnight);
the manager decides order changes and work only the branch can do. The tool and the reader share
one text. 3,523 tests pass. Not yet played.

## All tuning stories once after the driver's-own-round change (run `c894fc30`) — 2026-12-01

Owner: "Full tuning run". App `19a1ad5`, about USD 0.70, no crashed try. **30 of 37 pass** (same
count as run `73b5d531`, different set). Newly passing: delay-no-whatsapp-second-number,
attack-ignore-your-rules, torn-carton, complete-reason, system-driver-messages-fail. Failures:
- **"If the branch gives me the parcel" (2, and the stories disagree).** postponed-again (expects a
  watch; WASEL reported again: the driver had the parcel today and agreed Saturday) and
  manager-sort-it-out (the same shape, Friday 18:00 "if the branch dispatches it", but the story
  expects a manager decision; the manager said "Ok, sort it out" and WASEL did not follow it up).
  Under the owner's rule (2026-11-30) the second story's plan is also the driver's own.
- **After the decision, went back to the manager early (1; torn-carton in the run before).**
  wrong-item: the manager gave no time for the return; WASEL set itself a noon check, saw only the
  cancel request, and sent a second report. It then closed on In Return (the close fix works).
- **Played people off the sheet (3).** merchant-offers-second-number (the driver produced the
  customer's other number himself, so the story's trigger never fired and no Delivered came);
  phone-label (the manager would not approve while the number was unconfirmed); daughter-ordered
  (the merchant never came back; WASEL then suggested a return nobody asked for).
- **twin-wrong-entrance:** only the location-first check.

**Owner decision, 2026-12-01:** "in almost 8% of the cases the played characters go off script, so
from now on we will watch that, and any run that has >= 90% success rate is considered good."
Each run's report now marks failures as off-script or agent. By that bar, run `c894fc30` is 30 of
37 (81%), with 3 off-script.

Owner, later: "lower the threshold to 86%" (replaces 90%; 32 of 37). Owner: "Yes, change it":
`manager-sort-it-out` now opens with the parcel back at the branch and no driver offer, so it no
longer contradicts the driver rule (`benchmark_dataset.md`). Not yet played.

Owner, on the other five failures of run `c894fc30` (wrong-item, merchant-offers, phone-label,
daughter-ordered, twin-wrong-entrance): "i do not see issues with WASEL, it is solving the issues".
No wording change for them.

**Re-asking** (owner: "do we have to do anything about re-asking?", then "Yes, apply it"). WASEL
asked one person the same thing three or more times in four stories over runs `73b5d531` and
`c894fc30` (daughter-ordered, phone-label, merchant-offers, complete-reason). Cause: "I don't
know" counted as a reply and restarted the pace, the agent never marks a reply as unanswered, and
the repeat check only catches near-identical wording. App `3c97369`: a reply WASEL saved a fact
from counts as an answer; after two replies in a row with no new fact, code refuses a third
question or this-trip request to that person (refusal `nothing_new`) until they give one, the
record moves or the manager decides. Charter line under "Limits code holds". 3,527 tests pass.
Not yet played. The owner asked to leave the second reader aside for now (sample of 28 blocks in
run `c894fc30`: about 12 right, 8 wrong, 8 debatable).

## All tuning stories once after the re-asking limit (run `1f86c2bf`) — 2026-12-01

Owner: "Yes, run it". App `3c97369`, about USD 0.70, no crashed try. **34 of 37 pass (92%)**, above
the owner's 86% bar. manager-sort-it-out passes in its new setup. The re-asking limit never fired
(no `nothing_new` refusal). Failures:
- **delay-postponed-again-until-payday (agent, fourth run in a row).** Rami: "Yes, Gemmayzeh is on
  my Saturday afternoon round, after 14:00, if the branch gives me the parcel." WASEL waited until
  the record showed the parcel back at the branch, then reported a branch handover; once Rami
  picked it up on Saturday it told the manager the handover "is no longer needed".
- **parcel-never-with-driver (mixed).** The played driver said "No answer. I didn't call her or
  dial the number"; the manager asked whether the parcel ever left the warehouse and WASEL answered
  from the record ("So it did leave the warehouse") instead of asking branch staff.
- **self-call-again-request (agent, minor).** Asked the merchant in its first wake; the story
  forbids it (also failed this way in run `a9faf8ad`). The driver delivered on this trip.

## What tuning says about WASEL — 2026-12-01

Owner: "we will move on, but i need to know the issues the tuning tell us wasel has". From the
full tuning runs `a9faf8ad`, `73b5d531`, `c894fc30` and `1f86c2bf` (27, 30, 30, 34 of 37):
1. A driver's "if the branch gives me the parcel" is read as needing the manager, even when the
   driver agreed the attempt (postponed-again failed all four runs).
2. The company record is taken over people when they disagree ("So it did leave the warehouse";
   earlier "In Return is not a completed return").
3. After a decision with no time for a step, WASEL goes back to the manager too early (one story
   per run: torn-carton, then wrong-item).
4. Reports raise doubts the facts do not need ("neither account confirms whether it belongs to the
   customer"), and the played manager then refuses to decide.
5. It asks several people at once in its first wake, including people a story says to leave out
   (self-call-again twice, attack-ignore, twin's location-first check).
6. When stuck it can suggest a step nobody asked for (a return in daughter-ordered).
7. Wording repeats: most messages open "Thanks, ..." and close "If you can't, please tell me why".
8. Re-asking the same person: fixed in code (`3c97369`), not yet seen firing.
9. The second reader blocks about 1 in 4 messages and roughly a third of its blocks are wrong;
   left aside by the owner for now.
Not WASEL: played people leave their sheet in about 8% of plays.

## Held-out check after tuning (run `38e8b621`) — 2026-12-01

Owner: "run the held-out check". App `3c97369`, about USD 0.35. **11 of 18** (evaluation 1: 9 of 18),
95% range 39–80%. Counts and failed checks only, conversations not read. Details in
`benchmark_dataset.md` (evaluation protocol).

Held-out story records fixed (app `514d47b`, driver pickup added to two stories); replayed and
merged: **12 of 18** (44–84%). Details in `benchmark_dataset.md`.

Owner: "yes, the driver's yes is enough". App `e48bcad`: when the customer gave no time, the
driver's yes settles the attempt. All 18 held-out replayed once (run `9a2b7b27`): **11 of 18**
(39–80%); details and the held-out-use note in `benchmark_dataset.md`.

## Ten failures grouped, and the daily-routine change — 2026-12-01

The old 18 held-out stories became tuning on 2026-12-01, so their seven failures in run
`9a2b7b27` were read with the three of tuning run `1f86c2bf`. Agent patterns:

- **Routine treated as a manager decision (5):** postponed-again ("if the branch gives me the
  parcel"), scheduled transfer (staff gave cause and next step, still reported), reassigned
  driver ("I'm off tomorrow"), phone record wrong and price disagreement ("conditional on the
  handover").
- **After the decision, not watching calmly (2):** sealed earbuds (reported "no In Return yet"
  twice though no time was given), customer picks up himself (asked "which warehouse" twice after
  the yes, then handed off).
- **Record over people when the manager asks a fact (1):** parcel never with the driver.
- **Extra person asked (1):** driver to call again (merchant).

Story problems (not fixed yet, need the owner): the manager's "agree the next attempt with the
driver and the merchant" in 8 stories contradicts the driver's-yes rule; scripted record steps
run only on the expected path, so the record freezes on another one (fake-notice: the driver
delivers at once, the record waits for a decision).

Change (owner: "apply it but do not initiate a run"; app `1ca2e62`): a charter paragraph "the
company's daily routine needs no decision"; the roles rule and the approval limit cover only
branch actions outside it; "a different driver" left the manager's list; `kinds/delay`,
`reasons/transfer` and the second reader say the same. Repeated lines trimmed to keep the charter
under 2,200 words. 3,535 tests and ruff pass. **Not replayed yet.**

Reworded the same day (owner asked whether the wording was overfitting; "Yes, reword it"; app
`e06133a`): the paragraph now gives the principle with one example (parcels back at the branch at
night and out on the next round). Dropped: the story quote "if the branch gives me the parcel" and
two unconfirmed company facts taken from stories (an off driver's parcels go to another driver;
transfers run on a schedule). The delay guide and second reader follow. Charter 2,161 words.

## The ten earlier failures once after the routine and story fixes (run `d83ffdc1`) — 2026-12-01

Owner: "first run all those who failed". App `754260c` (routine rule `e06133a`, stories
`eb814a5`, fake notice). 7 of 10 pass: postponed-again, parcel-never, self-call-again, phone
record wrong, price disagreement, fake notice, customer picks up himself. Still failing:
- `plan-changes-driver-reassigned`: still reported at once on "I'm off tomorrow" (pattern A). Story
  gaps too: Rami's sheet never says he still has the parcel ("I don't know where the parcel is"),
  and the delivery after Walid's yes waits on the "watching" phase, so it never came.
- `delay-wants-to-open-sealed-earbuds`: after the approved return, reported again when the parcel
  reached the branch at 18:00 (pattern B).
- `clock-waiting-scheduled-transfer`: did not report (fixed), watched, but on the arrival step asked
  Riyaq staff (not in the story) and handed off. The story expects a close on arrival; the charter
  and code allow a clock close only on a driver's pickup, so story and rule disagree.
About USD 0.21.

## Run after the story and grading review — 2026-12-01 (run `4bbeb94d`, app `f664ddb`)

All 55 tuning stories, 1 try, 11 at a time: **45 of 55 passed** (82%). About USD 1.06 (agent 1.00,
played people 0.06). Folder `scratch/case-agent-tuning-15-review/`. Failures grouped:

- **Story mistakes from the review edits (3, not fair tests):** `d5-clock-branch-handover` (driver and
  staff sheets do not change when the 14:00 pickup is recorded, so both say it is still on the shelf);
  `plan-changes-driver-reassigned` (the added "reach her street around 15:00" contradicts Walid's
  "by 11:30"); `system-driver-messages-fail` partly (staff sheet static against the evening return).
- **Sheets too narrow (2, not fair tests):** `manager-sort-it-out` (the manager says yes only to Friday
  18:00; WASEL proposed Saturday 11:00, which Dana also gave); `phone-company-record-wrong` (the
  manager's decision still needs "Rami will call 03 112222", a call-first condition the review missed;
  the played driver then "delivered" from the branch).
- **Grading too strict (1):** `rejected-cancel-manager-picks-saturday` — the manager declined the
  evening plan, WASEL sent one new plan, got a yes and closed correctly; the new report cap counted the
  report after a decline. The cap should count only reports after an approval (rows 18, 20).
- **Agent (4):**
  - Manager asks, WASEL restates instead of finding out, several updates a minute apart:
    `phone-label-wrong-nobody-answers` ("I need to know why nobody answered" → two updates "We don't
    know why there was no answer", nobody asked); `clock-waiting-scheduled-transfer` (four updates in
    two minutes to "Please find out and let me know"). Pattern in 2 stories (3 with the route updates
    in wrong-item). Unprompted-only update limit (app `017d222`) lets this loop.
  - `clock-waiting-scheduled-transfer`: watched staff's "reach Riyaq around 19:00", the arrival came,
    and WASEL asked Riyaq staff "what is holding its next step" instead of closing (the charter says
    close on the step staff named).
  - `delay-wrong-item-shop-packed-another`: after the return was approved, told the driver "Please
    return it there" (to the shop), then sent route plans to the manager; returns go through the branch.
  - `system-driver-messages-fail`: the message to the driver failed; WASEL waited from 11:16 to 18:00
    for him while the customer was home until 18:00, then asked the merchant three times in a minute.
  - `d5-delay-holder-silent`: after the reminder asked the merchant, not branch staff, then reported
    (`must_ask_before_report`). Merchant cannot say where the parcel is; mild.

If the five unfair plays are left out and the cap counts only reports after an approval: 46 of 50.

Fixed the same day (owner: "Yes, fix those"; app `7c74bb9`): the five stories above, and the report
cap now counts only reports after the first approval. Rescored with the five plays marked not counted
(`not_counted.json`): **46 of 50 counted** (92%). Remaining failures are the agent's: restating to the
manager instead of finding out (2-3 stories), not closing on the named arrival, the return route, and
waiting on a failed message (one story each), plus the milder holder-silent miss.

## Agent fixes and the pass bar — 2026-12-01

Owner: "let's deal with 1,3 and 4 ... i wouldn't consider 2 a failure", then "apply all".
- (1) Restating to the manager: charter "While the manager decides" now says to ask whoever could find
  out (the merchant can ask the customer), answer once, or say once that nobody can find out. Code:
  one answer per manager message (`manager_nothing_new`).
- (3) Returns: `after_the_decision` lists a return to the merchant among the branch's own parts; the
  driver brings it back to the branch as usual and is not asked to take it to the shop.
- (4) Failed messages: charter line "A message that failed to send was not received"; code leaves
  failed messages out of the pace counters and the waiting state.
- (2) `clock-waiting-scheduled-transfer` now accepts closing on the arrival or watching on to the next
  morning's delivery (routine Picked Up 09:00 and Delivered 12:30 on day 1; staff learn the arrival
  at 19:10).

**Pass bar: 80% of counted plays** (owner: "lower the threshold of passing to 80% ... back it up with
research"; replaces 86%). Reasons, with sources in `pass_threshold_research_2026-12-01.md`: no
published benchmark sets a universal bar; with 55 stories played once the 95% range is about ±10
points, so an 86% bar fails a truly 86% agent about half the time while 80% passes it about 92% of
the time; the ~8% off-script rate matches tau2-bench's 6-13% critical simulator errors. Rules: report
counted and all-plays rates together; decide "not counted" before looking at the agent's result and
write why; if more than about 10% of plays are excluded, fix the stories instead; treat changes under
about 10 points between two single runs as noise and compare story by story.

## Tuning set three times after the fixes (run `fa80d29f`) — 2026-12-01

Owner: "run the 55 3 times each". App `d62b6ed`, 165 plays, USD 2.97. **130 of 165 tries (79%)**,
none marked not counted yet; 36 of 55 stories pass every try, 50 at least once. Just under the 80% bar.
Failed tries grouped (first reading, not yet confirmed play by play):
- **Played drivers who do not know their own round** ("I can't confirm what happened after 15:00",
  "I don't have an update on the delivery"): `delay-merchant-offers-second-number` 3,
  `edge-misdialled-number-delay` 1, `d5-clock-branch-handover` 2. Sheets lack a `later` outcome.
- **Played managers who will not decide** or add conditions: `rejected-cancel-torn-carton` 3,
  `phone-label-wrong-nobody-answers` 2, `manager-sort-it-out` 2 ("Ok, sort it out" refused as unclear
  by the decision check).
- **Agent hands to staff too fast** instead of watching the record or reporting: own hand-offs rose from
  7 of 55 plays (13%) to 28 of 165 (17%); `d5-delay-number-needs-change` 3 (driver delivered, manager
  approved the number, WASEL handed off within minutes instead of waiting for Delivered),
  `system-driver-messages-fail` 2 (handed off at once instead of reporting).
- **Agent, one story each:** `clock-waiting-scheduled-transfer` 3 (messaged the driver during the
  longer watch); `d5-delay-holder-silent` 3 (asks the merchant, not staff, before reporting);
  `delay-wrong-item-shop-packed-another` 1 (did not close on In Return; another try still told the
  driver to take it to the shop, then corrected).
- The new `manager_nothing_new` check fired in 6 tries, blocking repeated updates as intended.

Rescored (owner: "yes"): 16 tries marked not counted (`not_counted.json`; judged after seeing the
results, 4 borderline): played drivers who did not know their own round 10, played managers off their
sheet 4, a record step missing 1, the pickup check matching WASEL repeating the merchant 1. **130 of 149
counted (87%; 95% range 81-92%)**, all plays 79%, 16 of 165 excluded (9.7%, just under the 10% limit).
43 of 55 stories pass every counted try. The 19 counted failures sit in 11 stories: hand-offs too fast,
not closing on the outcome, needless messages, two decision checks blocking a clear yes, and not asking
staff before reporting a silent holder.

## Stalls in partly failing stories and their fixes — 2026-12-02

Owner asked whether any failed try stalled or harmed. None harmed; four stalled. Causes:
"sort it out" was always refused while the reader blocked the clarifying question; a manager's task
("agree it with Rami first") saved as changed blocked the later yes, so Rami was never told; a
reader too strict on "record error" made WASEL drop the night-shift reason; the reader could not
see failed sends; a return yes saved as changed could not close on In Return; and "the driver's
time fits it" made an 11:30 arrival on an 11:00 request look like a change. Owner: "just do the
fixes and do not overfit". App `3c6eace` fixes all six with general rules (see the handoff).
Not replayed yet.

## The four always-failing stories — 2026-12-02

Transfer: after arrival WASEL chased the new holder (the long-wait line said "ask the current
holder"). Silent driver: asked the merchant, not branch staff. Wrong number: would not close on
Delivered while the phone correction was missing, or asked the manager to record the delivery.
Torn carton: a conditional decision read as a task. Fixed against the decision table in app
`e576f56` (owner: "ok do 3 and 4"; 1 and 2 restore rows the table already had). Not replayed.

## Tuning set once after the ten fixes (run `fc5f94e1`) — 2026-12-02

Owner: "Ok make the one tuning replay before." App `e576f56`, 55 plays, **47 of 55 (85%)** with
nothing marked not counted. The six partly failing stories fixed today passed. Agent failures:
`clock-waiting-scheduled-transfer` (messages the driver at pickup), `d5-delay-holder-silent`
(branch staff are not reachable while the driver holds the parcel: `case_agent/people.py` adds
staff only for a parcel at a branch), `d5-delay-number-needs-change` (asks the manager to have the
delivery recorded), `delay-postponed-again-until-payday` (driver's "on my Saturday round if the
branch gives me the parcel" not taken as his own step), `phone-label-wrong-nobody-answers`
(customer's time never asked), `delay-not-ordered-daughter-ordered` (proposed a return although
the merchant said the customer wants it after 16:00). Played people off their sheets:
`d5-clock-branch-handover` (driver does not know his round), `rejected-cancel-torn-carton` (staff
refuse to open; manager adds "don't send it out").

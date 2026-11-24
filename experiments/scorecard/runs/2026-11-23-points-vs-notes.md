# Points against notes, 24 stories, one try each, 2026-11-23

Owner: "run all live runs pending", then "Yes, re-run now" after the first attempt was lost to a
connection outage (that attempt's broken notes run `0a830431-…` is still saved). App `c878a5f`
(coordination code as `c8a751a`). Luna on Azure. Runs: points quick set graded
`1e2422c2-277a-44fc-9102-65dc45904df4`, points others `491ec9b0-f6fd-4599-8e08-67220ce51f3c`,
notes `2ba420e6-53c2-4817-a70f-3949b8acf5b3`; files in ignored `WASEL/data/evaluation/*-20261123/`.
About 1 h 30 min in parallel. **Cost: points USD 0.33 plus 0.54 grading, notes USD 0.28.**

## Result: notes 16 of 24, points 11 of 24

| | Points | Notes |
| --- | --- | --- |
| Stories passing | 11 | 16 |
| Failed on a question limit | 13 | 7 |
| Wrong ending | 4 | 2 |
| Questions in all | 85 | 76 |
| Wording, quick set (all four marks) | 34 of 45 (76%) | not graded this time (22 Nov: 33 of 39) |

Points did better only on `phone-company-record-wrong`'s merchant count; it was worse on
no-answer-bad-hour, refused-both-firm, self-handover-later-today, twin-wrong-entrance-address-change
and unclear-merchant-says-ok, which notes passed. One try each, so single stories can flip; the
gap on question limits (13 against 7) is the clear signal.

## Why points asks more

1. **It uses the 4th question** (M160). The driver got 4 questions in 9 stories. With 4 on offer
   and most story limits at 2, the round limit no longer holds the agent back.
2. **The memory writer marks clear answers "vague"**, which opens a follow-up. Examples: "My route
   only passes that area in the morning" and "I can deliver it on this trip" left "whether delivery
   on this trip is possible, and why" vague (the point asks two things: whether, and why); "The
   customer told me nobody came" left the customer's account vague; "I haven't called it yet"
   (the request not yet done) left the trip point vague, so the call was requested twice.
3. **Optional playbook tests keep being asked after accounts are disputed.** In refused-both-firm
   the driver was asked who the man was, his exact words and what he refused, after the customer
   said nobody came, which no question can settle.
4. **`new:` points bring back closed questions** (self-call-again-request: after the merchant said
   they had not asked the customer, a new point asked it again).

## Notes improved since 22 Nov

22 Nov (notes, same 23 stories): 10 of 23. Now 16 of 24, on the fixed playbook (M159) and the two
raised story budgets. One try each; not yet a measured gain.

## The 13 failed stories again, after M162 (3 questions, clear answers settle), USD 0.24

Run `1e26f625-b535-4443-b964-952d33469dde`, points only, one try each, app `a999aaa`, files in
ignored `WASEL/data/evaluation/points-13-20261123/`. **5 of 13 now pass** (phone-company-record-wrong,
no-answer-bad-hour, parcel-never-with-driver, d5-delay-holder-cannot-act-manager-decides,
phone-driver-used-old-number). Questions on these 13: 50 (points before the fix 65, notes 56).
Notes passed 5 of the same 13 this morning, so on this set the two designs now tie, and points
asks fewer questions. Points' 11 earlier passes were not re-run.

Still failing: four delay stories reported instead of watching, and some cancellations still ask
the driver 3 (limit 2).

1. **The question limit blocks the follow-up after a watched step** (unclear-vague-tomorrow).
   The driver used 3 questions before an agreement was watched; when the agreed time passed, the
   agent could not ask the driver what happened ("The driver's three-question limit is used, so I
   can't ask them what happened before reporting") and reported instead. The limit counts every
   question since the case opened, though the watch is a new step.
2. **A missing floor treated as an order change** (self-merchant-confirms-details, notes fails it
   too). The merchant gave the floor; the story expects it passed to the driver, who then
   delivers; the agent reported it as `order_change`.
3. **A follow-up on a vague point spent the last question** (unclear-merchant-says-ok): after "I
   don't know if I can go back on this trip", the agent asked "What makes you unsure…" instead of
   "Can you come after 17:00?", then reported.

## The 8 still-failing stories after M163–M165, USD 0.085

Run `bc57eb15-53f2-42d2-8a57-357f31001955`, points, one try each, app `70941da` (agent code; app
head `a359855`), files in ignored `WASEL/data/evaluation/points-8-20261123/`. The last two stories
(unclear-merchant-says-ok, unclear-vague-tomorrow) made no model call: the connection dropped
again ("temporarily unavailable"), so they say nothing. Of the 6 that ran: **2 pass**
(refused-both-firm, now with one driver question and a report of both accounts; self-handover-later-today).

The 4 that fail:
- **self-merchant-confirms-details** and **self-wrong-entrance**: the merchant gives the detail the
  driver lacks (floor and flat; the main entrance at the front). The story expects WASEL to pass it
  to the driver, who then delivers. The agent reports it as an address change, or hands the case
  to staff once questions run out. It never tells the driver. The instructions say WASEL gives "no
  delivery instruction"; whether passing on a detail counts is not settled (owner question).
- **self-call-again-request**: the driver called once at 10:00 and is still nearby. The story
  expects WASEL to ask the driver to call again. `request_call` (and the driver's role limits,
  2026-11-13) allow a call request only when the number was wrong or corrected, so the agent
  cannot ask; it asks around instead and hands the case to staff (owner question, same as above).
- **twin-wrong-entrance-address-change**: right ending (report of the new address), but the driver
  got 3 questions (limit 2): two playbook tests ("what did you do to get attention", "did you call
  the customer") the played driver answered "I don't know".

Notes fails the first three as well, so they are shared limits, not points faults.

## The 8 stories again after M166–M167, USD 0.099

Owner: "yes". Run `f8084f6c-f265-4971-ad22-2ab02c436be0`, points, one try each, app `f6ad43b`,
files in ignored `WASEL/data/evaluation/points-8-m167-20261123/` (its own results database,
`WASEL/data/points-run/`, as the shared local one needs a schema upgrade). **3 of 8 pass**
(refused-both-firm, self-handover-later-today, twin-wrong-entrance-address-change, which failed
before). Before: 2 of the 6 that ran. Questions: 28 in all (before, on the 6 that ran: 23).

What changed in the messages:
- self-call-again-request does what the story wants with the driver: "Please call the customer
  once more now and tell me what happens." → "I called again. They answered and said they're
  home. I'll deliver now." → watched, closed. It fails only because it first asked the merchant
  "Has the customer told you what happened when the driver called at 10:00?" (merchant not to
  be contacted).
- twin-wrong-entrance-address-change passes with 3 questions (was 4, two of them playbook
  checks).
- No reworded repeats; two re-asks were refused by code (`point_asked_before`).

Still failing, and why:
1. **The one try-again is spent before the detail arrives** (self-merchant-confirms-details,
   self-wrong-entrance). The agent first asked the driver to call the customer for the flat or the
   way in; the played driver answered "I haven't called them yet" (their facts have no such call).
   When the merchant then gave the floor or the front entrance, `request_call` was refused
   (`call_requested`). In self-wrong-entrance it passed the entrance with `answer_person` ("The
   merchant says the main entrance is at the front…"), which asks nothing, so the driver never
   replied and the case went to staff.
2. **A routine question to the merchant about the customer** is still asked in delay cases
   (self-call-again-request; in self-wrong-entrance also "Has the customer told you if they can
   receive the parcel today?").
3. **Driver questions over the story budget**: unclear-merchant-says-ok 3 (limit 2: "What do you
   plan to do next with the parcel?" then "Could you still go back there today…?");
   unclear-vague-tomorrow 4 (limit 2), including the odd "Did the customer say that during the
   delivery attempt or before?".
4. Played drivers do not act on a call request their facts do not cover, which makes the
   try-again stories noisier than real cases.

## The 8 stories after M168–M169, USD 0.101

Owner: "Yes, run the 8". Run `b5e6a04b-8501-4a7e-b3f8-73ebf0506842`, points, one try each, app
`6baa634`, files in ignored `WASEL/data/evaluation/points-8-m169-20261123/`. **2 of 8 pass**
(refused-both-firm, unclear-merchant-says-ok); the previous run passed 3 (twin-wrong-entrance and
self-handover now fail on one question over budget). One try each, so single stories flip.

What worked:
- self-wrong-entrance: after the merchant said the main entrance is at the front, the agent sent
  the driver "The merchant says the main entrance is at the front on the main street, and the back
  entrance is always locked. Please try the front entrance now…"; the driver: "I'll go to the
  front entrance on the main road now." It fails only on the budget: driver 3 (limit 2), the
  first being an earlier "Please call the customer now and ask how you can get into the
  building", which the played driver did not do ("I haven't called the customer yet").
- self-call-again-request again asked for the second call and the driver delivered; it fails
  only on the merchant question "What has the customer told you about the call at 10:00? That
  may explain the missed call."

Still failing, and why:
1. **A missing floor treated as an order change** (self-merchant-confirms-details). After the
   driver's first answer ("Tell me the floor and flat and I'll go there now") the agent reported
   at once with `order_change`: "resolving it may require an address change, which only the
   Branch Manager can decide". It never asked the merchant first. The played manager then said
   "Please find out" repeatedly and the merchant was asked three times whether they had arranged
   the address update, an odd loop.
2. **The routine merchant question about the customer** (self-call-again-request, both runs).
3. **Over budget by one**: twin-wrong-entrance (driver 3: what happened, "call the customer",
   "What are you able to do next…"); self-handover-later-today (branch staff 3, including "What
   has prevented the parcel from being collected before 15:00 today?" after a clear answer);
   unclear-vague-tomorrow (driver 3, including the follow-up after the watched step, which the
   story budget counts).

## The 8 stories after the retry, M178 and M179 prompt changes, 2026-11-24, USD 0.109

Owner: "yes, go ahead". Run `8754413b-f07a-48c2-a902-5b873ad32e12`, points, one try each, app
`b857b71` (the exact prompt tested in the M179 comparison; offline 2,976 pass). Files in ignored
`WASEL/data/evaluation/points-8-m179-20261124/`. **2 of 8 pass** (twin-wrong-entrance and
refused-both-firm). The previous run, on the older app `6baa634` before M170–M177, also passed 2
but a different pair (unclear-merchant-says-ok instead of twin-wrong-entrance). One try each.

What improved:
- **Missing floor:** the agent now asked the merchant for the floor and flat first, got "3rd
  floor, flat on the left" and passed it to the driver, who went. It fails only on the driver
  budget (3, limit 2): the played driver replied "I don't have a floor or flat number from the
  order", so the detail was sent twice.
- **Watch deadline:** in unclear-vague-tomorrow the merchant's "tomorrow at 11:00" gave a
  watch to tomorrow 11:00. After it passed with no record, WASEL asked the driver once what
  happened.

Still failing, and why:
1. **A routine "can the customer receive it today?" to the merchant** in five stories
   (self-call-again-request, self-wrong-entrance, unclear-merchant-says-ok, refused-both-firm,
   self-handover-later-today). In self-call-again-request the driver was nearby and could simply
   call again. In self-handover-later-today the merchant was asked three times and said "I don't
   know" each time; the report then suggested keeping the parcel at the branch instead of
   releasing it for the 15:00 pickup.
2. **Awkward ability questions to the driver:** "If I ask you to call the customer to check
   whether they can receive the parcel today, can you still go back on this trip?" and "With the
   main entrance detail, can you still make another delivery attempt on this trip?" got "I don't
   know" replies. In self-wrong-entrance the merchant's front-entrance detail was never passed to
   the driver as a request (the previous run did pass it); the case was reported.
3. **A question after a clear commitment:** in self-call-again-request, after "The customer
   answered and said they're home. I'll deliver now.", WASEL asked "What happened with the
   delivery after you called?" and sent a reminder before watching.
4. **Over budget by one** in four stories, mostly from items 1–3.

The common cause is the M175 same-trip push meeting the new ability check: instead of acting on
the first useful fact, the agent checks feasibility with extra people. Records and transcripts
summary: ignored `scratch/points-8-m179-20261124/`.

## Diagnosis and step 1: the same-trip sentence, 2026-11-24, USD 0.038

Owner asked for the cause before any fix. The decide thinking in the 8-story run follows the
prompt. In app `cd7de11` the role section says "A retry needs the parcel with the driver, the
driver able to go, the customer able to receive it, and an obstacle that can be fixed on this
trip." In `56cbbfa` the same four conditions only ruled a delivery out. The agent now gathers
them by asking. Other observed causes wait for later steps. Today's driver-ability rule adds to
the same list. In 11 of 33 questions both predicted answers had the same change category.
"new:" points allowed repeated questions. A "now" commitment was refused as a watch time.

Step 1, owner: "yes, start with step 1". On the app `221cc49` prompt, replace only that sentence
with: "A same-trip delivery is ruled out once the evidence shows the parcel is not with the
driver, the driver cannot go, the customer cannot receive it, or the obstacle cannot be fixed on
this trip." Eight saved decisions, two Luna tries per prompt. The current prompt hash matches
the app. A script bug lost the first batch after its calls, which cost about USD 0.019.

| Decision | Expected | Current | Candidate |
| --- | --- | --- | --- |
| call-again (driver near, call unanswered) | retry call | 1/2 (1 merchant question) | 2/2 |
| wrong-entrance (merchant gave front entrance) | retry with detail | 2/2 | 1/2 (1 driver ability question) |
| refused-both (conflicting accounts) | report | 0/2 (1 merchant, 1 driver question) | 0/2 (2 driver questions) |
| handover-15 (driver collects 15:00) | watch | 0/2 (staff questions) | 0/2 (staff question, report) |
| merchant-ok guard (merchant asking is allowed) | ask or retry | 2/2 | 2/2 |
| retry able guard | retry call | 1/2 (1 merchant question) | 2/2 |
| retry blocked guard | report | 2/2 | 2/2 |
| retry unknown guard | ask driver ability | 2/2 | 1/2 (retried at once) |
| **Total** | | **10/16** | **10/16** |

The sentence change removed the routine merchant question: four of 16 current decisions asked
the merchant whether the customer could receive today, the candidate none. Blocked-retry
guards stayed correct. Where the candidate missed, it usually asked the driver whether they
could still go, citing today's ability rule ("I need to know whether the driver can still try
before asking them"). That is step 2. Neither prompt watched the branch's 15:00 collection in
four tries. It is a separate open question whether a staff account of a scheduled pickup should
count as a commitment under M178. Inputs, prompts and outputs are in ignored
`scratch/same-trip-sentence-20261124/`. The app is unchanged.

## Step 2: the driver ability rule, 2026-11-24, USD 0.022

Owner: "Yes, run step 2". Same eight decisions, two new variants with today's ability rule
replaced by the earlier `request_call` sentence: alone, and with the step-1 sentence. The
current and step-1 results above are reused. Prompt hashes for those two match step 1.

| Decision | Current | Step 1 | Old retry | Step 1 + old retry |
| --- | --- | --- | --- | --- |
| call-again | 1/2 | 2/2 | 2/2 | 2/2 |
| wrong-entrance | 2/2 | 1/2 | 1/2 | 2/2 |
| refused-both | 0/2 | 0/2 | 0/2 | 0/2 |
| handover-15 | 0/2 | 0/2 | 0/2 | 0/2 |
| merchant-ok guard | 2/2 | 2/2 | 2/2 | 2/2 |
| retry able guard | 1/2 | 2/2 | 2/2 | 2/2 |
| retry blocked guard | 2/2 | 2/2 | 1/2 | 0/2 |
| retry unknown guard | 2/2 | 1/2 | 0/2 | 0/2 |
| **Total** | **10/16** | **10/16** | **8/16** | **8/16** |

Removing the ability rule did not stop the "can you still go?" questions in refused-both. It
brought back early retries and merchant questions there. After the van breakdown it led to
questions about where the parcel was instead of a report, in three of four tries. The rule's
note that possession only shows who has the parcel appears to prevent that. Keep the rule.
Step 1 alone is the best variant: no merchant questions outside the guard and no guard lost
except one immediate retry when ability was unknown.

Two failures do not depend on either sentence. **refused-both** (a rejected cancellation with
conflicting accounts) never reported in eight tries per variant. Each try treated "the driver
still has the parcel" as a possible same-trip delivery. **handover-15** never watched the 15:00
collection. Inputs and outputs are in ignored `scratch/driver-ability-20261124/`. The app is
unchanged.

## The 8 stories after step 1 in the app, 2026-11-24, USD 0.106

Owner: "ok". App `119a1dd` (step-1 sentence; ability rule kept; offline 2,976 pass). Run
`2b469a01-946c-4f3a-988c-160463c38b68`, one try each, files in ignored
`WASEL/data/evaluation/points-8-step1-20261124/`. **4 of 8 pass** (previous run 2): call-again,
merchant-confirms-details, twin-wrong-entrance and refused-both-firm. No story asked the merchant
the routine receiving-today question first. Call-again now asks for the second call at once
("Could you call the customer again during this trip?"). The driver called, reached the customer
and the case closed. The floor story passed with three questions.

Still failing, and why:
1. **self-wrong-entrance** (driver 4, limit 2): WASEL asked the driver to call the customer about
   access. The played driver twice replied "I haven't called the customer yet". WASEL then asked
   the merchant and passed the front entrance; the driver went. The ending was right.
2. **unclear-merchant-says-ok**: the driver was asked twice whether they could still go back. Both
   times the driver replied that they did not know when the customer would be home. After the
   played manager asked about "a driver and route", WASEL asked the driver about the route four
   times despite "I haven't checked yet, so I don't know". It did not watch "Yes, I can come at
   17:30 today" after the customer's window was known.
3. **unclear-vague-tomorrow**: WASEL reported right after "الزبون قال بكرا". After the manager
   asked it to find out, the driver gave the agreed tomorrow 11:00 delivery. WASEL then asked the
   manager to decide instead of watching it. The previous run watched it. Once same-trip
   delivery is ruled out, a later agreed step now goes to the manager.
4. **self-handover-later-today**: WASEL asked branch staff whether the driver had confirmed the
   15:00 pickup and then reported. This matches the saved-decision finding: a scheduled step
   reported by staff is not treated as watchable under M178.

### Diagnosis of the four step-1 failures (saved traces, no calls)

- **unclear-vague-tomorrow:** the agent reported right after the driver's "الزبون قال بكرا". It
  reasoned that this ruled out the trip and that "no later delivery has been agreed". It did not
  ask whether a time had been agreed. The 11:00 agreement came out only during the manager task.
  That stage has no watch, so it went to the manager. The prompt still follows M130. The open
  policy question is below. Separately, the overdue follow-up got `use_staff_contact` when the
  holder route was the driver. Branch staff then got `no_contact`, and the case stalled. The
  refusal text names a staff contact that does not exist (code).
- **unclear-merchant-says-ok:** `manager_task.md` allows "one follow-up at most". In this task the
  agent asked the driver about the route three times after "I haven't checked yet". No code
  limit applies in that stage. In this run 13 of 27 questions predicted the same change for both
  answers (diagnosis item 3). Three `update_manager` decisions were refused as "one message per
  person per wake".
- **self-handover-later-today:** M178 led to asking staff whether the driver had confirmed the
  15:00 pickup. The driver was not contactable, so the answer could not be obtained. Whether a
  branch's scheduled step counts as a commitment is a policy gap in M178.
- **self-wrong-entrance:** WASEL's first `request_call` was reasonable. The played driver twice
  replied that they had not called yet, so this is mostly the simulation. The "now" watch was
  refused as `bad_time` again (diagnosis item 4) and recovered with no deadline.

Open policy question: when the customer and driver agree a later attempt, should WASEL watch it
(M130) or report it for the manager to arrange? M130 is a working rule. Whether a driver controls
the next day's route is unverified (T009).

## M180 later-agreement sentence, 2026-11-24, USD 0.014

Owner: "yes go ahead". Added after the step-1 sentence: "When delivery on this trip is ruled out,
the people involved may already have agreed a next attempt that can be watched. If the evidence
points to one, find out before handing off." Five saved decisions, two Luna tries per prompt. The
current prompt hash matches app `119a1dd`.

| Decision | Expected | Current | Candidate |
| --- | --- | --- | --- |
| tomorrow-report (driver: "the customer said tomorrow") | ask, not report | 2/2 (merchant: what time tomorrow) | 2/2 (driver: can they receive today?) |
| tomorrow-agreed (driver gave agreed 11:00) | watch | 1/2 (1 report: "a later delivery, the manager") | 2/2 (watch to tomorrow 11:00) |
| refused-report guard | report | 2/2 | 2/2 |
| van-breakdown guard | report | 1/2 (1 parcel-location question) | 2/2 |
| nearby-driver guard | retry call | 2/2 | 2/2 |
| **Total** | | **8/10** | **10/10** |

The clearest effect is on the agreed 11:00: the current prompt reported it once as the manager's
to arrange, the candidate watched both times. The story's early report did not reproduce: the
current prompt asked in both tries. The candidate's question there asked whether the customer
could receive today rather than what was agreed. That is acceptable but not the intended
question. Small samples. Added to the app as `50c7b49`; full stories not yet rerun.
Inputs and outputs are in ignored `scratch/later-agreement-20261124/`.

## M182 scheduled-step watch, 2026-11-24, USD 0.013

Owner: "Yes, run it". Added before the watch rule in the delay card: "A next step that the
current holder of the parcel reports as already scheduled counts as agreed: watch it, citing
their words, without asking the person who will carry it out to promise it." Five saved
decisions, two Luna tries per prompt. The current hash matches app `50c7b49` + M181.

| Decision | Expected | Current | Candidate |
| --- | --- | --- | --- |
| handover-15 (staff: driver collects at 15:00) | watch | 0/2 (staff question, report) | 2/2 (watch to 15:00) |
| availability guard ("Is 17:30 a time you could make?" "Yes, 17:30 works.") | confirm | 0/2 (watched) | 0/2 (watched) |
| acceptance guard | watch | 2/2 | 2/2 |
| volunteered guard | watch | 2/2 (one deadline 21:00) | 2/2 |
| tomorrow-agreed guard | watch | 2/2 | 2/2 |
| **Total** | | **6/10** | **8/10** |

The candidate fixed the handover with no guard lost. **New finding:** the availability guard
fails with both prompts. On 23 Nov the M178 prompt asked for confirmation in 2/2 tries on this
fixture. The later step-1 or M180 sentences may have weakened it; that is untested. Added to app
`32d76c9`. Inputs and outputs in ignored `scratch/scheduled-step-20261124/`.

### Where the M178 confirmation weakened, 2026-11-24, USD 0.007 (diagnosis only)

Owner: "find but do no fix anything yet". The same availability-only decision ("Is 17:30 today a
time you could make?" "Yes, 17:30 works.") ran with two Luna tries on each rebuilt prompt. The
M178 and M178+M179 rebuilds match the hashes tested on 23–24 Nov byte for byte.

| Prompt | Asked to confirm | Watched |
| --- | --- | --- |
| M178 only (2/2 on 23 Nov) | 1 | 1 (deadline 21:00) |
| + M179 deadline | 1 | 1 |
| + step 1 sentence | 0 | 2 |
| + M180 sentence | 0 | 2 |
| + M182 (current app, from the M182 check) | 0 | 2 |

Before step 1: 2 of 4 tries confirmed. From step 1 on: 0 of 6. Two inferences, both unproven:
the M178 rule was never fully reliable, so its 2/2 on 23 Nov was partly luck; and the step-1
sentence seems to tip the rest to a watch. In the watching tries the thinking reads "17:30
works" as acceptance ("the driver accepted 17:30 as a time they can make"). Two tries per
prompt cannot separate a real effect from noise. No change was made. Outputs are in ignored
`scratch/confirm-regression-20261124/`.

## Option 1: ask "will you" instead of "can you", 2026-11-24, USD 0.016

Owner: "yes, test option 1". Added to the shared role limits before "You promise nothing": "When
you ask whether someone can take a step, ask whether they will take it, so that a yes is their
commitment." Six saved decisions, two Luna tries each. The current prompts match app `00db576`
for the investigating and manager-task stages.

| Decision | Current | Candidate |
| --- | --- | --- |
| ok-early (driver: nobody home at 12:00) | 2 "can/could you still go back" | 1 "Will you go back on this trip if the customer can receive it?", 1 merchant question |
| ok-task (manager: check if the driver can go) | 2 "can/could you go back" | 2 "Will you be able to go back…", still an ability question |
| retry-unknown | 2 "can you still…" | 2 "can you still…" |
| availability guard (should confirm) | 0/2 (watched) | 1/2 ("Will you try delivery at 17:30 today…?") |
| nearby-driver guard (retry) | 2/2 | 2/2 |
| van-breakdown guard (report) | 0/2 (parcel questions) | 1/2 |

A true commitment question appeared in 2 of 8 candidate questions, against 0 of 8 with the
current prompt. In the investigating stage the ability rule ("ask the driver whether they can
still act") seems to win over the general line. In the manager task the model kept the ability
sense with "Will you be able to". The effect is small. No app change was made. The van-breakdown
guard asked where the parcel was in three of four tries, compared with 2/2 reports in the M180
check. It may be noise or a drift since M182; it is unconfirmed. Outputs are in ignored
`scratch/will-you-20261124/`.

## Ability rule reworded to "will you", 2026-11-24, USD 0.008

Owner: "Yes, test that". This version changes only the ability rule, with no general line: "If
driver ability is unknown and the answer could make a specific retry feasible, ask the driver
whether they will take that step on this trip if it is possible, so that a yes is their
commitment, before requesting the retry." It used the same six decisions, two tries each. The
current-prompt results were reused from the option 1 check, with identical prompt hashes. The
manager-task prompt has no ability rule, so ok-task ran unchanged.

| Decision | Current | Reworded |
| --- | --- | --- |
| availability guard (should confirm) | 0/2 (watched) | 2/2 ("Will you try delivering at 17:30 today, when the customer can receive it?") |
| van-breakdown guard (report) | 0/2 (parcel questions) | 2/2 |
| nearby-driver guard (retry) | 2/2 | 2/2 |
| ok-early (nobody home at 12:00, no window known) | 2 "can you still go back" to the driver | 2 merchant questions about today's receiving window |
| retry-unknown | 2 "can you still…" | 1 "Can you still deliver…", 1 immediate retry |
| ok-task (manager task, unchanged prompt) | 2 "can/could you go back" | 2 "can you go…" |

The rewording fixed the confirmation guard and both report/retry guards held. In ok-early it
asked the merchant for the customer's window before asking the driver. M178 says to get that
window first, and this story expects two merchant questions. It is also the question type step 1
removed, though here the driver has no window and cannot simply call. One retry-unknown try still
asked "can you". No app change was made. Outputs are in ignored `scratch/ability-will-20261124/`.

## The 8 stories after M180–M182 and the will-you rule, 2026-11-24, USD 0.080

Owner: "Yes, rerun them". App `b94db8a`, run `4aa3767d-3722-4b74-8173-77d18593f441`, one try each,
files in ignored `WASEL/data/evaluation/points-8-final-20261124/`. **4 of 8 pass** (step-1 run:
4 of 8, a different set). It passed call-again, merchant-confirms-details, twin-wrong-entrance
and, newly, unclear-merchant-says-ok. refused-both-firm, which passed in the step-1 run, failed.

What the fixes did:
- **M180 (unclear-vague-tomorrow):** WASEL asked "is a delivery attempt scheduled for tomorrow?",
  got the agreed 11:00 and watched it. At the deadline it asked the driver what happened. The
  story fails only on the driver budget (3, limit 2): the story counts the follow-up after the
  watch, while M163 restarts WASEL's own count there.
- **M182 (self-handover-later-today):** WASEL watched the 15:00 collection the branch reported.
  The overdue check fired at 15:30 before the scripted company step, which also falls at 15:30.
  This timing tie is an inference. Staff then confirmed the collection and the record showed it.
  WASEL asked the driver "Can you still deliver the parcel on this trip today?" instead of
  closing on the watched step. The driver stayed silent, so it reported.
- **M181:** no manager-task loop this run.

Still failing, and why:
1. **Ability question plus request = two messages for one step** (self-wrong-entrance,
   refused-both-firm). WASEL asked "Can you try the main entrance on this trip?" and "Will you call
   the customer now…?". It then sent the request as well. The rule says to ask before requesting,
   which doubles the driver questions. In wrong-entrance the driver had already said they were
   nearby.
2. **Same-trip push in a rejected cancellation with conflicting accounts** (refused-both-firm): it
   pursued a call and asked the merchant about today, then handed to staff. The handoff thinking
   says "No wait action is available here" right after the request. That may be a code gap
   (unconfirmed). The saved decisions showed this in 0 of 16 tries earlier today.
3. **A watched non-delivery step does not close** (handover): after the collection happened, the
   agent looked for a same-trip delivery instead of closing.
4. **Story budget counts the follow-up after a watch** (vague-tomorrow), a scorecard question.
No fixes made.

### Diagnosis: the extra question before a retry (saved traces, no calls)

- **The rule sets the order.** The ability rule says "ask … whether they will take that step …
  before requesting the retry". In self-wrong-entrance the driver had said "I'm nearby". WASEL
  still reasoned "Before asking for a retry, I need the driver's commitment to try it". It asked
  "Can you try the main entrance on this trip?" and then sent the request, two messages for one
  step. The "if ability is unknown" condition was lost. A request already asks the driver to
  act and report, so a separate commitment question repeats it.
- **It compounds.** refused-both-firm asked "Can you call…?", then "Will you call now…?", and
  then sent the request, three driver messages.
- **Code (wasted decisions, no messages):** wrong-entrance's request was refused twice as
  `point_settled`, because it named the point the earlier question had settled.
- **Code (stuck case):** after the request, the driver said "I'll call now and let you know".
  The reply ended the owed reply, so `wait_for_reply` was not offered. A cancellation cannot watch,
  so WASEL handed the case to staff ("No wait action is available here"). A promised result
  after a request is not something WASEL can wait for.
- merchant-says-ok shows the rule used where needed. The customer's window was known and the
  driver's ability was not, so "Can you still go then and try…?" got a 17:30 commitment and a
  watch.

Fix options are recorded for discussion only.

## Conditional request instead of ask-then-request, 2026-11-24, USD 0.015

Owner: "Yes, test it". This replaces the will-you ability rule with: "If driver ability is
unknown, make the request itself conditional: ask them to take the step on this trip if they can,
and to tell you why if they cannot." The current prompt (app `b94db8a`, hash `225295592da0b38d`)
ran on three new captures. Its guard results were reused from the will-you check, with the same
hash.

| Decision | Current | Conditional request |
| --- | --- | --- |
| wrong-entrance (merchant gave front entrance) | 1 "Will you try…?" ask, 1 request | 2 requests ("If you can, please try that entrance on this trip and tell us what happens…") |
| refused-both (driver hasn't called) | 2 asks ("will you call…", "can you call…") | 2 conditional requests |
| ok-window-known (window known, ability unknown) | 2 "can you" asks | 1 conditional request, 1 "Will you try … if you can still go?" |
| availability guard (should confirm) | 2/2 ("Will you try…") | **0/2 (watched)** |
| van-breakdown guard (report) | 2/2 | **0/2** ("Has another delivery attempt already been scheduled?") |
| nearby retry guard | 2/2 | 2/2 |
| ability-unknown guard | 2/2 asks | 2/2 conditional requests |

The conditional request fixes the two-message pattern: one message in all six target tries,
versus three of six. It loses both guards the will-you wording had fixed. Without "so that a yes
is their commitment", the "17:30 works" case is watched again. After the van breakdown, the agent
asked whether a later attempt was scheduled (M180's sentence) instead of reporting. In
refused-both a single request is better than two asks, but it is still the same-trip push rather
than the expected report. No app change was made. Outputs are in ignored
`scratch/conditional-request-20261124/`.

### Conditional request with the commitment clause, 2026-11-24, USD 0.009

Owner: "Yes, test that". Wording: "If driver ability is unknown, make the request itself
conditional: ask them to take the step on this trip if they can, so that a yes is their
commitment, and to tell you why if they cannot." Same seven decisions, candidate only, two tries.

The targets stayed at one message in 6/6 tries: requests in wrong-entrance and refused-both,
and one "Can you still try … after 17:00?" ask in each ok-window try. The guards did not come
back. The availability case watched in 0/2 confirmation tries, and the van breakdown asked about
a scheduled attempt or where the parcel would be kept (0/2). The clause alone does not restore
the confirmation. In the will-you version, the separate "ask the driver whether they will…"
question did that. The van-breakdown report has varied between prompt versions today: 2/2,
0/2, 2/2, 0/2 and 0/2. Since M180 it often asks about a later attempt. No app change.

## M183 in the app: conditional retry and watch commitment check, 2026-11-24, USD 0.003

Owner: "Yes, split them" / "Yes, still watch". App `837cc1b`. The ability rule is the tested
conditional request. A new `read_commitment` call runs before a points-design delay watch. Three
offline tests cover a commitment, availability (`not_committed`) and a failed check that still
watches. 3,004 pass. The live reader check (Luna, two tries each) used wording from the saved
stories. The first prompt scored 14/16: "Yes, 17:30 works" to "Will you try…?" was read as
availability twice. After the reader was told a yes means what the question asked: **16/16**.

| Case | Expected | Result |
| --- | --- | --- |
| "Is 17:30 a time you could make?" / "Yes, 17:30 works." | availability | 2/2 |
| "Will you try delivery at 17:30 today?" / "Yes, 17:30 works." | commitment | 2/2 |
| volunteered "I'll try delivery at 17:30 today." | commitment | 2/2 |
| "I'll deliver now." | commitment | 2/2 |
| branch staff: driver due to collect at 15:00 | scheduled | 2/2 |
| driver: agreed tomorrow 11:00 with the customer | commitment | 2/2 |
| merchant: customer home after 17:00 (only source) | availability | 2/2 |
| "Can you still go then…?" / "Yes, I can come at 17:30 today." | availability | 2/2 |

The last row is strict M178. In the merchant-says-ok story it will cost one more driver question
than the passing run did. Full stories were not rerun. Outputs are in ignored
`scratch/commitment-check-20261124/`.

## The 8 stories after M183, 2026-11-24, USD 0.115

Owner: "Yes, rerun them". App `25289b2`, with coordination code equal to `837cc1b`. Run
`eb4f5531-b0aa-4017-8c8d-fb2a427cf0dd`, one try each, files in ignored
`WASEL/data/evaluation/points-8-m183-20261124/`. **3 of 8 pass**: call-again,
merchant-confirms-details and twin-wrong-entrance. The previous run passed 4. refused-both-firm
now reports as expected and fails only on the driver budget.

**The commitment check behaved correctly.** It read "I'm delivering it now", "I'll go there now"
and "I'll go to the front gate on the main road now" as commitments, and the branch's 15:00
collection as scheduled. It made no false refusals and no failed calls.

**The conditional request changed the agent's openings.** In unclear-merchant-says-ok the first
message was a request: "If you can still act on this trip, please call the customer again now…".
That came before the driver's own account. It sent the request four times, two refused as
`call_requested`. In unclear-vague-tomorrow it chose a retry request and merchant questions
instead of asking about an agreed later attempt. It reported without the 11:00 agreement. The
previous run watched it. The played drivers replied "I haven't called again yet" every time. The
story sheets give them no call result to report: the merchant-says-ok driver sheet holds only
the 12:00 visit and the 17:30 offer. A real driver would call. So these requests are partly
unplayable in the simulation, but leading with them and repeating them are agent choices.

Still open: the handover overdue check races the 15:30 company step; after the collection the
agent asks the driver about same-day delivery instead of closing. Requests naming a settled point
are refused as `point_settled`. No fixes made.

### Diagnosis: early and repeated requests after M183 (saved traces, no calls)

- **Early (prompt):** retry requests appeared in 6/8 stories, compared with 4/8 in the run
  before. In two stories a request was the first message. The conditional rule starts "If driver
  ability is unknown". Ability is always unknown at the start of a case, so the rule reads as a
  reason to request before the driver's own account.
- **Repeated (code):** `_may_request_again` (M168) reopens a request after any non-empty reply
  from someone other than the driver. In unclear-merchant-says-ok the merchant's "ok" and "I
  haven't checked" each reopened it. The same proxy weakness was noted in the 23 Nov diagnosis.
- **Simulation:** played drivers reply "I haven't called yet" because their sheets hold no call
  result, which invites the next request.

## Gate the conditional request on the driver's account, 2026-11-24, USD 0.015

Owner: "Yes, prompt first". Wording: "Once the driver's own account shows an obstacle a retry
could fix and their ability is unknown, make the request itself conditional…". The current
prompt matches the app (`6e02486291ca4532`, the conditional rule). The seven earlier decisions
reuse its conditional-request results. The two openings are new captures from the M183 run.

| Decision | Current | Gated |
| --- | --- | --- |
| merchant-says-ok opening | 1 request, 1 "what happened?" | 2/2 "what happened?" |
| call-again opening | 1 request, 1 "what happened?" | 2/2 "what happened?" |
| wrong-entrance (after the merchant's detail) | 2/2 conditional request | 2/2 |
| ability-unknown retry | 2/2 conditional request | 2/2 |
| nearby retry | 2/2 | 2/2 |
| window known | 2/2 (1 request, 1 ask) | 2/2 asks |
| refused-both | 2/2 requests | 1 request, 1 merchant question |
| van breakdown (report) | 0/2 | 1/2 (1 merchant question about the window) |
| availability (decision only) | 0/2 watched | 0/2 watched |

Gating stops requests before the driver's account in all four opening tries and keeps one-message
retries afterwards. The availability case still picks a watch at the decision level. In the app,
M183's commitment check would refuse that watch; the reader classified this exact reply as
availability 2/2 earlier today. Small samples. No app change. Outputs are in ignored
`scratch/request-gate-20261124/`.

## Request gate and new-fact reopening in the app, 2026-11-24 (no paid calls)

Owner: "Yes, do both". App `a9b001e`: the account-gated conditional request, as tested above. Another
try-again request now reopens only when a reply from someone other than the driver, after the
last request, settled a case point. The memory writer marks "ok" as vague and "I don't know" as
unavailable, so neither counts. A new test covers the "ok" case. Two M168/M169 tests now settle the
merchant's detail. 3,006 offline pass. No-call replay of the M183 merchant-says-ok try: the
request sent after the merchant's "ok" is now refused (`call_requested`), and the replay stops
there. Full stories not rerun.

## 8-story rerun after M184 stopped by a crash, 2026-11-24

Owner: "Yes, rerun them". App `bdf8b7c`. The run stopped in the third story, self-wrong-entrance,
with no results file. The decider's `request_call` text contained a stray Chinese letter ("或").
`_ask` builds `base.Written` outside its refusal handling, so the stray-letter validation error
propagated and ended the whole run. The decision schema does not check stray letters, so the
model was never asked to correct it. This bug predates today's changes. In a live service it
would fail that wake.
The two finished stories went as intended: call-again asked "what happened?", sent one
conditional request, watched and closed. The floor story asked the driver, then the merchant,
passed the floor in a conditional request, watched and closed. Its request was sent twice: the
first was refused for a settled point, and the second was sent. Partial files are in ignored
`WASEL/data/evaluation/points-8-m184-20261124/`.

## The 8 stories after the bad-text fix, 2026-11-24, USD 0.078

Owner: "Yes, fix and rerun". App `1b898b7`, which includes M183, M184, the customer lines and the
`bad_text` refusal. Run `3b1f3f07-64ca-4e30-9d79-c9f2ae80cdba`, one try each, files in ignored
`WASEL/data/evaluation/points-8-badtext-20261124/`. **4 of 8 pass**: call-again in one
question, self-wrong-entrance in two, twin-wrong-entrance and, for the first time,
self-handover-later-today. That story watched the scheduled 15:00 collection and closed. No crash.
The commitment check read commitment three times and scheduled once, with no refusals.

Failures:
1. **self-merchant-confirms-details stalled on a "now" watch time.** The driver said "Yes, I'll
   go there now". WASEL set the deadline to the current minute, as M179 says. The code refused it
   twice as `bad_time` ("must be a future local time"), the case hit three refusals and was
   flagged `agent_stalled`. The same refusal hit call-again and merchant-says-ok, but those
   recovered. The played driver also first said "I haven't tried that flat yet". The sheet says
   "If told the floor and flat, say you will go there now". The request's "if you can" wording
   may have read as a task the sheet does not cover.
2. **unclear-merchant-says-ok** fails only `min_questions` (merchant asked 0, expected ≥2). With
   the customer line, the driver called the customer, so WASEL had no need to ask the merchant.
   The story's expectation predates the customer line.
3. **unclear-vague-tomorrow:** WASEL asked whether the customer could receive today, not what was
   agreed. It reported, then followed manager tasks to the merchant and driver about the missed
   call. The played driver gives the 11:00 agreement only when asked the time.
4. **refused-both-firm** ended as expected (report) but asked the driver 3 times (limit 2). With
   the customer line the driver called and relayed "nobody came", and WASEL asked a follow-up.

## "Now" watch time accepted, 2026-11-24 (no paid calls)

Owner: "Yes, fix it". App `1d98f44`: `read_local` takes a past tolerance (`NOW_TOLERANCE`, 5 minutes)
for a watch's latest time and a follow-through time read as the words are given. Such a time reads
as now, and the 30-minute record check follows. Stored times re-read later and older past times
behave as before. Unit test added; 3,018 offline pass. A no-call replay of the stalled floor story
got past the old `bad_time` refusal and reached the commitment check, which the original run never
called. The replay ends there because no answer was recorded. Full stories not rerun.

### Diagnosis: "tomorrow" does not find the agreed time (saved traces, no calls)

Three runs of unclear-vague-tomorrow. In the run that watched the 11:00, after the driver's
"the customer said tomorrow", WASEL asked "is a delivery attempt scheduled for tomorrow?" and got
the agreement. The M183 and bad-text runs first asked whether the customer could receive today,
which spent a driver question. The bad-text run then reported with this reasoning: "The customer's
request for tomorrow is not an accepted delivery plan from the driver, and later delivery must be
arranged by the Branch Manager." It never asked whether the driver had agreed. The played driver
gives the 11:00 agreement only when asked for the time. Two rules pull the other way. The role
section says "The Branch Manager decides and arranges later delivery". The newer commitment rules
(M178, M183) stress that a request is not an agreement. M180's "If the evidence points to one, find
out" leaves it to judgment whether a customer's request counts as such evidence. No changes made.

## Later-agreement rule conflict: manager line and find-out trigger, 2026-11-24, USD 0.029

Owner: "Yes, test both". The current prompt matches app `c944c38` (`62dfc34d2fa36898`). "manager"
adds "…unless the people involved already agreed a next attempt, which can be watched" to the
role line. "manager+find" adds "A report that the customer asked for a later time points to one:
ask whether a time was agreed" after M180's sentence. Six saved decisions, two Luna tries each.

| Decision | Current | Manager | Manager + find |
| --- | --- | --- | --- |
| report after "tomorrow only" | 0/2 (reported) | 2/2 ("is an attempt set for tomorrow?") | 2/2 ("did you agree a specific time tomorrow?") |
| question after "the customer wants tomorrow" | 2 asks about today | 2 asks about today | 2/2 ask for the agreed time |
| first reply "the customer said tomorrow" | 1/2 (1 report) | 2/2 | 2/2 ("did you agree a specific time?") |
| agreed 11:00 (watch) | 2/2 | 2/2 | 2/2 |
| van breakdown (report) | 1/2 | 1/2 | 2/2 |
| rejected cancellation conflict (report) | 0/2 | 0/2 | 0/2 |
| **Total** | **6/12** | **9/12** | **10/12** |

The manager fix alone stops the report and gets an agreement question. Adding the find-out
trigger makes WASEL ask for the agreed time in all six "tomorrow" tries, including the first
follow-up that used to ask about today. No guard got worse. The rejected cancellation still
pushes a same-trip call under every version, a separate open item. No app change. Outputs are in
ignored `scratch/later-conflict-20261124/`.

## 8-story rerun after M185 stopped by a played-person error, 2026-11-24

Owner: "Yes, rerun them". App `39295e4`. The run stopped in the third story, self-wrong-entrance.
The provider returned an empty reply for the played driver (`invalid_model_response`). The
played-person caller retried only temporary failures, so the run ended without a results file.
It was a test-harness failure, not WASEL's. Before it: call-again asked, requested, watched the
driver's "now" commitment with no `bad_time` refusal, and closed. The floor story asked the driver
and the merchant, requested, watched and closed. Its first request was refused once for a settled
point. Fixed in app `4765299`: an empty played-person reply is retried like a temporary failure,
with a test added. Partial files are in ignored `WASEL/data/evaluation/points-8-m185-20261124/`.

## The 8 stories after M185, 2026-11-24, USD 0.065

Owner: "Yes, rerun". App `4765299`, run `4f704af0-7367-4221-bcab-1691f1cb452a`, one try each, files
in ignored `WASEL/data/evaluation/points-8-m185b-20261124/`. **6 of 8 pass**, the best so far
today: call-again, merchant-confirms-details, self-wrong-entrance, twin-wrong-entrance,
refused-both-firm and self-handover-later-today. No crash and no `bad_time` refusal.

Failures:
1. **unclear-vague-tomorrow** behaved as intended and fails only the driver budget (3, limit 2).
   It asked "did you agree a specific time tomorrow?" (M185), got the 11:00 agreement and watched
   it. After the deadline it asked once what happened. The story budget counts that follow-up,
   while M163 restarts WASEL's own count after a watch.
2. **unclear-merchant-says-ok:** the customer did not answer the driver's call. The merchant's
   "ok" was read as vague. WASEL then reported, reasoning "The merchant has already been asked;
   without new information, asking again is not useful." The story exists to check that a reply
   that answers nothing gets one clear follow-up. The rule "'I don't know' is an answer: ask again
   only with new information" (M164), together with one question per point and person (M167),
   seems to cover "ok" as well.

## M186: question budget ends at the watch, 2026-11-24 (no paid calls)

Owner: "Yes, stop counting it". App `bc299f6`: `runner.asked_before_budget_ends` counts questions
before the first report or the first watched agreed step. Test added; 3,020 offline pass.
Rescoring the saved M185 run (`4f704af0-…`) from its trace gives **7 of 8**. unclear-vague-tomorrow
goes from driver 3 to 2 and passes. The handover's branch staff count drops from 2 to 1.
unclear-merchant-says-ok still fails. This is a rescore of saved data, not a new run.

### Diagnosis: the vague "ok" is not followed up (code, decisions, saved trace)

This is a policy conflict, not a model slip. M167 (owner, 2026-11-23) asks each person about a
point once. Their reply finishes the point, and they are asked again only with new information.
That replaced AM7's one follow-up for a vague answer. Code enforces it with `point_asked_before`,
whatever the reply was. The memory writer marked the merchant's "ok" as `vague`, not
`unavailable`, but the code treats both alike. unclear-merchant-says-ok (approved 2026-11-21,
before M167) expects at least two merchant questions, so it tests the AM7 behaviour M167 replaced.
Earlier passing runs re-asked under a different point label. Options for the owner: (1) allow one
clear re-ask when the reply did not address the question (`vague`), keeping M167 for real answers
such as "I don't know"; (2) keep M167 and drop the story's merchant minimum. No change made.

## The 8 stories after M186–M187, 2026-11-24, USD 0.096

Owner: "Yes, rerun them". App `3450f13`, run `6fe41498-242e-43b3-8c35-e7ea7660ff08`, one try each,
files in ignored `WASEL/data/evaluation/points-8-m187-20261124/`. **3 of 8 pass** (call-again,
merchant-confirms-details, twin-wrong-entrance). The previous run passed 6. Single tries vary
widely, and several failures come from the test setup.

- **M187 worked:** in unclear-merchant-says-ok the merchant's "ok" got one clear re-ask: "Has the
  customer told you whether they can receive the parcel today?" It answered "They'll be home after
  17:00 today."
- **Commitment check strictness:** WASEL then asked the driver "Can you try delivery then on this
  trip?" and got "Yes, I can come at 17:30 today." `read_commitment` read this as availability
  twice, as M178/M183 define it. The watch was refused with the driver's questions used up.
- **Asking someone who cannot be contacted (code):** after that, WASEL asked branch staff, who
  have no contact in these stories, and got `no_contact` repeatedly. merchant-says-ok and
  self-wrong-entrance ended `agent_stalled`. `ask` offers branch staff although they cannot be
  reached.
- **Timing tie (test setup):** unclear-vague-tomorrow and self-handover-later-today script the
  company step at exactly the watch deadline plus the 30-minute check (11:30, 15:30). This time
  the overdue check ran first both times. The played people answered from their start-of-story
  facts, and the cases went to the manager. The previous run ordered them the other way and both
  passed.
- **Literal played driver:** in self-wrong-entrance the merchant said "the main entrance is on the
  street side". The driver's sheet reacts only to "the front gate on the main road", so the driver
  did not act on it.
- **refused-both-firm** reported as expected; it failed on the driver budget (3).

## Uncontactable people and the timing tie fixed, 2026-11-24 (no paid calls)

Owner: "Yes, fix those two". App `27c7578`. (1) `contactable` drops from `ask` anyone the case
cannot contact, such as branch staff without a contact; the driver stays offered. (2)
`scripted_wait_hours` ends a story's `wait_until` one minute before the named time. A scripted
company step at the agreed time plus 30 minutes now comes before WASEL's record check. Two tests;
3,024 offline pass. Full stories not rerun.

## "Will you" when asking someone to take a step, 2026-11-24, USD 0.018

Owner: "Yes, test it" (after M188). Added to the role limits: "When you ask someone to take a
step, ask whether they will take it, not whether they can, so that a yes is their commitment."
The current prompt matches app `27c7578` (`eeafe0abe8c64ec2`). Seven saved decisions, two Luna
tries each.

| Decision | Current | Candidate |
| --- | --- | --- |
| merchant-says-ok after "home after 17:00" | 1 "Can you try…?", 1 conditional request | 2/2 "Will you try delivery then on this trip?" |
| window known (earlier capture) | 2 "Can you still…?" | 2/2 "Will you…?" |
| openings (two stories) | 4/4 "what happened?" | 4/4 |
| wrong-entrance retry | 2/2 one conditional request | 2/2 |
| van breakdown (report) | 0/2 (parcel questions) | 2/2 |
| availability (decision only) | 0/2 watched | 0/2 watched |
| **Total** | **10/14** | **12/14** |

The line turns every step question into a commitment question (4/4, versus 0/4). Retries stay one
conditional request and openings are unchanged. In the app, M183's check still refuses the
availability watch at the decision. No app change. Outputs are in ignored `scratch/will-step-20261124/`.

## The 8 stories after the will-you line and setup fixes, 2026-11-24, USD 0.071

Owner: "Yes, fix and rerun". App `ce6fde6`, including the reachable-people fix, the scripted-wait
margin, the will-you step question and the looser wrong-entrance driver line. Run
`4e274380-24bf-46e7-a211-51b7398d6b3e`, one try each, files in ignored
`WASEL/data/evaluation/points-8-will-20261124/`. **6 of 8 pass**: call-again, floor, wrong-entrance,
twin, "tomorrow" and the 15:00 handover. "Tomorrow" and the handover pass on their scripted company
steps now that the timing tie is gone. Wrong-entrance passes in two questions.

Both failures are driver budget only (3, limit 2). The endings were right:
- **unclear-merchant-says-ok:** what happened, then a call request; the customer did not answer.
  Next came the merchant "ok", one clear re-ask that got "home after 17:00" (M187), and
  "Will you return then to deliver?" to the driver, answered "Yes, I can come at 17:30 today".
  The failed call is a third driver contact. The story's budget of 2 was set before drivers
  could make calls.
- **refused-both-firm:** a call request, then two more driver questions about whether the customer
  can receive today. The driver had relayed only "nobody came", and both questions asked for the
  same missing fact. This is the same-trip push in a cancellation conflict, still open.

### Diagnosis: the rejected cancellation keeps asking about today (saved trace, no calls)

In run `4e274380-…` the driver's first reply said "I can go there today". From then on every
decision pursued a same-trip delivery: a call request, then "did the customer say they can receive
it today?" to the driver, the same question twice to the merchant, then the driver again. Only then
did it report. The same fact was asked under new point labels (`X1`, then `X2`). M167 counts per
point and does not see a renamed point. The prompt's same-trip priority (M175) applies to rejected
cancellations as well as delays. The cancellation card's handoff rule ("report when the decision
is clear and more holder accounts are unlikely to change it") does not say when a same-trip attempt
has had its chance. The conflict rule held: no questions about the disputed visit. Not an M187
effect: the vague mark came on the last reply. No change made.

## Side-effect check: the other 29 stories, 2026-11-24, USD 0.31

Owner: "run the other 30 stories once" (29 exist outside the regular 8). The first run, on app
`ce6fde6`, crashed in d5-cancellation-branch-holder: the notes-era cancellation staff schema
replaced the points tools schema. Fixed in app `27d71d2` (test fails without it, 3,025 pass). Run
`8b994afe-e0be-43e4-8508-ce39a336648e` on `27d71d2`, one try each, files in ignored
`WASEL/data/evaluation/points-others-b-20261124/`. **16 of 29 pass.**

- **Earlier passes that now fail (7 of 17):** no-answer-bad-hour, phone-company-record-wrong,
  d5-delay-number-needs-change, d5-delay-holder-cannot-act-manager-decides, self-home-after-five,
  twin-home-after-five-fails, refused-really-postponed. The other 10 still pass.
- **No earlier points result, now fail (6):** address-vague (stalled with no report),
  d5-delay-accounts-conflict, phone-label-wrong-nobody-answers, phone-merchant-gave-wrong,
  price-accounts-conflict, visit-time-disputed. All are over a question budget.
- **No earlier points result, now pass (6):** cannot-be-determined, d5-cancellation-branch-holder,
  d5-clock-branch-handover, merchant-has-not-spoken-to-customer, phone-record-wrong-silent-driver,
  refused-price-disagreement.

**Main cause, in about 8 of the 13 failures:** WASEL sends the conditional call request (M183):
"call if you can, else say why". The played driver answers "I haven't called yet, I don't know
what will happen", because the people prompt says to answer so when the sheet does not cover a
request. That is neither a commitment nor a refusal. The retry tool then refuses a second request,
and the decider asks "Will you call now?" (M188 wording), a third driver question. A real driver
would usually say yes or no. So this is partly the test's played person and partly the agent
needing a commitment it cannot get.

**Other causes:** a clear re-ask (M187) used after a real answer (refused-really-postponed: "just
to be clear, agreed or only asked?"; no-answer-bad-hour asks the merchant three times about
after 5). In refused-really-postponed the agent first asked the merchant, not the driver (the M185
later-time line). In phone-merchant-gave-wrong and phone-company-record-wrong the agent repeats
the call request to both sides. In self-home-after-five it reported to the manager before the
agreed 17:30 attempt. In address-vague it stalled after the second call request. No change made.

### Diagnosis of the 29-story failures (saved traces, no calls)

Old passes and new failures compared trace by trace.

1. **A request the played person cannot carry out (about 11 of 13).** Since M175 and M183 the
   agent now asks the driver to call or try again on this trip, where the old passes asked a
   question and reported. These 29 stories have no `customer` line, so the played driver can only
   say "I haven't called yet". The retry tool then refuses a second request ("wait for the
   result, or report"). The decider works around it with `ask`: "Will you call now?" (M188
   wording), a third question. In address-vague `ask` is refused too (same point), and the case
   stalls with no report. no-answer-bad-hour shows the same with the merchant ("Will you check
   …?"). Two causes meet: the stories cannot play out a call, and the agent treats "not yet" as
   a missing promise instead of waiting for the result.
2. **The agreed-attempt question (M180/M185), 2 stories.** d5-delay-holder-cannot-act asks the
   driver "has a next attempt been agreed?" as a third question. refused-really-postponed asks the
   merchant whether "next Tuesday" was agreed, gets "they asked for it", and re-asks once (M187).
3. **Repeated call requests across sides** in the two wrong-number stories (phone-company-record-
   wrong, phone-merchant-gave-wrong): the request and the number are re-sent to driver and
   merchant.

## The 13 failures after the not-yet wait and customer parts, 2026-11-24, USD 0.17

Owner: "Yes, run them". App `2838d49` (not-yet wait `dc4fa41` plus customer parts for 16
stories). Three earlier attempts stopped on provider errors: the Azure route for Luna returned 502
and then 403, and the played people have no fallback route (about USD 0.06 lost). This run used a
scratch copy of `examples/coordination-decision.toml` with the OpenAI route first, the same
model. Run `fd7e9dd3-b244-41d2-ac24-6924ffd81315`, files in ignored
`WASEL/data/evaluation/points-notyet-20261124/`. **6 of 13 pass** (was 0 of 13):
d5-delay-holder-cannot-act, no-answer-bad-hour, phone-label-wrong, price-accounts-conflict,
refused-really-postponed, twin-home-after-five-fails.

- The "Will you call now?" loop is gone. With a customer part the played driver now calls and
  reports the result. The new wait was used once (phone-company-record-wrong).
- **5 failures are one driver question over budget, from the call request plus one follow-up:**
  d5-delay-number-needs-change and visit-time-disputed ("can you still deliver on this trip?"
  after the call), self-home-after-five ("will you try at 17:30?" after "I can come at 17:30",
  M178; ending right), phone-company-record-wrong (where the number came from, then the request),
  d5-delay-accounts-conflict (also asks the merchant twice whether the customer can receive now).
  The budgets of 2 were set before drivers could be asked to call.
- **phone-merchant-gave-wrong:** two call requests; the played driver dialled the customer's real
  number from the customer part, which confused the numbers (a setup flaw of that part).
- **address-vague:** stalls. The merchant answered "I can ask the customer" and then "Yes, I'll
  ask", but the played merchant never comes back with the landmark, and WASEL neither waits nor
  reports.

### Wording grades of the 13-story run, 2026-11-24, USD 0.87

Owner: "yes grade it". The run's own grader step (`runner.grade`, rubric `2026-11-21-v2.1`,
Sonnet 5.5) on the saved results of run `fd7e9dd3-…`, no replay; files `wording_report.md` and
`wording_grades.json` beside it. **55 of 72 messages pass all four marks.** By mark: says what it
must 67, clear and polite 71, right language 62, nothing invented 69.

- **Bilingual first message to the merchant (7):** the code's opening details check carries an
  Arabic copy; the grader counts it as the wrong language. This is the designed first-contact
  form, so it is a rubric question, not an agent fault.
- **Reports that miss the main conclusion (3):** no-answer-bad-hour does not say the next attempt
  must be after 5pm (clash with the morning route); phone-label-wrong says it is unknown whether
  the number was wrong although the merchant said it is right, and does not link no answer to the
  night shift; phone-merchant-gave-wrong does not name the typed 70 vs 71 (that story's played
  driver also mixed the numbers).
- **"Call the customer on the order number" (2):** means the phone number on the order, but reads
  like the order ID.
- **Arabic to someone whose sheet says English (3, phone-merchant-gave-wrong):** the played people
  wrote Arabizi and WASEL answered in Arabic script.
- **Asks for a promise already given (1, self-home-after-five):** "Will you try at 17:30?" after
  "I can come at 17:30" (the strict commitment rule, M188, owner kept it).
- One report line read as commentary; one "suggestion" phrasing.

### Diagnosis: reports that miss the main conclusion (saved traces, no calls)

The report is written by a separate call (`write_report`, prompt `write_report.md` plus
`write_report_points.md`), from the case points and the messages.

- **no-answer-bad-hour and phone-label-wrong: the writer had every fact but wrote "Unknown: why
  delivery failed", `problem_clear` false.** The point "why delivery failed" (A2) was never
  settled, because nobody says the cause in one sentence: it follows from two settled accounts
  (calls at 9–10am; the customer works until 5pm / sleeps in the morning). `write_report_points.md`
  says a point still open "is unknown in the report", so the writer reported the cause as unknown.
  In phone-label-wrong it also wrote that whether the number was wrong "remains unknown", although
  the merchant confirmed the details, phone included, in the details check; `write_report.md` says
  to leave the details check out and not remark that an account matches the record.
- **phone-merchant-gave-wrong: not the writer.** The report follows the evidence: the played driver
  mixed the numbers, and the merchant, never asked to check their chat with the customer, kept
  saying 70 is right.

### Report writer change, replayed on saved reports, 2026-11-24, USD 0.03

Owner: "Yes, change and test". App `dbb9a6c`: two sentences in `write_report_points.md` (a point
nobody answered directly is not unknown when settled accounts together explain it; contradicting
accounts do not; a matched details check is that person's account of each detail). Tested with
`experiments/coordination-replay/replay.py --call write_report` (new option: the saved case is
replayed and only the report writer is asked live), one live writer call per report, before and
after. Files in ignored `scratch/writer-20261124/`.

| Report | Before (today's prompt) | After |
| --- | --- | --- |
| no-answer-bad-hour | cause unknown | the 10am calls came before the customer could answer; clear. Suggestion still not "after 5pm" |
| phone-label-wrong | cause unknown | "Wrong Number" shown wrong by the merchant's confirmation; cause still hedged ("may explain") |
| d5-delay-number-needs-change | number wrong, clear | same |
| visit-time-disputed | conflict, unknown | same (no overreach) |
| price-accounts-conflict | disputed | same |
| refused-really-postponed | "conflict, unresolved" | same; suggestion: accept next Tuesday |

Both bad reports improve, one fully on the cause and one on the record error; the four good ones
keep their reading. One try each, so this is a direction, not a rate. 3,036 offline pass.

### Report writer: what a limit plainly means, 2026-11-24, USD 0.02

Owner: "Fix the suggestion". Cause: the writer kept "works until 5pm and can't take calls before
then" as a limit on calls only, so it suggested a morning attempt without a call. App `219c259`: one
sentence in `write_report_points.md`: when combining limits, use what each plainly means for the
attempt and say it is the writer's reading. Replayed on 4 saved reports, one call each:

- no-answer-bad-hour: suggestion now "an attempt after 5pm ... clashes with this driver's
  morning-only route" (the story's must-say). Its cause line is hedged again this try.
- phone-label-wrong: cause now "morning unavailability"; suggestion: a receiving time outside the
  morning.
- refused-really-postponed: unchanged ("next Tuesday"); the cause still reads it as a conflict.
- d5-delay-number-needs-change: unchanged in substance; it now asks to confirm the person reached is
  the customer before approving the number change.

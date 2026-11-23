# Fewer odd questions: plan — 2026-11-23 (haf330)

Owner, 2026-11-23: the agent's questions are "somewhat odd … really odd and unnecessary"; make
it "less constrained", "more coherent", fewer interrogations. Points design only; "notes" stays
frozen. Evidence: every question in the latest points runs (24-story run, 13-story and 8-story
re-runs), read one by one.

## What the odd questions look like

1. **A checklist after a full first answer.** The driver says "I went to the building, there is
   no floor on the order, I still have the parcel, I'm nearby"; the next question is "What did you
   do to try to reach the customer?" Same with "Did you go to the address?", "Which number did you
   call?", "What time did you call?". These are playbook tests asked even when the first answer
   already explains what happened.
2. **The same question again in other words.** "Did you go to the address?" then "Just to clarify,
   did you visit the address…?"; "Can you still deliver on this trip?" then "Can you get past the
   locked entrance and deliver on this trip?"; "Which number did you call?" then "What number did
   you dial?"; the merchant asked three times to "check with the customer".
3. **A routine question to the merchant about what the customer said** about a call or visit the
   merchant was not part of ("Has the customer told you what happened when the driver called at
   10:00?"), asked in almost every delay story, usually answered "I don't know".
4. **Questions about later-delivery limits before they matter**, sometimes with "please also
   confirm the order details" added though the details were already confirmed.
5. **No way to just help.** When the merchant gives the floor or says the main gate is at the
   front, the agent cannot tell the driver; when the driver called once and is still nearby, it
   cannot ask for a second call. So it keeps asking around, then hands the case to staff.

## Where these come from

- **The points list is a to-do list.** Code puts every playbook test for the recorded reason into
  `points` as an open item (often 10–20), shown first and in full. The prompt says each question
  must name an open point. The agent reads the open items as work to finish.
- **"A vague answer gets one follow-up per point and person"** reads as an invitation; the memory
  writer marks partial answers `vague`, so the agent re-asks the same point in other words.
- **"When a reply only repeats what the record says, test one possible cause from `playbook`"**
  and **"Ask the merchant when a playbook test needs their information"** push testing whether or
  not the account already explains the failure.
- **"Start with each person's own account when it is missing"** makes the merchant a person whose
  account must be collected, so the customer-relay question goes out by default.
- **"Give no delivery instruction" and `request_call` only for a wrong or corrected number**
  (role limits of 2026-11-13) block the helpful step (item 5).

## Choices

**Owner, 2026-11-23:** Q4 declined ("i remember predicting the answers previously improved the
output"); the two predicted answers stay. Q1, Q2, Q3 and Q5 approved ("Yes, build 1, 2, 3, 5"):
M167. Replays need a separate go-ahead.


- **Q1. Hide the playbook's tests from the points list.** `points` shows the core facts, any
  point the agent added, and any test already touched (with its quote). The playbook stays in the
  case file as background. A question may still name a playbook test, a core point or `new:`.
  Expected: no checklist questions after a full answer.
- **Q2. One question per point per person; no rewording.** Remove the follow-up rule from the
  prompt. Code: once a person was asked about a point and replied, that point is finished for
  them, whatever the reply (an unclear reply goes into the report as they said it). They may be
  asked about it again only after new information (as M164 already says), with `new:` naming
  what is new. Replaces AM7's one follow-up.
- **Q3. Replace the testing rules with one judgment rule.** Remove "test one possible cause…" and
  "Ask the merchant when a playbook test needs their information". Instead: "Ask only what you
  need for the next step. When someone's account already explains what happened, use it; check a
  detail only when the answer could change what happens next. Ask the merchant when they may know
  something that changes the next step, such as a missing address detail, how to reach the
  customer, or what the customer told them." Keep "I don't know is an answer" and M165.
- **Q4 (declined). Shorter question reasons.** Replace the two predicted answers (`answers`) with one short
  `why` field: what the answer would change. Less ritual in every decision; the question still
  needs a reason.
- **Q5. Help the driver finish this trip (the owner's decision today, M166).** `request_call`
  becomes "ask the driver, once in a case, to try again on this trip": call the customer again,
  and/or use a detail someone gave (floor, flat, entrance), and tell WASEL the result. Still: no
  order record changes, no new time or date, a real address change goes to the manager. Then the
  agent waits for the result or watches the step the driver agrees.

Kept as they are: 3 question rounds per person and 8 per case (the safety stop), M163–M165,
the report rules, the memory writer's word-for-word quotes, the "notes" design.

## How it will be checked

1. Offline: the design's tests, a new test per change, and the replay tool reproducing the
   saved conversations up to where a change refuses a recorded question.
2. Live decision replays (about USD 0.002 each, owner's go-ahead first) at the decisions that
   asked odd questions: self-call-again-request, self-wrong-entrance, self-merchant-confirms-details,
   twin-wrong-entrance-address-change, no-answer-bad-hour, parcel-never-with-driver,
   unclear-merchant-says-ok. About 15 decisions, about USD 0.03.
3. A full run only if the owner asks.

## Result, 2026-11-23

Built in the app (see the handoff entry). 15 live decision replays: 13 skip the odd question
(call or detail passed to the driver, waiting, or reporting instead), one still re-asks (code
refuses it now), one asks another playbook test. Record: `experiments/coordination-replay/README.md`.
Not yet run as full stories.

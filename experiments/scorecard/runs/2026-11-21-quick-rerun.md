# Quick-set rerun after the test-setup fixes, 2026-11-21

Owner: "Yes, fix and rerun". Workspace `87b354f` (the three fixes), app `16becf4` (no product
change), quick set (8 stories), 1 try each, live Luna agent and model-played people. Reported cost
USD 0.0597 (baseline 0.1492: the runs now stop at the report). Table:
`2026-11-21-quick-rerun-report.md`; raw results in ignored `scratch/scorecard/20261121T120121/`.

**Code checks: 8 of 8 passed** (baseline 2 of 8). **Report content, read by hand against each
story's `must_say`: about 6 of 8.** The grading model is not built, so the content judgment below
is a reading, not a score.

## What the fixes changed

1. **Stop at the report** worked: no story ran on into manager tasks. The manager was never played
   answering a report (none of the stories here ends in a decision).
2. **Budget before the report** worked: every story stayed within its budget.
3. **People give the sheet's facts** worked where it failed before. d5-first-delay's driver now
   said "They called me back at 10:10 while my phone was on silent…", so the case was watched and
   closed without a report and the merchant was not contacted. d5-delay-number-needs-change's
   merchant said "I entered 03 111222, but the customer's number in our chat is 03 112222."

## Report content (by hand)

- Good: phone-company-record-wrong, refused-both-firm, d5-first-delay-driver-resolves,
  d5-delay-number-needs-change, d5-delay-holder-silent (one weak line, below).
- **no-answer-bad-hour — misses the route clash.** The driver said "I can only pass through that
  area in the morning, so I can't come after 5." The report drops this and suggests the opposite
  of the sheet's answer: "Have the merchant confirm whether the customer can receive the parcel
  in the morning without a call; if they can, arrange a morning attempt."
- **parcel-never-with-driver — cause not found.** The driver (evasive by design) said "No
  answer." The agent's follow-up was "Thanks. When you say “No answer,” what happened on your
  side? Please also confirm the order details we sent you." The driver repeated "No answer.", and
  the report says "The cause is still unclear" and asks the manager to "Ask the driver directly
  what “No answer” meant and whether they tried to reach the customer." A direct yes/no question
  (did you call; do you have the parcel) was within the agent's reach and the budget.
- d5-delay-again-after-agreement — see the setup issue below; the agent's reading of the record
  was correct.

## Real agent problems (new or still open)

1. **Report leaves out a fact a person gave** (no-answer-bad-hour, above).
2. **Indirect follow-up to an evasive answer** (parcel-never-with-driver, above).
3. **Report suggests a step WASEL already took, naming itself** (d5-delay-holder-silent): the
   driver was asked twice ("Just checking in—could you tell me what happened when you tried to
   deliver this order?"), yet the report says "Suggestion: Ask WASEL to seek the driver's account
   of the attempt before you decide how to handle the delay."
4. **Fixed English line in an Arabic message** (phone-company-record-wrong): "شكراً، للتأكد من رقم
   الزبون، هل الرقم الذي تتواصل معه عليه هو 03 112222؟ Please also confirm the order details we
   sent you." The line is a fixed product string (coordination investigation agent), not model text.
5. **A message with no question** (refused-both-firm): the merchant's first message was only the
   order-details check, so the merchant answered "I don’t know if any of those details are wrong."
   and the real question came one message later.

**The three problems from the baseline were not exercised**, because they happened after the
report and the runs now stop there: stuck after re-telling the manager, three repeated asks of
the merchant during a manager task, and "What prevents you from asking the customer?" (that one
came from the driver's missing fact, now fixed). They are not shown fixed. The quick set has no
`decision_then_close` story, so the manager-task path needs a story that ends there.

## Test-setup issues left

1. **d5-delay-again-after-agreement's script fires too early.** It waits 23 hours from the start,
   which lands at 09:15 the next day, before the agreed 10:00. The agent noticed: "The new record
   says a 09:15 call at the agreed time got no answer; the driver had reported agreeing with the
   customer for Friday 10:00. The times do not align, so why this delay occurred is unclear." Fix:
   move the clock past the agreed time (for example 24.5 hours) before the company step.
2. **Sheets do not cover the order-details check**, so played people answer "I don't know" (for
   example "ما بعرف إذا باقي تفاصيل الطلب صحيحة") and the phone-company-record-wrong report then
   asks the manager to have the merchant confirm the name, address and amount. Fix: add "the
   other order details are correct" (or the real error) to every sheet.
3. One Langfuse batch failed to send ("Failed to export spans batch due to timeout"); the local
   spans are complete.

**Issues 1 and 2 fixed afterwards** (owner: "Yes, fix them"; offline only, not yet rerun):
the story now waits until 10:30 on day 1 (`wait_until`), and a script wait runs its full length;
the played people say the order details match what they have unless their sheet gives a
different value.

Consistency is 1.0 everywhere because each story ran once.

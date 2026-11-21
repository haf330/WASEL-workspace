# Quick set, 3 tries, 2026-11-21 (night)

Owner: "Run it with 3 tries". Workspace `72bc942` (budget 3 for parcel-never-with-driver, people
read sheet times from the story's start day), app `6622f84`, quick set, 3 tries each, live. USD
0.198, 47 minutes. Table: `2026-11-21-quick-3-tries-report.md`; raw results in ignored
`scratch/scorecard/20261121T210123/`.

**Stories passing every try: 6 of 8; at least once: 8 of 8. Tries passing: 21 of 24.**
Consistency 1.0 everywhere (same ending, first person asked and people contacted in all tries).
All three failed tries are the question budget, from repeated asks.

## Fixes checked

- **People read sheet times from the start day — worked.** In all 3 tries of
  d5-delay-again-after-agreement the driver gave the 10:00 event, e.g. "I rang and called again at
  10:00, but nobody answered. I still have the parcel." (the evening run: "I don’t know").
- **parcel-never-with-driver at budget 3 — passes 3 of 3**, and each report finds the true cause,
  e.g. "The driver says the parcel was never loaded, so they did not go to the address or call."

## Failed tries (real agent problems: asking again what was already answered)

- **phone-company-record-wrong, try 3 — merchant 3 (limit 2).** After "الرقم اللي عندي 03 112222،
  وحكيت مع الزبون عليه هالصبح.", WASEL asked "شكراً للتوضيح. ماذا أخبرك الزبون عن محاولة التوصيل، وعن
  أي قيود لديه لاستلام الطلب؟" and then "فهمت، شكراً. من أين جاء الرقم 03 111222 الموجود حالياً على
  الطلب؟". The report was right.
- **no-answer-bad-hour, try 2 — driver 3 (limit 2).** After "…around 10am each time, but nobody
  answered.", WASEL asked "Thanks, that helps. What did you hear or see on the calls after you
  dialled?" (answered already), then the useful "Can you still reach the address after 5pm today
  on this trip?".
- **no-answer-bad-hour, try 3 — merchant 3 (limit 2), and the blunt question again.** WASEL asked
  "Could you ask the customer what happened when the driver called around 10am? Please also
  confirm the order details we sent you." and then "Thanks, that helps. To know whether their
  account may still be available, what prevents you from asking them?"

## Other findings

- **no-answer-bad-hour reports now name the route clash** in the tries that asked the driver about
  after 5pm, e.g. "the current driver's morning-only route conflicts with the customer's before-5
  call restriction." (try 3).
- **People fault, small:** played merchants say they cannot ask the customer ("I can’t ask them,
  but they work until 5pm…"), which no sheet says. It appears when pushed to ask the customer.
- Three Langfuse batches failed to send (timeouts); the local spans are complete.

## What this means

On code checks the agent is steady (consistency 1.0) and passes most tries. The main problem left
is asking a person again for something they already answered or cannot know, sometimes bluntly.
The owner will revise the agent architecture later, so no agent fix was made. Report content is
still judged by hand until the grading model is built.

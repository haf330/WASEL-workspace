# Points design, one-story live smoke check, 2026-11-22

Owner: "Yes, run one". Story `no-answer-bad-hour`, one try, Luna on Azure, checks only (no
wording grades), `coordination_memory = "points"` (M156 memory, M157 tools, M158 instructions,
M159 playbook). App `7ef9cca`. Run `f12bf6c9-5d34-4456-98c7-c204d28a2316`, saved in the local
app database (Test results shows "Design: points"); files in ignored
`WASEL/data/evaluation/20261122T220125/`. **Cost USD 0.014.**

## Result: fails the question budget only

Ended as expected with one report. Failed check: driver asked 3 (story limit 2); merchant 1.
Earlier "notes" runs of the same story: driver 3, 3 and 4 (21–22 Nov), all failing the same
check. One try, so no comparison claim.

## Mechanics: all worked

- Every decision was a valid tool choice: no correction rounds, no refused action.
- Tools by stage worked: `wait_for_reply` was offered only while a reply was owed; once the
  driver had 3 questions, `request_call` left the list and the decider reported.
- The memory writer's 15 point updates all passed the word-for-word quote check.
- The report was written from the points and messages.

## What the agent sent (English part; first messages also carry the Arabic)

1. To the driver: details check, then "What happened when you tried to deliver the order?"
2. To the merchant: details check, then "What has the customer told you happened when delivery
   was tried?"
3. To the driver: "Was the number you called 03 222333, the number shown on the order?"
4. To the driver: "What time of day did you make those calls?"
5. To the Branch Manager: "What happened: The driver says both calls went unanswered around
   10am; the merchant says the customer cannot take calls before 5pm. The merchant does not know
   whether the driver also went to the address. / Earlier on this order: delayed 2 times (25 Nov,
   No Answer; 26 Nov, No Answer) / Suggestion: Have the driver confirm whether they have the
   parcel and can go today, and have the merchant confirm whether the customer can receive it
   after 5pm. Schedule a retry only if both can. / If they stay silent: If either stays silent,
   do not schedule a retry until availability is known; decide whether to proceed with
   cancellation."

Replies: driver "The details match what I have. I called the number on my list twice, and it rang
but nobody answered." / merchant "I don't know if delivery was tried. The customer works until
5pm and can't take calls before then." / driver "Yes, it was 03 222333." / driver "Both calls
were around 10am."

## Two memory-writer faults found

1. **A point nobody asked was marked `vague`.** From "the number on my list" the writer set K1
   (which number) to vague. The decider then spent the driver's third question on it, although
   the playbook's condition for K1 (the customer's side says nobody called, or something suggests
   another number) did not hold. General principle: a reply can leave a point vague only when it
   answers a question about that point; otherwise the point keeps its state.
2. **`unavailable` from someone who could not know.** From the merchant's "I don't know if
   delivery was tried" the writer set E5 (did the driver go to the address) to unavailable,
   though only the driver could know. General principle: a point is unavailable only when a
   person who could know it says they do not.

Both can be enforced by code in the writer's check, like the quote check. Fixed afterwards in
app `b951428` (owner: "Yes, fix them"): code drops such updates and traces them as
`point_update_dropped`, keeping the rest; not re-run live yet.

## Re-run after the fix (app `b951428`), USD 0.013

Run `50c7fe05-b27a-4d21-952c-c3e837c0cfd5`, files in ignored `WASEL/data/evaluation/20261122T221641/`.
Ended with a report; failed only the question budget again (driver 3, limit 2; merchant 1). No
correction rounds, no refused actions, no dropped memory updates.

What the agent sent (English part): to the driver, the details check and "What happened when you
tried to deliver this order?"; to the merchant, the details check and "Thanks. What has the
customer told you happened when delivery was attempted?"; to the driver, "Thanks. Around what
time did you call on each delivery attempt? I'm checking whether it was before the customer
could take calls."; to the driver, "Thanks, that helps. Since the customer can't take calls
before 5pm, can you still go there after 5 today on this trip?"; then the report: "What
happened: The driver says both calls were around 10am; the merchant relays that the customer
can't take calls before 5pm, which explains the failed contact. Unknown whether the driver also
went to the address; they could confirm. / Earlier on this order: delayed 2 times (25 Nov, No
Answer; 26 Nov, No Answer) / Suggestion: Have the driver confirm the parcel's location and the
merchant confirm whether the customer can receive after 5; then arrange a later delivery with a
route that fits. / If they stay silent: If either stays silent, hold off on scheduling until you
know where the parcel is and when the customer can receive."

Replies: driver "The details match what I have. I called the number on my list once each time,
and nobody answered." / merchant "The customer told me they work until 5pm and can't take calls
before then." / driver "Both times were around 10am." / driver "My route only passes that area
in the morning, so I can't go after 5 today."

**Reading.** The number question is gone (the writer settled "which number" instead of marking
it vague). The three driver questions are now the playbook's own path for "calls at a bad hour":
the driver's account, the time of the calls (the test for that cause), then "can you come at a
time the customer can receive it" (that cause's `when_established`). The story allows the driver
2 questions but must say the clash with the driver's morning route, so the playbook and the
story's budget disagree; owner decision. The report's suggestion asks the manager to confirm
things already known (the customer can receive after 5) or not asked (where the parcel is).

## Third run after M160 (app `7373561`: 4 rounds per person, story driver budget 3), USD 0.013

Run `09c7c622-2cf1-4d5c-a0d6-df0b37628b40`, files in ignored `WASEL/data/evaluation/20261122T223341/`.
**Passed** every check: report ending, driver 3 (budget 3), merchant 1. The 4th round was not
used. One refused action (`reply_pending`: a second driver question while the first was owed),
then the agent waited, as designed; no correction rounds, no dropped memory updates.

What the agent sent (English part): to the driver, the details check and "What happened when you
tried to deliver the parcel?"; to the merchant, the details check and "Thanks. What has the
customer told you about what happened when delivery was attempted?"; to the driver, "Thanks,
that helps. Did you go to the delivery address on either of those attempts?"; to the driver,
"Thanks for clarifying. The customer says they can take calls after 5pm. Can you still go to the
address after then on this trip?"; then the report: "What happened: The driver says both calls
around 10am went unanswered; the merchant relays that the customer could not take calls before
5pm. The number called and whether the driver visited the address are unknown, so the failure's
full cause is not established. / Earlier on this order: delayed 2 times (25 Nov, No Answer; 26
Nov, No Answer) / Suggestion: Assign a driver whose route reaches the address after 5pm for the
retry; the current driver's morning-only route does not fit the customer's call restriction."

Replies: driver "The details match. I tried twice, both around 10am. I called once each time,
but nobody answered." / merchant "The order details match. The customer told me they work until
5pm and can't take calls before then." / driver "I don't know. I only know the calls rang and
nobody answered." / driver "No, my route passes that area only in the morning."

**Reading.** The driver gave the call time unasked, so the time question was not needed. The
agent's second driver question ("did you go to the address?") changed nothing: failed contact
already explained it, which the No Answer advice in the playbook says; the agent itself said
so two decisions later. The report covers all three must-say facts, and its suggestion is a
move the manager can make. It calls the cause "not determined" because the number called and
the visit are unknown, which is more cautious than the accounts need. One try only.

## Two more tries (app `7373561`), USD 0.033

Run `a7301748-8df5-4f9f-acdf-4a72d9e14b35`, files in ignored `WASEL/data/evaluation/20261122T224005/`.
Try 1 **passed** (driver 3, merchant 1). Try 2 **failed** the budget: merchant 3 (limit 2),
driver 3. Both ended with a report and had one `reply_pending` refusal followed by a wait.
Across the three tries since M160: 2 of 3 pass.

**Try 1** sent (English part): to the driver, the details check and "What happened with this
delivery?"; to the merchant, the details check alone; to the merchant, "The driver says they
called twice around 10 today and got no answer. What has the customer told you about being
available for those calls? Please also confirm the order details we sent you."; to the driver,
"Thanks for confirming. Did you go to the delivery address on this trip?"; to the driver,
"Thanks for clarifying. Can you still go to the address on this trip after 5pm today, when the
customer can take calls?"; report: "What happened: The calls around 10am may have gone
unanswered because the customer, per the merchant, cannot take calls before 5pm. Unknown:
whether the driver called the order number; the driver could clarify, so the cause is not fully
established. / … / Suggestion: Schedule a later delivery with a different driver whose route can
reach the area after 5pm, to fit the customer's stated call limit."

**Try 2** sent: to the driver, the details check and "What happened when you handled this
delivery?"; to the merchant, the details check and "Thanks. What has the customer told you about
what happened with the delivery?"; to the driver, "Thanks for explaining. Did you also go to the
delivery address that day?"; to the merchant, "Thanks, that helps. What has the customer told you
about when they can receive the order? Please also confirm the order details we sent you."; to
the merchant, "Thanks, that's helpful. What has the customer told you about when they can receive
the parcel?"; to the driver, "Thanks for letting me know. Can you still go to the address after
5pm today on this trip?"; report: "What happened: The driver says they called around 10am and
got no answer, and did not visit; the merchant says the customer could not take calls before
5pm, explaining the failed contact. Why the driver did not visit or call later is unknown; the
driver may know. / … / Suggestion: Check whether another driver can reach the address outside
the current driver's morning-only route."

**Reading.**
1. Try 2's two extra merchant questions asked when the customer can receive the parcel, through
   a new point (`new: the customer's receiving availability after 5pm`) and its follow-up. The
   old instructions said never to ask anyone for a preferred delivery time or which later day
   could work; the M158 rewrite turned that into "pass on any limit … and leave choosing a
   delivery day or time to the Branch Manager", which no longer says not to ask. A regression
   from the rewrite. The playbook also lists the customer's receiving limit as report-only, and
   the optional point A6 already covers it, yet a `new:` point was accepted.
2. All three tries asked the driver "did you go to the address?" while the customer's side was
   still pending; once it arrived it changed nothing. Within budget, but the same wasted
   question each time.
3. Try 1 sent the merchant the details check with no question, then asked separately.

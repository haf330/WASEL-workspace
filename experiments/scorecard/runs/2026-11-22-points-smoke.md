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

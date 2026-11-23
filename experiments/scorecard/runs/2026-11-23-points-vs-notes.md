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

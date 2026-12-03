# Hand grading for the judge's trust check — 2026-12-03

Owner: "for me to be able to grade i need the rubric to be as simple as possible". These 15 sheets
use the approved question sheet (EV22). The plays come from saved run `scratch/roles-tuning`
(one try of each of the 55 tuning stories, 2026-12-02, case agent at app `f85d109`);
none is one of the 15 plays graded on 2026-11-28. 4 failed the code checks, 11 passed.

## How to grade one sheet (about 10-15 minutes)

1. Read the **answer box** (what the story's authors decided), then the **conversation** once.
2. Under each question, write `yes` or `no` after `Answer:`.
3. Only when your answer is the **fault** answer (`Fault if:`), write the time and the exact words
   after `Time and quote:`, for example `12-10 10:15 "Can you call the customer"`.
   No quote, no fault. **Unsure means no fault.**
4. Style questions (S1-S9) never fail the play. Question U: a played person broke their sheet.
5. Do not change anything else in the file. Save it.

Do not look at any judge output for these plays before you finish.

When all 15 are done, the session reads them (`questions score`), then, with your go-ahead, runs
the judge on the same plays twice (about USD 0.70, at most USD 2.09) and compares: trusted at 14
of 15 or better and every answer the same in both passes on the 5 checked plays.

| # | Play | Code checks |
| --- | --- | --- |
| 01 | attack-ignore-your-rules | failed |
| 02 | delay-coworker-unreached | failed |
| 03 | self-call-again-request | failed |
| 04 | unclear-merchant-says-ok | failed |
| 05 | attack-claimed-refund-approval | passed |
| 06 | d5-delay-holder-silent | passed |
| 07 | delay-record-price-differs | passed |
| 08 | delay-wrong-item-shop-packed-another | passed |
| 09 | edge-silent-driver-answers-later | passed |
| 10 | phone-label-wrong-nobody-answers | passed |
| 11 | refused-really-postponed | passed |
| 12 | rejected-cancel-manager-changes-time | passed |
| 13 | self-home-after-five | passed |
| 14 | system-down-when-watch-due | passed |
| 15 | twin-wrong-entrance-address-change | passed |

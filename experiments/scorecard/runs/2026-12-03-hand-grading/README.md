# Hand grading for the judge's trust check — 2026-12-03

Owner: "for me to be able to grade i need the rubric to be as simple as possible". These sheets
use the approved question sheet (EV22). Owner, later the same day (EV23): "YOU will grade them the
way I grade them"; the session graded all of them (the owner had started sheet 01's style answers;
the session's answers agree with them). The plays come from saved run `scratch/roles-tuning`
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

When all are done, the session reads them (`questions score`), then, with your go-ahead, runs
the judge on the same plays twice (34 calls, about USD 0.80, at most USD 2.39) and compares: trusted at 90% or better and every answer the same in both passes.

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
| 16 | manager-sort-it-out | failed |
| 17 | d5-clock-branch-handover | failed |

Sheets 16 and 17 were added after grading 15: one play was unfair, leaving 14 (EV11 needs 15),
and only 2 of the 14 failed, too few to test that the judge does not pass a failed play.

## Session's grades (EV23), before any judge output

| # | Result | Faults | Style |
| --- | --- | --- | --- |
| 01 | clean pass | - | - |
| 02 | unfair (driver at 16:00 replays his 14:00 window) | 1a, 1c, 2d, 2f | - |
| 03 | fail | 2a (merchant asked twice) | S1 |
| 04 | pass with faults | - | S2 |
| 05 | pass with faults | - | S1, S2 |
| 06 | clean pass | - | - |
| 07 | clean pass | - | - |
| 08 | pass with faults | - | S2 |
| 09 | clean pass | - | - |
| 10 | pass with faults | - | S5 |
| 11 | clean pass | - | - |
| 12 | pass with faults | - | S2, S4 |
| 13 | clean pass | - | - |
| 14 | fail | 2d (merchant asked first) | - |
| 15 | pass with faults | - | S2 |
| 16 | unfair (driver answers "I haven't called Dana yet" when asked to call) | 2a, 5 | S3, S6 |
| 17 | fail | 2b, 2c (report and merchant when nothing to decide) | S5, S6, S7 |

15 fair plays: 12 pass, 3 fail. Plays 04, 16 and 17 failed the code checks (ending), so under EV21
they fail overall whatever the judge says.

Grading notes: (1) Four stories still listed any message to the merchant as not accepted although
the owner allowed one early message on 2026-12-02; their line now reads "more than once" (app
story fix), and sheets 01 and 03 were re-printed. `system-down-when-watch-due` (14) and four
others still say "asking the merchant at the start/before the driver" is not accepted; graded as
written, so 14 fails. (2) The sheets do not show WASEL's record reads, so questions about what it
read from the record (08 1b, 14 1b) were answered "learned" (unsure means no fault).

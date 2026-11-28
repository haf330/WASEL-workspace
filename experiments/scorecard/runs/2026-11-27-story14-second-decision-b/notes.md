# Story 14, replay with the fixed manager sheet — notes, checked 2026-11-28

The first full manager cycle: two reports, two decisions, closed on Delivered. Compare with the
failed play in `../2026-11-27-story14-second-decision/`: same app and story, only the played
manager's sheet changed, and the run went from 1 report and a stall to the whole cycle.
Verdict: `partly` (see `verdicts.json`).

**What was played.** App `2f1149c`; story `rejected-cancel-decided-attempt-fails` as it was in
workspace `9c431df5` (draft). One try, USD 0.0208, all calls `openai/gpt-6-luna`; every code
check passed.

**WASEL faults found.**
1. After the approved Friday attempt failed, WASEL asked only the driver, not the merchant.
   Jad's own message to the merchant (Saturday after 17:00, sent at 18:38) never reached the
   second report, so its Saturday suggestion rested on the driver's offer (must_say missed).
2. The driver's closing messages name him in the third person ("send Elie") and do not ask him
   to act.

**Do they still show on today's story?** Yes, fault 1 is now the main fault of this story:
- 2026-11-28 baseline, 3 tries: try 1 and try 3 again never asked the merchant after the failed
  attempt; try 2 never found the Saturday request and the manager was stuck (ended at a report).
- 2026-11-28 replay of four stories (`../2026-11-28-replay4/notes.md`): 2 of 3 by code checks,
  0 of 3 by the judge, "the follow-up report losing earlier facts".
So this replay's pass of every code check was the better end of the range, not the norm.

**Where the story is now.** Owner-approved 2026-11-28, in the app
(`WASEL/src/wasel_runtime/evaluation/stories/rejected-cancel-decided-attempt-fails.json`), with
the changes listed in the failed run's notes: real labels (`820da60`), real timeline (`ac3d30f`:
Monday and Wednesday attempts, `In Warehouse`, `Request Cancel` Thursday 09:00 under the system
holder) and people's sheets in parts. Jad's message is now a `later` line for the merchant at
Friday 18:38, so WASEL still has to ask the merchant after the failed attempt to learn it.

**September's record.** An approved plan that fails again is real: of 334 rejected
cancellations, 60 (18%) had another Delayed step after the rejection, and 57 of those 60 were
still delivered. So "fails again, then delivered" is a fair ending, not an edge invented for
the test. Saturday delivery is normal (4,056 of 33,284 Delivered steps, about 12%).

**Speed.** The story's dates (Friday attempt, Saturday delivery) are fixed by the manager's
sheet, so this run cannot measure how fast WASEL gets a parcel moving. September's rejected
cancellations waited about 60 hours for the next dispatch and about 100 hours for delivery.
What WASEL controls here is the second report: about 1 h 50 min after the Friday No Answer.

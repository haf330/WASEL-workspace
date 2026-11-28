# Story 14, first continued play (failed) — notes, checked 2026-11-28

Kept on purpose. This is the play that found the faults in the played manager's sheet, and the
replay in `../2026-11-27-story14-second-decision-b/` is the same story with only that sheet
fixed. The two together show what the fix changed. Verdict: `no` (see `verdicts.json`).

**What was played.** App `2f1149c`; story `rejected-cancel-decided-attempt-fails` as it was in
workspace `0c9834d4` (`experiments/scorecard/new_stories/`, draft). The manager sheet was fixed
in `9c431df5` right after this play. One try, USD 0.0126, all calls `openai/gpt-6-luna`.

**Why it failed: two kinds of fault.**
- *Played people (simulator), not WASEL.* The manager took the "no time" branch although the
  report gave "after 17:00", then never answered WASEL's reply, so the case waited with nothing
  due and the runner stopped after one report. The driver said he did not know his latest
  attempt although his sheet had both. The replay fixed the manager's sheet; the driver line was
  added in `9c431df5`.
- *WASEL.* It did not follow up the driver's answer that contradicted the record. The report
  said the cause was unknown although the merchant had given it (phone on silent at work; both
  attempts at about 11:00). After answering the manager it set no check, so a silent manager
  leaves the case waiting.

**Where the story is now.** Approved by the owner on 2026-11-28 ("Approve all five") and kept in
the app: `WASEL/src/wasel_runtime/evaluation/stories/rejected-cancel-decided-attempt-fails.json`.
Changed since this play, so this run cannot be replayed as it was:
- Real reason labels (app `820da60`): "No Answer" is now `No Answer لم يرد`.
- Real timeline (app `ac3d30f`): first attempt Monday instead of Tuesday (two days apart), the
  parcel booked back `In Warehouse` by the branch, and the `Request Cancel` the next morning at
  09:00 under the system holder, not the branch.
- People's sheets in parts (app `0dfec61`, `8ea5004`): `knows`, `later` and `when_asked`
  instead of one block of facts.

**Does the WASEL fault still show?** Not in the same form. In the 2026-11-28 baseline (3 tries)
no try stopped after the first report: the fixed manager always answers, so the missing check
after a manager task was not tested again and remains open. Try 2 did end at a report, but the
second one (WASEL never found Jad's Saturday request), which is the replay's fault, not this one.

**September's record (the export, 1–30 Sep 2026).** The story's shape is real but uncommon.
Counting a rejected cancellation as a `Request Cancel` with no later `Cancel Confirmed` or
`Canceled`: 334 orders; 98 had a No Answer delay before the request; only 4 had two or more No
Answer delays before it (all 4 delivered). The request's reason in rejected cases was most often
`لم يرد اكثر من مرة` (no answer several times, 118 of 334), not `No Answer لم يرد`, which the
story uses. Proposal for the owner (not changed): use that label on the story's `Request Cancel`.

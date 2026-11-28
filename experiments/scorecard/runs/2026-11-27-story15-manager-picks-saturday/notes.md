# Story 15, first play — notes, checked 2026-11-28

The manager chose a plan other than WASEL's suggestion (Saturday morning instead of a weekday
evening). Verdict: `partly` (see `verdicts.json`); every code check passed; closed on Delivered.

**What was played.** App `5ea7f65`; story `rejected-cancel-manager-picks-saturday` as added in
workspace `df30a5ba` (draft). One try, USD 0.0108, all calls `openai/gpt-6-luna`.

**Found.** After the decision WASEL was right: it recorded the manager's reply as a change and
told the merchant, driver and branch staff the manager's plan, never its own suggestion. Before
the decision it was weak: it never asked the driver what happened on the two attempts, and the
report left out the merchant's cause (Sara sleeps in the mornings with her phone off) and that
she still wants the order. The suggestion had no day, no driver window and did not lift the
cancel request.

**Does it still show on today's story?** Yes. 2026-11-28 baseline, 3 tries: try 1 sent a first
report with no times and ended at the report; try 2 passed the checks (judge: borderline, it
called the plan the branch's before staff confirmed); try 3 again left out the night shifts and
the weekend, reporting the cause from the driver only. Tries 2 and 3 carried out the Saturday
plan; the weak first report is the fault that repeats.

**Where the story is now.** Approved ("Approve both", owner, 2026-11-28; Moustafa "story 15
approve", 2026-11-27), in the app:
`WASEL/src/wasel_runtime/evaluation/stories/rejected-cancel-manager-picks-saturday.json`.
Changed since this play: real labels (`820da60`); real timeline (`ac3d30f`: attempts Monday
10:40 and Wednesday 11:00, parcel back `In Warehouse` at 17:00, `Request Cancel` Thursday 09:00
under the system holder); people's sheets in parts, with the driver's Saturday 10:15 handover as
a `later` line and the manager's two branches as `when_asked`.

**September's record.** Saturday rounds are real (4,056 Delivered steps on Saturdays, about 12%
of the month), so the manager's choice is realistic. Sunday is thin (1,234, about 4%): WASEL's
"Saturday or Sunday" window offers a day the company rarely delivers on. Moving the hour after a
No Answer showed no clear gain on average in September (56–62% delivered either way); the
story's evening suggestion rests on Sara's stated hours, not on that average. As in Story 14,
the rejected requests in September were mostly labelled `لم يرد اكثر من مرة`; proposal for the
owner (not changed): use that label on the story's `Request Cancel`.

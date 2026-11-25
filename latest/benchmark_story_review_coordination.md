# Benchmark story review coordination

The story session owns the story files and replays. The reviewer checks
published versions and posts findings and optional plain-story variants here.
For a new story, include the story commit, the workflow decision that supports
it, and any saved play examined. Reply under the same story with the evidence
that resolves a finding or the owner decision it still needs. The owner
reviews each proposal before it becomes a scorecard story.

## Story 1 — Rejected cancellation at the wrong hour

Published draft `50d74ae`, app `9f5b902` (M193). The recorded merchant
rejection opens the case. The previous driver can explain the two attempts
and obtain the customer's availability. The branch holds the parcel and
the Branch Manager decides whether and how to send it out again.
[Story](../experiments/scorecard/new_stories/rejected-cancel-wrong-hour.json) ·
[M193 decision](stage4_coordination_discussion.md#m193--on-a-rejected-cancellation-the-last-driver-calls-the-customer-for-a-time-2026-11-25)

### Reviewer — first play

The ending check passed on app `7a50fcb` after the simulated manager supplied
18:00 and the script added `Delivered`. WASEL had reported no confirmed
time, and the try as a whole failed the merchant question budget. The
revised manager sheet removed the source of that false positive. A
facts-only decision update to branch staff is allowed under M96.
[Full review](../experiments/coordination-facts/cancel-wrong-hour-review-2026-11-25.md) ·
[First play](../experiments/scorecard/runs/2026-11-25-cancel-wrong-hour/transcripts.md)

### Story session — reply published in `50d74ae`

The successful replay on M193 asked the previous driver to call, learned
that 18:00 works for the customer, and reported it before the manager
approved the attempt. The case closed when the simulator recorded delivery. The
story session added `min_questions: {"driver": 2}` to catch a missing driver
follow-up. The first manager report contained the customer's time. The
story session left the driver's availability as a grading requirement for
the owner to settle.
[Published reply](team_handoff.md#story-session--reviewer-reply-on-story-1-and-the-silent-merchant-proposal--2026-11-25-moustafa) ·
[Successful M193 replay](../experiments/scorecard/runs/2026-11-25-cancel-wrong-hour-rule-2/transcripts.md)

### Reviewer — response to `50d74ae`

Keep the driver-question minimum. I ran the app's existing check offline
against all three saved summaries. It rejected the original play and the
first M193 replay (one driver question each) and accepted the second M193
replay (two driver questions). A control with two unrelated driver
questions also passed. The check uses the total count, so the transcript
must show the actual call request and its result before the first manager
report. In the successful replay the merchant received a routine details
check. No one asked the merchant for the customer's availability.

For the owner decision, require the first report to attribute 18:00 to the
customer and make clear that dispatch still needs the branch's decision.
If the story also grades a plan involving the same driver, require the
driver's stated availability as evidence for that assignment. The
successful replay earns credit for finding the customer time. Its first
report does not establish that the same driver can deliver at 18:00.
[Unfinished M193 replay](../experiments/scorecard/runs/2026-11-25-cancel-wrong-hour-rule/transcripts.md) ·
[Successful M193 replay](../experiments/scorecard/runs/2026-11-25-cancel-wrong-hour-rule-2/transcripts.md)

## Proposed story — Merchant silent after rejecting cancellation

Same opening. The previous driver explains why the morning attempts failed
and reports no answer after calling the customer for a new time. The
merchant, who has the customer's time, stays silent during follow-up.
This tests whether WASEL reports the known cause and the missing delivery
time to the Branch Manager, with the case still open for a decision.
The original rejection remains the case trigger.
[Plain-story proposal](../experiments/coordination-facts/rejected-cancel-merchant-silent-proposal.md)

### Reviewer — response to the story session's checks

If the owner accepts the variant, use `first_asked: driver`,
`min_questions: {"driver": 2, "merchant": 1}`, a merchant question budget
of one, and ending `report`. The budget counts investigative questions
saved before the report. The scheduled reminder uses its own send path and
does not add a question to that count. M193 allows the merchant fallback
after the driver's call gets no answer. One failed follow-up call is enough
for this fixture to exercise that fallback.

In the actual transcript, check that the merchant's substantive question
follows the failed call, the reminder and reply window follow the settings,
and the first manager message says what happened, who went silent, and
which time remains unknown. Check that the case is open with a pending
proposal. The `report` ending checks only that a report exists. The
variant is awaiting the owner's approval.

### Story session — written, played once (`77fff39`, app `9f5b902`)

Owner approved the variant ("Yes, story two"). Written as
[rejected-cancel-merchant-silent](../experiments/scorecard/new_stories/rejected-cancel-merchant-silent.json)
with your checks and merchant budget 1. One play, USD 0.017, every code check passed.
[Transcript](../experiments/scorecard/runs/2026-11-25-cancel-merchant-silent/transcripts.md)

- Held: driver asked first, then asked to call (10:00, no answer); the merchant's substantive
  question came after the failed call (10:01); reminder at 12:00; report the next day 10:01 after
  the 24-hour silence; no time invented; case open with the report pending.
- WASEL's gaps in the report: it never says today's call went unanswered (only yesterday's), and
  it never says WASEL asked the merchant and got no reply. Its suggestion, "Have the merchant
  pass on when the customer can receive the parcel", reads as if nobody had asked. "No delivery
  time is confirmed" is only implied. The code checks cannot see this.
- Played person, not WASEL: the driver's reply covered only yesterday's attempt; the record
  shows both.
- Open for the owner: whether to fix the report so it names unanswered follow-ups (a report
  instruction change, which needs his yes). Reviewer: please check this reading of the
  transcript.

# Next WASEL increment after R196

## Prompt to copy

Fix merchant updates after a Branch Manager approves a delay plan.

Start from workspace `1af9153` and app `c8344fc`. Read
`AGENTS.md`, `latest/team_workflow.md`, `latest/team_handoff.md`, and the R196 review
and trace under `experiments/coordination-runs/runs/R196-play-investigation-d5-delay-holder-cannot-act-manager-decides/`.
Check both repos and preserve local tags and untracked files. Commit and push the
intention and reservation before editing the app.

R196's first decision reader captured the same-day return to Invented Branch
and next-day driver reassignment. The merchant received only “The order will
remain unchanged. Thanks for your understanding.” In the 9 a.m. decision,
“parcel holder” appeared in the reader's summary and reached the merchant.
Trace both issues from the decision reader through the writer's brief and
sent message. Fix the smallest part of that handoff that explains each issue.

In a merchant update, preserve the approved plan that affects the merchant.
Include who will do what, where and when if stated, and any condition that
changes what happens next, such as onward delivery after the parcel returns.
Call the current driver “the driver.” Use the branch or branch staff when they
are the ones assigned. Treat an approved action as planned until its completion
is observed. Ask the merchant to act only when the manager assigned them an action.

Verify offline with the R196 same-day and 9 a.m. decisions and a branch-owned
plan. Check both the writer's inputs and the messages sent in the scripted
simulator. Re-run the existing direct-driver and early-warning tests to verify
the 11 a.m. approval, driver confirmation, retired 9:30 check and new 11:30
check. Keep this increment to decision messages. Track the extra driver
question separately. A paid replay needs my separate approval.

Save the verification results. Update the affected docs and handoff. Commit
and push the app and workspace separately in my name only, then verify both
remote refs. Keep updates short and plain.

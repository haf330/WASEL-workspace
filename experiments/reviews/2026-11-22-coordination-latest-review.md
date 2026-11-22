# Code review: the coordination agent's latest changes — 2026-11-22 (Moustafa)

App `dfbf904` to `c8a751a` (`main`). This review covers haf330's commits since the points design
review: the playbook fixes (`dfbf904`, M159), the design shown on test runs (`7ef9cca`), the
memory writer rules (`b951428`), the 4th question per person and two raised story budgets
(`eb0f866`, `7373561`, M160), and asking when the customer can receive (`c8a751a`, M161).
Moustafa's own `176af6f` and `bfc1f60` are in the range but were reviewed when written.

It is a reading of the code plus small offline probes with scripted models, run on a clean copy
of `c8a751a` and deleted afterwards. No app change, no paid call. The affected test files pass
(114 of 114: points, playbook structure, instructions, investigation agent, test results).

**Verdict: 6 out of 10** (the points design review gave 7). The playbook work is good, and the
writer rules fix a real fault the live run found. But the two limit holes from the last review
are still there, and the new "I don't know" rule has the same root cause as the first hole: it
compares a real person's role with the stand-in name `parcel_holder`. Together they mean that,
when a branch holds the parcel, nothing stops the questions except the case's safety stop at 8.
The main measured weakness was asking the same person too often. Fix findings 1–3 before more
live points runs, or those runs will measure the holes and not the design.

## 1. A branch that holds the parcel can still be asked without limit (bug, confirmed, unchanged)

Example: a delay, the parcel is on a branch shelf. The agent asks the "parcel holder" six times.
All six go to the same branch staff contact, the count shows `branch_staff: 6`, and `ask` is
still offered. The per-person limit is now 4.

Why: as in the last review. Questions are saved under the real contact (`branch_staff`), but
the limit check (`_askable`), the follow-up guard and the "rounds used" backstop in
`_ask_with_points` look up the requested name (`parcel_holder`), whose count stays 0. The only
stop left is the case limit of 8. Questions that fall back to the Branch Manager are still not
counted at all (from reading the code; not probed).

Probe: six asks to `parcel_holder` in a branch-held delay → six questions to `branch_staff`,
`ask` offered after the sixth.

Fix (unchanged): resolve the requested role through `holder_target` before every limit check,
and count fallback questions to the manager as the holder's.

## 2. "One follow-up" is still counted across everyone, not per person (bug, confirmed, unchanged)

Example: the driver is asked why delivery failed (A2) and says "not sure". The merchant is then
asked A2 for the first time and says "no idea". A2 becomes "unavailable, still vague after a
follow-up". The driver's own follow-up is refused (`point_settled`). Each person was asked once.

Why: `points.fold` turns a vague point unavailable when `len(point.asked) > 1`, with questions
counted over all people. The guard, the docstring and the docs say one follow-up per point and
person. `b951428` did not touch this.

Fix (unchanged): keep each question with the person it went to, and count per person in `fold`.

## 3. A branch holder's "I don't know" is now thrown away (new bug, confirmed)

Example: a rejected cancellation while a branch holds the parcel (the
`d5-cancellation-branch-holder` story). Branch staff reply "I can't say whether it can go out
today". The writer marks A4 ("whether delivery on this trip is still possible") unavailable.
Code drops it: "the branch_staff is not among who could know A4". A4 stays open, so "enough to
act" stays false and `ask` stays offered. With finding 1, nothing but the case stop ends the
questions to that branch.

Why: the new rule in `points.screen` checks the sender's real role against the point's `who`
list. `who` uses the stand-in `parcel_holder`, which matches the driver's real role but not a
branch holder's (`branch_staff`). A4's `who` is `parcel_holder, merchant`; A3 and A6 are the same.
A Branch Manager who answers as the fallback is never in any `who` list, so their "I don't know"
is dropped too (from reading the code; not probed).

Probe: `screen` on an A4 "unavailable" update from `branch_staff`, who was asked A4 → dropped.

Fix: the same fix as finding 1. Turn `parcel_holder` into the real holder's role, through
`holder_target`, before comparing.

## 4. The agent is told 4 questions; the scorecard allows 2 (design concern, confirmed)

Example: on a rejected cancellation the decider sees `limit_per_person: 4` and reads "each person
gets at most 4 questions". The scorecard and the real-case checks
(`evaluation/limits.py`) allow 2 per person (1 to the merchant on a delay). A 3rd or 4th
question that code invites is a scorecard failure.

This is the owner's choice (M160, "to see whether the agent uses it"), so it is not a bug. But
the gap was 1 and is now 2, in the direction of the main measured weakness. Also, two story
budgets were raised today (driver 2 → 3) after runs failed them. Each has an owner approval and a
playbook reason, but raising the bar to meet the result makes it harder to see whether the agent
is improving.

Recommendation: report points runs with the question counts per person next to the 2-question
limit, so "used the 4th" and "within the scorecard" are both visible. Stop raising story budgets
until findings 1–3 are fixed and the rerun shows the counts again.

## 5. Point 3 of the last review is only half fixed (design question, confirmed)

`b951428` keeps an "unavailable" update only from someone in `who`. That stops a merchant's "I
don't know" from closing a driver-only point. Two gaps remain:
- **One person in `who` still closes the point for everyone.** The merchant is in A2's `who`. Their
  "I don't know" makes A2 unavailable, and asking the driver is refused (`point_settled`). The
  driver, the person most likely to know why delivery failed, is never asked.
- **A relay can settle the holder's own account.** `screen` checks only "vague" and "unavailable".
  A merchant's "the driver told me he called twice" settles A1 ("the parcel holder's own
  account"), and asking the driver for A1 is then refused. That works against "current holder
  first".

Probes: the merchant's "I don't know" on A2 → asking the driver refused; `screen` keeps a
merchant's "settled" on A1.

Question for the owner, still open from the last review: should a point become unavailable only
after every reachable person in `who` has said so or used their questions, and should a
"settled" quote count only from someone in `who` (or the first `who` for A1)? Recommendation:
yes to both.

## 6. Smaller points

- **The playbook's `also_from` is lost.** Test C1 ("what the customer says happened") lists the
  merchant, with `also_from: parcel_holder`. The points list reads only `who`, so C1's `who` is
  the merchant alone. A driver's "I don't know what the customer said" is dropped by finding 3's
  rule. Probe: C1's `who` is `("merchant",)`. Fix: add `also_from` to `who` in `points._tests`.
- **The "vague" rule looks at any earlier question, not the one being answered.** `screen`
  accepts "vague" when the sender was ever asked about that point in the case. A reply to a later,
  different question can still mark the earlier point vague. From reading; not probed. Minor.
- **M161 may be undone by the message writer.** The decider may now ask when the customer can
  receive, but `write_message.md` still says never to ask someone "to arrange, schedule or
  coordinate what the Branch Manager arranges". The writer may soften or drop such a question.
  Unproven; only a live run shows it.

## What is good

- `dfbf904`: test ids are unique per meaning (L1–L3, K4), every cause has `when_established`,
  and the delay view is built from data instead of a text replace of "then report". The new
  structure test (`test_playbook_structure.py`) guards this.
- `b951428`: dropped writer updates are traced (`point_update_dropped`) with a reason, so
  Insights can count them. The rule is general, not tuned to one story.
- `7ef9cca`: runs now say which design they played, which was needed to compare runs.
- `c8a751a`: limited to the points design; "notes" is unchanged and still pinned by its test.

## Not checked

Live behaviour and prompt quality (needs a paid run). The report writer's points view. The
Branch Manager fallback paths in findings 1 and 3 were read, not probed. Staff actions are out of
scope.

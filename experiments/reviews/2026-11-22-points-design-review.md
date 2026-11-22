# Code review: the points design (M156–M158) — 2026-11-22 (Moustafa)

App `970c2d9`. This review covers haf330's three offline commits: `3ff8392` (case points),
`e3fcb53` (tools) and `970c2d9` (instructions). It is a reading of the code plus three small
offline probes in `2026-11-22-points-design-probes.py`, run with scripted models. It makes no app
change and no paid call. The design's own tests pass on Windows (75 of 75 in the points, tools,
instructions and failure-catalogue files).

**Verdict: 7 out of 10.** The structure is good. Code owns the list of points, quotes are checked
against the reply, every action returns a result with a fixed code, and "notes" is untouched and
pinned. But the question limits, the main reason for the design, have holes. The measured main
weakness was asking the same person too often (10 of 13 failures). Points 1 and 2 let exactly
that through. Fix them before the first live points run, or that run will measure the holes and
not the design.

## 1. A branch that holds the parcel can be asked without limit (bug, confirmed)

Example: on a delay, the parcel sits at a branch. The decider asks `parcel_holder` four times.
Code sends all four to the same branch staff contact, and `ask` is still offered after the
fourth.

Why: `_ask` resolves `parcel_holder` to the real contact (`tools.holder_target`) and records the
question under that role (`open_asked.to = "branch_staff"`). The limits check the requested
role instead:
- `_askable` removes a person from `ask` when `used["parcel_holder"]` reaches 3. That count stays
  at 0, because every question was saved as `branch_staff`.
- The follow-up guard in `_ask_with_points` compares `point_asked.to` (`branch_staff`) with
  `ask.to` (`parcel_holder`). These never match, so "one follow-up per point and person" never
  triggers.
- When the branch has no staff contact, the question goes to the Branch Manager as the fallback.
  `_rounds` skips the Branch Manager, so those questions are not counted at all, not even toward
  the case limit of 8. (This part comes from reading the code; it was not probed.)

Probe `test_branch_holder_alias_is_never_limited`: asked to `branch_staff` ×4, used
`{"branch_staff": 4}`, `ask` still offered.

Suggested fix: compare resolved roles everywhere. Resolve the requested `to` through
`holder_target` in `_askable` and in the follow-up guard. Count fallback questions to the Branch
Manager as the holder's.

## 2. "One follow-up" is counted across everyone, not per person (bug, confirmed)

Example: the driver is asked why delivery failed (A2) and answers vaguely. The merchant is then
asked about A2 for the first time and also answers vaguely. A2 becomes "unavailable, still vague
after a follow-up". The driver's one allowed follow-up is then refused.

Why: `points.fold` marks a vague point unavailable when `len(point.asked) > 1`, with the questions
counted across all people. The guard and the module docstring say one follow-up per point **and
person**. If two people are asked the same point in one wake, the first vague reply makes it
unavailable while the other answer is still on its way.

Probe `test_a_second_persons_first_vague_reply_closes_the_point`: A2 is `unavailable` after one
question to each person; the follow-up to the driver is refused with `point_settled`.

Suggested fix: count follow-ups per person in `fold`. Keep the question ids together with the
person each one went to.

## 3. One person's "I don't know" closes a point others could answer (design question, confirmed)

Example: the merchant says "I don't know" about A2, which lists the driver, the merchant and
branch staff as people who could know. A2 becomes unavailable for the whole case. Asking the
driver is then refused, and once every core point is done, "enough to act" ends the questions.
The report can therefore go out without the driver ever being asked why delivery failed.

The writer prompt says to use `unavailable` when "the person says they do not know". A point's
state applies to the whole case, though, and code never checks whether the cited reply's sender
is listed in the point's `who`. That gap has a related, unprobed risk: a merchant's relay ("the
driver told me…") could settle A1, "the parcel holder's own account". Asking the driver for A1
would then be refused, which works against "current holder first".

Probe `test_one_persons_dont_know_closes_a_point_others_could_answer`: refused with
`point_settled`.

Question for the owner (AM decisions do not settle it). Should a point become unavailable only
after **every reachable person in `who`** has said they don't know or used up their questions?
Should a quote only settle a point when its sender is in `who`? Recommendation: yes to both. The
cost is a little more code in `fold` and `check_updates`.

## 4. Smaller points

- **Backstop marks the point for everyone.** The `rounds_used` branch of `_ask_with_points`
  records the point unavailable when one person runs out of questions, the same case-wide problem
  as point 3. Normal runs never reach it, because `_askable` already removes that person; only
  the monkeypatched test does.
- **Short quotes pass the word-for-word check trivially.** A quote of "ok" or "yes" is found in
  almost any reply, so the check proves little for them. Consider at least two words, or a check
  that the quote fits the point (code cannot check meaning).
- **The writer runs once per wake.** Replies that arrive during a wake reach the points only on
  the next wake. The decider still sees them in `messages`, so this is acceptable; note it in the
  docs.

## Not checked

Prompt quality and live behaviour (that needs a paid run). `_report_case` and the report
writer's points view were not read in depth. Playbook ids are haf330's own playbook review.

# Checklist judge calibration plan — 2026-11-28 (not run)

The judge (`WASEL/src/wasel_runtime/evaluation/judge.py`) grades one play per model call against
`latest/play_checklist.md`. It stays informational until it passes this check (EV11).

## Steps

1. **Pick about 15 plays** from the finished baseline (`WASEL/data/evaluation/2026-11-28-baseline`),
   about half with a real fault: at least one per story kind, both code-check passes and
   failures, and at least two plays where the code checks pass but a checklist F item likely
   applies (the kind the judge is for). Write the list here before grading.
2. **Hand-grade them** (the session, by the checklist, quotes for every mark) into
   `latest/judge_calibration/human_grades.md`, one block per play in the checklist's form:

   ```
   story / try: rejected-cancel-wrong-hour / try-2
   result: pass with faults
   fail: none
   score: S3 (12-03 10:01 to driver: "send the parcel out with the same driver")
   unfair: no
   ```

   Grade before seeing any judge output for those plays.
3. **Run the judge** on the same plays only (paid; owner's go-ahead and cost first, about
   USD 0.05 a play, so under USD 1):

   ```bash
   uv run python -m wasel_runtime.evaluation.judge grade data/evaluation/2026-11-28-baseline --stories <names> --live --output data/evaluation/2026-11-28-baseline/judge-calibration
   ```

   (`--stories` takes whole stories, so it grades all three tries of each; compare only the
   hand-graded ones, the extra plays cost a little more.)
4. **Compare** (free):

   ```bash
   uv run python -m wasel_runtime.evaluation.judge compare --human ../latest/judge_calibration/human_grades.md --judge data/evaluation/2026-11-28-baseline/judge-calibration/judge_grades.json
   ```

   Trusted when at least 15 plays are compared, agreement on pass or fail is at least 90%, and
   the judge passes at most one play the human failed. Plays the human called unfair are left
   out.
5. **If not trusted:** read each disagreement, change the judge's instructions
   (`judge_prompt.md`) only by general wording, never a rule from one play; never change the
   checklist without the owner. Then grade a **fresh** held-back set of 15, not the same plays.
6. **Record** the result in `latest/evaluation_framework_2026-11-25.md` (EV11) and the handoff.
   Only the owner decides whether the judge then counts toward the release gate.

## Limits

- One human grader (the session at the owner's request; EV11 named Moustafa). The judge and the
  session are both Claude models, so agreement may be higher than with a person; the owner
  should spot-check a few plays.
- Agreement is on pass or fail. Matching fail codes is shown, not required.

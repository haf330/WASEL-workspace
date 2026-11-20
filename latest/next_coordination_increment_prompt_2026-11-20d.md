# Next coordination increment — settle fix 2, then replay R197 and R198 live

Draft, 2026-11-20, after M149. Copy the prompt below into a new session.

Why this one: M149 fixed three faults found live in R197–R198, but checked them with scripted
models only. Fix 4 and part of fix 1 are prompt wording, so only real models can show they work.
Fix 2 is still open: in R197 the decision reader made the driver say yes to "pick it up from the
driver", in R198 it did not. One small owner decision plus one replay of each version closes the
loop. Note: the handoff's priority (M135) still says coordination is parked; this continues the
coordination work you chose to do.

```text
Settle fix 2 from the M148 live replay, then prepare and, after my approval, run one live
replay of R197 (version A) and one of R198 (version B) to check M149 and fix 2 with real models.

Start from the app and workspace `main` commits that record M149 (see the M149 entry in
`latest/team_handoff.md`). If either is not on GitHub yet, stop and tell me. Read `AGENTS.md`,
`latest/team_workflow.md`, `latest/team_handoff.md`, M147–M149 in
`latest/stage4_coordination_discussion.md`, the M149 verification in
`experiments/coordination-runs/offline/2026-11-20-M149-replay-fixes.md`, the run card
`experiments/coordination-play/decision_after_task_run_card.md`, and the R197 and R198 reviews
in `experiments/coordination-runs/runs/`. Check both repos and keep local tags, stashes and
untracked files.

Step 1, free, no model calls:
- Fix 2 decision. The manager wrote "Our branch staff will pick it up from the driver this
  afternoon and give it to another driver tomorrow morning." Should the person the parcel is
  collected from be asked "Will you do this?" Explain the choice in plain words with what each
  answer changes, give your recommendation, and ask me yes or no before any product edit. My
  current lean: no yes question, because the plan is the branch's, the update already tells the
  driver, and the M147 check asks him if the pickup does not show in the record. If I agree,
  change `read_decision.md` so being collected from is not acting (bringing or preparing the
  parcel still is), with any code guard that is reasonable, and record the decision as M150.
- Model inputs. R197 lost its model inputs because the plain play commands do not save them.
  Add an option to `experiments/coordination-play/play.py` that saves every model input in the
  play folder and copies it into the run record on `finish`, with a test. Do not use a scratch
  wrapper.
- Update the run card for this replay: same typed words as R197 and R198, the same fallback
  lines, and what now counts as correct: no second report after the task answer (fix 1); with
  fix 2 accepted, no yes question to the driver and a check from "tomorrow morning" in both
  versions; in B, no "Nobody has been asked to act" nudge (fix 3) and a new report whose "What
  happened" names the earlier decision in a few words (fix 4).
- Record the intention. Then ask me for approval with the calls per version, the rough cost
  (R197: 20 calls, USD 0.0103; R198: 25 calls, USD 0.0154) and what each version adds. Do not
  start a paid call before my "yes".

Step 2, after my yes: record the reservation, run A then B as R-numbered plays on fresh play
folders with `--change`, save the transcript, company-record changes, model inputs and final
case state, write each explanation with `run_records.py explain`, and run `run_records.py check`.

Review: grade meaning, use of evidence and decision authority; different sensible wording is
fine. For any failure, find the first wrong step and say whether the model got the right input
(code) or misread it (prompt). Do not fix product code in step 2: list each fix with its
evidence and ask me first. Quote every message the agent sends word for word. One play shows
behaviour, not reliability; say so if a result differs from R197 or R198 by chance.

Follow AGENTS.md for documents, README and dashboard. Keep entries short; do not copy a
paragraph into several files. Commit application changes first, then the workspace, both in my
name only with no co-author or "generated with" lines; push and check both remote refs. Fix 5
(asking unreachable branch staff) and the extra driver question at setup stay separate. After
each step, tell me in plain words what happened, why, and what's next.
```

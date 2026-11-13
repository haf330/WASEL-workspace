# Frozen question-choice set

Proposal 4 of [the question-judgment research](../../research_question_judgment_2026-11-13.md).
Twelve decision points from saved open plays R116–R130. Each one asks the decider for its next
action after one reply. This tests question choice directly, without full plays.

**Status:** the labels are APPROVED. The owner decided a cause-first policy (2026-11-13):
while the cause is disputed or unexplained, handling questions such as trip feasibility or
receiving limits are unacceptable unless the answer tests the cause. The owner approved the full
set, including P12, on 2026-11-13. Nothing has been scored and no model has been called.

- `points.json` holds, for each point, the conversation (the agent's actual earlier questions and
  the people's actual words) and the approved labels: acceptable and unacceptable actions.
- `build.py OUTPUT` replays each point through the current open runtime with scripted models and
  saves the exact decide inputs to `OUTPUT/inputs.json`. It makes no provider calls. Use an ignored
  `scratch/` path. Rebuild after any runtime change, because the input layout follows the runtime.

Limits of the frozen inputs:

- Earlier agent steps are scripted. Their notes ("Nothing known yet."), thinking, question `about`
  text and ledger readings are placeholders, not what the real model wrote.
- Clock offsets are not reproduced.
- Three points are adapted: P03 (shortened openers), P12 (an added merchant question and two joined
  merchant replies), and P02 (one scripted driver reply consistent with the R130 sheet).

Scoring is manual against the approved labels. Grade each sampled action as acceptable,
unacceptable, or other, and record the reason. Running the inputs needs separate owner
authorization of the number of calls.

Runs so far: R131 (before the answer-effect step) and R132 (after). Both carry the runner's
fixed label `question-set-baseline`; R132 is not a baseline.

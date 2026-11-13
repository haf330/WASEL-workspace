# Draft: answer-effect step for the open decider — 2026-11-13

**Status:** APPLIED 2026-11-13 after owner approval (one combined run, line 11 deleted).
Measured as R132 against R131: the totals were unchanged (6 acceptable, 2 other, 4 unacceptable),
and the agent still reported at 0 of 12 points. P08 improved and P10 regressed. Likely flaw: the
`report` change category is true of almost any answer, so it does not force stopping. See
`experiments/coordination-runs/runs/R132-question-set-baseline/grades.json`.

Source: proposal 1 of the [question-judgment research](../research_question_judgment_2026-11-13.md),
targeting the R131 result. The agent asked at all 12 points and reported at none, and its
free-text `why` justified every question. The approach follows Uncertainty of Thoughts and the
Value of Information work: before asking, the model imagines the likely answers and checks
whether any of them would change what happens next.

## What changes

### 1. Schema (`open/open_design.py`, `Ask`)

Replace the free-text `why` with two or three likely answers, each saying what it would change.

```python
class LikelyAnswer(Record):
    answer: str = Field(max_length=160)          # a reply this person could realistically give
    changes: Literal["cause", "report", "manager_decision", "nothing"]
    how: str = Field(max_length=200)             # what exactly would be different


class Ask(Record):
    to: Literal["merchant", "parcel_holder"]
    holder_step: int | None = None
    kind: Literal["question", "request"]
    about: str = Field(max_length=160)
    question: str = Field(max_length=400)
    answers: tuple[LikelyAnswer, ...] = Field(min_length=2, max_length=3)   # replaces `why`
```

The fixed `changes` categories make "nothing" a visible option. Under the current schema, the
model can always write a plausible reason.

**No code gate.** Code does not refuse an ask whose answers all say "nothing". This respects
the earlier restoration that removed added gates. A gate stays an option if the prompt change
alone fails. Then it would be a separate decision.

### 2. Prompt (`open/prompts/decide.md`)

| Line | Now | Proposed |
|---|---|---|
| 5 | "Understand what prevented delivery and what would make a next step workable." | "First understand what prevented delivery. Then find the limits that affect the next step." |
| 11 | "Ask the responsible person what handling they propose when that could inform the next step." | *Delete.* Add: "A handling proposal someone volunteers is information for the manager. Do not ask for one." |
| 33 (end) | — | Add: "While the cause is disputed or unexplained, ask about the cause, not about this trip, receiving limits or handling, unless the answer tests the cause." |
| 75 | "For a question, explain the concrete effect of the missing answer in `why`." | "Before you `ask`, list in `answers` two or three replies the person could realistically give, and what each would change: the cause, the report, or the manager's decision. If every likely reply would leave all three as they are, do not ask: report, or wait for a pending reply that could change them." |
| 85 | "Give `why` for any `ask`: name what different answers would change in the explanation or next step." | "Give `answers` for any `ask`." |

**Line 11 is a revision of an accepted item.** The handling-proposal sentence came from the
owner-authorized instruction increment of 2026-11-13 (`instruction_increment_2026-11-13.md:17`).
The owner's cause-first decision and the approved P12 label conflict with it. Deleting it
supersedes that part of the increment and needs the owner's explicit approval.

No examples are added from R130 or the question-set cases, to avoid teaching to the test.

### 3. Dependent code

- `experiments/coordination-play/play.py:455` shows `[why: …]` in traces. Change it to list each
  answer as `answer → changes: how`.
- In the test fixture `open/test_open.py:58`, `ask()` sends `"why": "Because."`. Change it to two
  scripted answers.
- Rebuild the question-set inputs, because the layout follows the runtime. Points and labels stay
  unchanged.

## How it would be measured

Re-run the same 12 approved points, one decide call each (about $0.02), and grade by hand
against the same labels. Compare with R131.

- **Success:** it reports at P02, P06 and P12 (R131: reported at none) and keeps the six points
  that were acceptable.
- **Must not happen:** reporting at P07, P08 or P09, where reachable facts are still missing.
  Fixing over-asking by stopping too early would be no improvement.
- **Not expected to fix:** P08/P09 asking about the call before asking why the driver cannot go.
  That is a separate prioritization gap.

## Risks

- **The model may tick "cause" for every answer.** Turpin et al. show that stated reasons can be
  rationalizations. The answer list makes this easier to see in traces, but it does not prevent it.
- **Cause first may delay useful limits.** Once the cause is known, the report still needs the
  limits. The line 5 wording keeps them, in second place.
- **Longer output** per ask, so slightly higher cost.
- **Several changes at once.** Schema, line 5, line 11 and line 33 change together. If results
  move, we cannot tell which part caused it. The alternative is two runs: answers plus line 75
  first, then lines 5, 11 and 33. That costs one more run (about $0.02).

Judgment: **6/10** chance of a clear improvement on the set. It targets the observed failure
directly and cheaply, but stated-reason fields are a known weak control.

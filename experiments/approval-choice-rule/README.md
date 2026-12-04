# Approval choice rule: evidence from real reports (2026-12-04)

How well does the case agent's word rule tell a one-plan report from a choice between plans?
It was measured on every case-agent report saved from real-model plays. No model calls and no
app changes.

## The rule

When the case agent reports a plan, the manager's reply is saved through `record_decision`.
Before it is saved, `check_decision_reply` in app
`src/wasel_core/coordination/case_agent/approval.py` refuses a bare reply ("yes", "go ahead",
"sort it out") with `decision_unclear` when the report's decision line looks like a choice.
The aim is that a "yes" to "Friday or Saturday?" never approves a day the manager did not pick.

"Looks like a choice" is decided by words. `CHOICE` matches which, choose, pick, select, or,
and Arabic أي, اختر, اختار, أو, او. It first removes `YES_NO_PAIR` ("yes or no", "or not",
"approve or decline/reject"). App `45871cc` (2026-12-04) also removes `OPEN_ALTERNATIVE`
("or give/tell/send/suggest... another/other/different/else/instead..."). That commit followed
play B, where "Approve the return, or give another instruction." made the check refuse the
manager's "approved" three times (see `latest/workspace_intentions.md`).

Two code facts limit what the rule can see:
- It reads only the decision line, after "Your decision: ". It never reads the suggested-step
  text.
- The case agent writes the decision line freely (`ReportPlan.decision_needed`, max 400
  characters).

## Method

`extract_reports.py` collects every distinct report with the case agent's shape ("Suggested
next step: ...", then "Your decision: ...") from saved scorecard results, hand-grading
transcripts and course traces. This format exists only in the case agent's code, from app
`9554ab9` (2026-11-29). The baseline agents' folders are skipped. One fixed decision line
from the manager-first baseline is excluded in scoring.

`score_rules.py` scores each version of the rule on the distinct decision lines. Every
decision line and its plan were read by hand to judge whether a bare "yes" is a clear approval.

```bash
# from the workspace root; scratch/ holds the local saved runs
python -I experiments/approval-choice-rule/extract_reports.py experiments/approval-choice-rule/reports.json \
  scratch/base-a scratch/base-a2 scratch/base-b scratch/base-a-tuning scratch/base-a-tuning2 \
  scratch/base-a-tuning3 scratch/evaluation-2 scratch/fresh-check-a scratch/fresh-check-a2 \
  scratch/reviewer-evidence scratch/split-replay-d5 scratch/split-replay2-d5 \
  experiments/scorecard/runs experiments/course-traces
python -I experiments/approval-choice-rule/score_rules.py experiments/approval-choice-rule/reports.json
```

`reports.json` is the extracted sample (simulated stories, fictional people), kept so the
scores can be rerun without `scratch/`.

## Evidence

The extractor found 54 distinct reports in 121 files saved from 2026-11-30 to 2026-12-03. One
is the baseline's, which leaves 53 case-agent reports with 52 distinct decision lines. Play B's
line, taken from the workspace record, makes 53.

- Reports that offer a choice between plans: **0 of 53** decision lines.
- Plan texts with a choice: **0 of 53** (the four plans containing "or" use it for a condition
  or a detail).

| Rule version | Wrong refusals of a clear "yes" | Real choices caught |
| --- | --- | --- |
| Before `45871cc` | 10 of 53 | 0 |
| `45871cc` (live on main) | 7 of 53 | 0 |
| Narrowed `OPEN_ALTERNATIVE` (tried, dropped) | 9 of 53 | 0 |
| Strong words only (which/choose/pick/select, Arabic equivalents; no "or") | 0 of 53 | 0 |

The seven lines still refused with `45871cc` fall into three kinds:

- **An opt-out after the plan:**
  - "Approve this attempt and lift the cancel request, or decline."
  - "…or decline this plan."
  - "…or say what should happen to the parcel instead."
  - "…or advise another disposition."
- **"Approve or change":** "Please approve or change this plan…" (2 lines).
- **"Or" inside the plan's own wording:** "…pending a workable customer contact or delivery
  time."

The narrowed version restricted `OPEN_ALTERNATIVE` to "or give/send/tell (me) another / a
different instruction". It was written to make "Deliver Friday, or send it to another branch
instead?" a choice again. It passed 119 affected tests, and the new test failed against
`45871cc`. On the real sample it re-refused two lines that `45871cc` accepts ("…or give
another direction" and "…or tell me the parcel should instead be cancelled and refunded"),
and it caught no real choice. It was dropped and never committed.

## Conclusions

- In the recorded plays, the "or" rule has produced only wrong refusals: no true catches.
  The case agent's reports offer one plan, which matches its instructions ("the move itself";
  "what you need them to decide, in one line").
- Adding one pattern per wording does not converge. Each version fixes the wording it was
  written for and leaves others (7 of 53 still refused with `45871cc`).
- The safety the rule gives cannot be shown from this data, because no report offered a
  choice. Its known cost is real: play B's correct "approved" was refused three times, and
  the case stalled while the plan stayed pending.
- The rule does not cover choices written in the plan text, which a structured approach could.

## Limitations

- The sample is small: 53 distinct decision lines, from simulated stories at several app
  revisions between 2026-11-29 and 2026-12-04. It includes no hosted conversations except
  play B, and no Arabic reports.
- "Wrong refusal" counts decision lines where a bare reply would be refused. How often
  managers actually answer with a bare reply was not measured. Play B is the only recorded
  refusal.
- Absence of choices in 53 reports does not show the AI never offers one. With 0 of 53, a
  rate of up to about 6% is still plausible (rule of three).
- Hand labels come from one reader.
- The local demo databases (`data/`) were not scanned. A first scan was stopped as too slow.

## A possible alternative

Record the number of options as data instead of inferring it from words:

1. `report_plan` declares whether the report offers one plan or several. The guard reads that
   field.
2. Keep a backstop on strong choice words only. It refused 0 of 53 here and still catches
   "Which day…?". A bare "yes" is then refused when the field says several or the backstop
   matches.

Trade-offs:
- The field is set by the same model that writes the question. If it marks one plan while
  writing a choice, the guard would accept the "yes". The only comparable AI-set flag on
  record, `merchant_return`, was correct in 2 of 2 course traces, which is too few to judge.
- Changing the tool can change what the model writes, so this needs real-model plays before
  release, beyond unit tests.

A stricter variant has the code, not the model, write the decision line from the declared
options (one plan: a fixed approve-or-change line; several: numbered options that need a
numbered answer). The field could then never disagree with the text. The cost is losing
model-written decision lines, and a fixed template is needed for each language.

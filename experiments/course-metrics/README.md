# C9 measures from saved tuning runs

The course deck "C9 – Evaluating and Monitoring AI Agents" names reliability measures (slide 18)
and output-quality and memory measures (slides 15, 17) that the report did not give. These are
counted from saved case-agent plays of **tuning stories only**, with no model calls. Per-step
grading (the deck's Level 2) is left out by owner decision (2026-12-02).

- `count_metrics.py <run folder> [results file]`: reads each play's step log
  (`application.sqlite3`) and spans (`spans.sqlite3`) and the run's results file.
- `run-fa80d29f-3-tries.md`: 55 stories x 3 tries, app `d62b6ed`, with the owner's 16 tries
  marked not counted (`rescored_results.json`). Used for the measures that need repeats.
- `run-fc5f94e1-1-try.md`: the latest tuning run, 55 x 1, app `e576f56`.

Play folders are in ignored `scratch/` (`case-agent-tuning-16-fixes-x3`,
`case-agent-tuning-17-table-fixes`). Held-out (evaluation 2) plays were not read.

## Main numbers

| C9 measure | 3-try run `fa80d29f` | Latest run `fc5f94e1` |
| --- | --- | --- |
| Success rate (counted tries) | 130/149 (87%) | 47/55 (85%) |
| pass@3: story passes at least once | 50/55 (91%) | – |
| pass^3: story passes every try | 43/55 (78%) | – |
| Success variance: stories with mixed results | 7/55 (13%) | – |
| Retry rate: model calls needing a second provider try | 21/7,588 (0.28%) | 1/2,674 (0.04%) |
| Recovery after a refused action | 343/524 (65%) | 156/192 (81%) |
| Recovery after a company outage | 6/6 | 2/2 |
| Timeout rate: wakes that hit the 12-step limit | 4/1,481 wakes (4 of 165 plays) | 1/524 (1 of 55) |
| Escalation rate: cases handed to staff | 29/165 (18%) | 7/55 (13%) |
| Facts refused because the quote is not in the person's messages | 15/959 (2%) | 9/343 (3%) |
| Drafts the second reader rejected | 412/1,497 (28%) | 124/515 (24%) |
| ... of which "not supported by the case file" | 139 findings | 48 |
| ... of which "asks again what was already answered" | 109 findings | 37 |
| Facts corrected later | 12 of 941 | 7 of 333 |

## How to read them

- **Recovery** counts refusals the agent should fix (a bad time, a missing quote, a rejected
  draft, a refused wait) and checks whether the same tool then went through in the same wake.
  Refusals that tell it to stop (message pace, nothing new for the manager, plan already decided)
  are left out, since not retrying is right there (69 and 26 such refusals). A rejected draft
  that was dropped rather than rewritten counts as not recovered, though dropping it can be right.
- **Escalation** counts every hand-off to staff. No tuning story expects one, but some are
  reasonable (the manager will not decide, nobody knows where the parcel is). Only one in each run
  was forced by code ("three refusals in a row"); the rest were the agent's choice.
- **Groundedness and memory** come from two checks before anything is sent: code refuses a fact
  whose quote is not in the person's own messages, and a second model (the reader) rejects drafts
  with unsupported claims or repeated questions. These are the problems caught, not the ones that
  got through. The reader is a model and wrong in places (`case_agent_tuning_run_2.md` read many
  of its early findings as false), so its findings show where the agent drifts, not a verified
  error rate.
- **Retry** is the provider's own retries; provider failures were rare in both runs.
- One try per story cannot give pass@k or variance; the 3-try run is the one to cite for those.
  Its app (`d62b6ed`) is earlier than the frozen agent, and 16 of 165 tries were marked not
  counted after the results were seen (played people off their sheets).

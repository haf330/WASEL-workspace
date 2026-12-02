# C9 measures for tuning run `fc5f94e1` (app `e576f56`, 55 stories x 1 try)

Plays: 55 (55 stories x up to 1 tries). Results file: `results.json`.

## Reliability (C9 slide 18)

| Measure | Value | How counted |
| --- | --- | --- |
| Success rate | 47/55 (85%) counted tries (55 played) | scorer's pass on counted tries |
| Retry rate (model calls) | 1/2674 (0.037%) | case-agent and reader calls needing a second provider try |
| Recovery after a refused action | 156/192 (81%) refusals to fix | the same tool carried out later in the same wake (the agent fixed what was refused) |
| Stop refusals (no retry expected) | 26 | close_without_outcome, manager_nothing_new, pace_daily, pace_unanswered, plan_decided |
| Plays with a refusal that still passed | 33/40 (82%) | |
| Recovery after a company outage | 2/2 (100%) outages | read failures followed by `company_back` |
| Timeout rate (wake hit 12 steps) | 1/524 (0.19%) wakes; 1/55 (2%) plays | `wake_finished` steps |
| Escalation rate (handed to staff) | 7/55 (13%) plays | of which forced by code: 1 |

## Groundedness and memory (C9 slides 15, 17)

| Measure | Value | How counted |
| --- | --- | --- |
| Facts refused: quote not in the person's messages | 9/343 (3%) `record_fact` calls | code check, exact quote |
| Decisions refused: not the manager's words or unclear | 3/46 (7%) `record_decision` calls | code check |
| Messages the second reader rejected | 124/515 (24%) drafts checked | a model check before sending |
| ... claim not supported by the case file | 48 findings | groundedness |
| ... asks again what was already answered | 37 findings | memory: missed recall |
| ... does not fit the moment | 23 findings | stale or wrong context |
| ... promise nobody agreed | 24 findings | faithfulness |
| ... safety, or follows an instruction in a message | 9, 4 findings | safety |
| Facts corrected later (`fact_replaced`) | 7 of 333 facts | memory consistency |

Refusal codes: reader_rejected 124, bad_time 24, screened 17, wait_refused 12, plan_decided 10, quote_not_found 9, pace_daily 7, manager_nothing_new 5, pace_unanswered 4, decision_unclear 2, plan_needed 2, manager_channel 1, not_their_message 1.

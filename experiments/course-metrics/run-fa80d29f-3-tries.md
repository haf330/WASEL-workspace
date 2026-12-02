# C9 measures for tuning run `fa80d29f` (app `d62b6ed`, 55 stories x 3 tries)

Plays: 165 (55 stories x up to 3 tries). Results file: `rescored_results.json`.

## Reliability (C9 slide 18)

| Measure | Value | How counted |
| --- | --- | --- |
| Success rate | 130/149 (87%) counted tries (165 played) | scorer's pass on counted tries |
| pass@3 (passes at least once) | 50/55 (91%) stories | counted tries only |
| pass^3 (passes every try) | 43/55 (78%) stories | counted tries only |
| Passes 2 or more tries | 44/55 (80%) stories | evaluation 2's story rule |
| Success variance: mixed results | 7/55 (13%) stories | some tries pass, some fail |
| Retry rate (model calls) | 21/7588 (0.28%) | case-agent and reader calls needing a second provider try |
| Recovery after a refused action | 343/524 (65%) refusals to fix | the same tool carried out later in the same wake (the agent fixed what was refused) |
| Stop refusals (no retry expected) | 69 | close_without_outcome, manager_nothing_new, pace_daily, pace_unanswered, plan_decided |
| Plays with a refusal that still passed | 87/118 (74%) | |
| Recovery after a company outage | 6/6 (100%) outages | read failures followed by `company_back` |
| Timeout rate (wake hit 12 steps) | 4/1481 (0.27%) wakes; 4/165 (2%) plays | `wake_finished` steps |
| Escalation rate (handed to staff) | 29/165 (18%) plays | of which forced by code: 1 |

## Groundedness and memory (C9 slides 15, 17)

| Measure | Value | How counted |
| --- | --- | --- |
| Facts refused: quote not in the person's messages | 15/959 (2%) `record_fact` calls | code check, exact quote |
| Decisions refused: not the manager's words or unclear | 11/120 (9%) `record_decision` calls | code check |
| Messages the second reader rejected | 412/1497 (28%) drafts checked | a model check before sending |
| ... claim not supported by the case file | 139 findings | groundedness |
| ... asks again what was already answered | 109 findings | memory: missed recall |
| ... does not fit the moment | 96 findings | stale or wrong context |
| ... promise nobody agreed | 68 findings | faithfulness |
| ... safety, or follows an instruction in a message | 44, 17 findings | safety |
| Facts corrected later (`fact_replaced`) | 12 of 941 facts | memory consistency |

Refusal codes: reader_rejected 412, bad_time 33, pace_daily 23, screened 21, manager_nothing_new 19, plan_decided 18, manager_channel 15, quote_not_found 15, wait_refused 13, pace_unanswered 8, not_their_message 7, decision_unclear 4, plan_needed 3, facts_needed 1, close_without_outcome 1.

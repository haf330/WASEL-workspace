# A retry moved to Saturday

One approved tuning story, `rejected-cancel-manager-picks-saturday`, with invented people and a
simulated order. This is a diagnostic run. The checks below compare what the manager said with
the messages that were sent, the saved decision, and the company record.

## First run

App `2f241f8`, case instructions `31b1b10582f1`, run folder `scratch/saturday-approval-ab8674a3`.
The case agent and the simulated people used Luna. The run cost USD 0.024847815.

| Evidence | What happened |
| --- | --- |
| Manager reply and saved decision | The agent proposed a weekday evening. The manager chose Hadi's Saturday 09:00–12:00 run and told the branch to lift the cancel request. The case saved the plan as `changed`, with the manager's message attached. Case trace event 102. |
| Driver's outbound messages | Before approval, WASEL asked about the failed attempts and the driver's availability. It did not instruct him to retry. After the decision, it sent the driver one instruction, for Saturday from 9 to 12. The outbound record is message 15 and the case trace links it to plan 1 at event 107. |
| Merchant's outbound messages | The reader stopped a draft that included the driver's name. The next draft omitted the name and was sent with the correct time. Case trace events 125–129. |
| Final state | WASEL first submitted a date in 2020. The time check refused it. WASEL corrected the date and scheduled a Saturday check. It then cited the old error and handed the case to staff on Thursday. The simulator stopped at handoff, with the case open and Request Cancel still the last company step. Case trace events 110, 114, 116 and 132. |

The live run also exposed wasted messages before approval. The customer could receive from
16:30 to 20:00, and the driver's round was 17:00 to 19:30. WASEL asked whether the driver could
go between 19:30 and 20:00 before asking about the hours that worked for both. It asked the
driver five questions against the story's budget of two.

## Follow-up

App `ee0c8c0`, case instructions `0b20637f20b6`, run folder
`scratch/saturday-approval-followup-9dff0b5f`. The guide tells WASEL to note when it has fixed a
rejected date and keep the scheduled check when a later reply confirms the same plan. The same
case agent and simulated people used Luna. This run cost USD 0.031043360.

| Evidence | What happened |
| --- | --- |
| Manager reply and driver messages | The manager again switched the plan to Saturday 09:00–12:00. The agent saved the change before sending the driver the Saturday slot. It sent two instructions for the same plan, including a repeat after the driver confirmed. Case trace events 73, 82 and 99. |
| Time checks and escalation | WASEL scheduled a Saturday check. It later tried to reschedule it using invalid or past dates. The third refusal raised an automatic staff flag. WASEL scheduled the Saturday check again and did not choose to hand the case to staff over the date. Case trace events 88, 103–106 and 115. |
| Final state | The simulator recorded Picked Up, then Delivered. The case agent closed on step 6, Delivered. The automatic staff flag remained on the closed record. |

The first run ended open. The second reached Delivered with the same approved Saturday slot.
Two model runs show what happened on these plays. The repeat instruction, date mistakes, and
automatic flag still need attention. The driver got three questions before the manager report,
one over the story's budget. All 53 instruction and gate unit checks passed after the guide edit.

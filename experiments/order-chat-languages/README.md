# Merchant order conversations

The 24 invented scripts cover nine Lebanese Arabic, nine Arabizi and six English
orders. Each turn lists the exact merchant lines in one burst, the expected action
and any new or corrected fields. Later turns inherit earlier fields. Currency is
USD throughout. Arabic and Arabizi merchants should receive Arabic replies under
the application's existing wording policy.

The experiment opens an order through the service front door, sends every line in
order, flushes each marked burst, and runs the submission worker. Each case gets
its own synthetic company and database. Geography is disabled. This exercises
burst grouping and successive merchant turns, but does not measure the wall-clock
wait or interrupt in-flight proposals. A scripted endpoint supplies proposals and
audits offline. The live endpoint receives only the normal application request.

Run with the application's Python environment from the workspace root:

```powershell
$env:PYTHONUTF8='1'
WASEL/.venv/Scripts/python.exe experiments/order-chat-languages/run.py offline
WASEL/.venv/Scripts/python.exe experiments/order-chat-languages/run.py baseline
WASEL/.venv/Scripts/python.exe experiments/order-chat-languages/read_results.py scratch/order-chat-languages/baseline
```

For the follow-up use `run.py rerun` followed by the selected case IDs. Baseline
and rerun share one paid-call database. Run one process at a time. Existing live
case folders prevent accidental repeats. The offline command uses a fresh folder.
The default cumulative cap is USD 0.10. For this follow-up the owner approved
`--total-limit 0.15` after the baseline cost USD 0.071155935.
The 2026-11-23 claims replay uses `run.py claims` followed by case IDs; the completion
replay uses `run.py completion`, and the currency and address replay `run.py currency`. Both keep their own ledger, `paid-calls-claims.db`, with
`--total-limit` as its cap. From that phase
(and offline) an Arabizi reply may be English or Arabic, but one language per order
(OC4); earlier phases checked Arabizi against Arabic only.
From 2026-11-23 (OC8) both scripts treat an Arabic comma and an ASCII comma in an
address as the same.
Raw replies, routes and confirmation counts are in each case's transcript.
SQLite retains the actual confirmed order and the saved draft of open orders.

The only hard failure is a wrong confirmation. The runner checks the confirmation
archive against the expected approval turn, the preceding summary and the expected
fields. Other deviations count individually. Review language, meaning and wording
from the transcript. A delayed summary can prevent a later approval from applying:
count the original missing summary once. Never confirm an unseen summary.

# Offline WASEL load test

Run from the workspace root with the application's Python environment. On Linux, use
`WASEL/.venv/bin/python`. On Windows, use `WASEL/.venv/Scripts/python.exe` and make sure
Python can load `Asia/Beirut` from `tzdata` or an existing `PYTHONTZPATH` directory.

```powershell
WASEL/.venv/Scripts/python.exe -B experiments/service-load/run.py --revision 8f9f0d3 --merchants 2 --turn-workers 1 --delay 0.3
WASEL/.venv/Scripts/python.exe -B experiments/service-load/run.py --revision 8f9f0d3
WASEL/.venv/Scripts/python.exe -B experiments/service-load/run.py --revision 009ea93
```

Each run exports the selected Git commit, starts its service on a private loopback port,
and uses fresh SQLite databases, invented merchants and scripted models. The default
workload sends details for 12 merchants with 8 intake workers requested. One merchant
sends two closely spaced messages. The first intake proposal makes a saved coordination
wake due for a separate website order. All merchants approve once their summaries arrive.
The baseline has one intake worker and does not accept the M139 worker settings.

Each run writes `report.md`, `result.json` and `service.log` under
`scratch/service-load/`. First-reply time starts at the first detail message. Backlog
clear time includes both details and approvals and ends when receipts, jobs, the wake,
and queued messages have been accounted for. A missing, duplicate, or misdirected
expected reply or shipment fails the run. Worker and queue counts are sampled from
`/health` when available. Timings describe this scripted workload on this machine.

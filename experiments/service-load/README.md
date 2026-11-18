# Offline WASEL load tests

Run from the workspace root with the application's Python environment. On Linux, use
`WASEL/.venv/bin/python`. On Windows, use `WASEL/.venv/Scripts/python.exe` and make sure
Python can load `Asia/Beirut` from `tzdata` or an existing `PYTHONTZPATH` directory.

## M139 saturation and abrupt restart

```powershell
WASEL/.venv/Scripts/python.exe -B experiments/service-load/saturation.py --revision 009ea93
```

The suite runs a 1-intake/1-coordination restart fixture with 3 merchants and 3 wakes
first. It then runs a restart and an uninterrupted control at the application's default
8 intake and 4 coordination workers with 12 merchants and 8 wakes each. Use
`--profile small`, `--profile restart`, or `--profile control` to run one profile.

The runner opens invented orders over local HTTP, collects their summaries, and sends an
approval burst. The first scripted approval schedules due wakes on separate, already
opened simulator cases. The scripted models pause in both pools while the runner checks
that both pools are at capacity and that their pending counts exceed capacity. Before
killing the service child, it saves the model signals, the accepted approval IDs, and the
due coordination markers read from SQLite. It confirms the queues survived the kill,
starts a fresh process with the same databases, and replays every other approval ID.
The control releases the scripted models at the same checkpoint.

Each suite writes a `report.md` in a new ignored `scratch/service-load/saturation-*/`
directory, with per-profile `checkpoint.json`, `result.json`, `service.log`, and
SQLite files. Pending counts include in-progress work. First reply runs from the first
detail POST to the first order summary. Restart-to-drain includes fresh process startup,
replay, and the wait for both queues and shipment jobs. The runner exits nonzero on
failed checks, including missing or duplicate side effects, wrong recipients, excess
workers, and reported lock failures. The restart verdict requires a fresh process and
all recovery checks to pass. Every model, company operation and channel send is scripted
or simulated. The child exposes HTTP on loopback only.

## Revision comparison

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

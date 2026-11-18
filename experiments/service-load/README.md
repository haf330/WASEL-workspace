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

## Live coordination load test (SV64)

```sh
WASEL/.venv/bin/python experiments/service-load/live.py --profile dry   # scripted models, free
WASEL/.venv/bin/python experiments/service-load/live.py --profile live  # PAID, owner go-ahead
```

Real service on the simulator with invented merchants and drivers (one each per case; shared
branch staff and Branch Manager). Cases alternate between a No Answer delay and a rejected
cancellation and open in three phases (live: 7 in 20 minutes, 15 in 20 minutes with 5 order
chats, then 8 in one minute). Scripted people answer what each message asks after 30–120 s,
quoting it. Company events are only recorded (`run_now: false`), so the service's own loop
handles them. The report gives reply waits, first-contact times, model calls, retries and
rate-limit lines, worker and queue peaks from `/health`, cost and cache reuse, and checks. The
dry profile only proves the wiring: its scripted agent asks once and waits, and its scripted
order model repeats "Noted.", so cases do not end and the repeat check fails there. Plan:
`latest/live_load_test_plan_2026-11-18.md`.

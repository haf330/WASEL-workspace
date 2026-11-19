# Offline WASEL load tests

Run from the workspace root with the application's Python environment. On Linux, use
`WASEL/.venv/bin/python`. On Windows, use `WASEL/.venv/Scripts/python.exe` and make sure
Python can load `Asia/Beirut` from `tzdata` or an existing `PYTHONTZPATH` directory.
For example, if `tzdata` is installed in the Windows host Python, point the venv at it
with `$env:PYTHONTZPATH = (python -c 'import tzdata, pathlib; print(pathlib.Path(tzdata.__file__).parent / "zoneinfo")')`.

## M139 reply-triggered coordination cap (SV64)

```powershell
WASEL/.venv/Scripts/python.exe -B experiments/service-load/reply_cap.py
```

The runner archives app `HEAD` by default and runs both the uninterrupted control and
fresh-process restart on loopback. Four scripted cases hold the coordination workers
while three distinct drivers reply, a fifth scheduled wake becomes due, and two order
chats complete. The runner measures real case-agent entry and exit separately from
`/health`. At the restart checkpoint it saves the accepted reply ID and SQLite
attribution and wake, then kills the child, reopens its existing databases, replays the
same event ID and reconciles deliveries, shipments and deadlines.

Pass `--app 86717ef --mode control` to verify the old app fails with a peak of seven.
Use `--mode restart` to run only the restart, or `--working-tree` to test local app
changes. The runner saves its manifest, checkpoints, per-case trace, HTTP observations
and SQLite databases under ignored `scratch/service-load/reply-cap-*/`. All
dependencies are scripted or simulated. See [the measured results](results.md).

## Coordination reply latency

```powershell
WASEL/.venv/Scripts/python.exe -B experiments/service-load/reply_latency.py --baseline c8b88fd
```

The default candidate is app `HEAD`. The runner compares two pairs in opposite revision
order at 8/4. Each revision gets an idle-pool profile and a mixed profile with four held
scheduled cases, excess wakes and two merchant chats. The report matches the inbound event
to its attributed case, wake ID and actual channel reference. It counts company reads and
model calls before the expected send. The fixtures add 600 ms per order-details read and
120 ms per model call in the measured spans. Raw spans, SQLite files, samples and summary
stay in ignored `scratch/service-load/reply-latency-*/`.

Use `--baseline-only` to diagnose the pinned baseline alone, `--candidate SHA` to pin the
comparison, or `--working-tree` to compare local edits. See [the latency results](reply_latency.md).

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

Before the first inbound event, `expected.json` fixes the event payloads and IDs,
recipients, shipment fields, and wake IDs and case/order pairs. The SQLite checkpoint
confirms that no WASEL shipment exists before or immediately after the kill, and that
all queued approvals and due wakes survive the stop. The service resumes with the
original settings and databases. Pass `--profile restart --turn-workers N` or
`--profile restart --coordination-workers N` to drill one changed setting.

Each suite writes a `report.md` in a new ignored `scratch/service-load/saturation-*/`
directory, with per-profile `checkpoint.json`, `result.json`, `service.log`, and
SQLite files. Pending counts include in-progress work. First reply runs from the first
detail POST to the first order summary. Restart-to-drain includes fresh process startup,
replay, and the wait for both queues and shipment jobs. The runner exits nonzero on
failed checks, including missing or duplicate side effects, wrong recipients, excess
workers, and reported lock failures. The restart verdict requires a fresh process and
all recovery checks to pass. Every model, company operation and channel send is scripted
or simulated. The child exposes HTTP on loopback only.

`check.py` reads the manifest, driver observations, and the two SQLite databases after
shutdown. Run it independently by passing a trial directory that contains
`expected.json` and `result.json`. It checks the durable inbound IDs and senders, exact
reply counts and recipients, shipment data and receipt numbers, resolved wake markers
and replies, remaining due work, worker bounds and reported lock failures. The default
restart also backs up the databases into `restart/missing-receipt/`, deletes one
receipt there, and requires the same checker to flag it. Running `check.py` against
that copy returns exit status 1.

## M139 sustained arrival sweep and worker comparison

```powershell
WASEL/.venv/Scripts/python.exe -B experiments/service-load/sustained.py sweep 40 50 60 80 120 160 200
```

Each trial starts a fresh child with new SQLite databases. The driver starts distinct
merchant conversations at evenly spaced times. It sends details after opening the
order menu and approves only after receiving that merchant's summary. Independently,
one pre-seeded coordination case becomes due per three scheduled orders, across
warm-up and measurement. Model delays default to 0.6 s per intake model call and
0.6 s on the first decision handling each due wake. There is no crash gate or release
signal in these runs.

The trial measures three consecutive 12 s windows after a 12 s warm-up. Throughput
counts saved receipts within the windows. Latencies use the orders and wakes scheduled
in the windows, including their completions during drain. Summary wait starts at
the first details POST, approval-to-receipt starts at the approval POST, and wake
delivery time starts at the saved due time. The 95th percentile uses nearest rank.
The benchmark splits wake latency at the first saved `wake_started` trace for
each deadline so waiting can be compared with time spent handling the wake.
Intake pending people includes active work. Wake queue analyses use only due pending
markers since the health total also includes pre-scheduled future wakes.

The sweep stops at the first rate with a rising queue. A queue qualifies when its
median rises between each pair of windows and grows by at least two items overall.
A run keeps up when neither queue qualifies, receipts reach 95% of scheduled starts
over the windows and wake deliveries are at most one behind wakes due. The driver is
flagged if its 95th-percentile start lag reaches one arrival interval. Rates outside
these conditions stay unresolved. Use the per-window send, acceptance, and completion
counts to inspect whether an arrival target was actually offered.

Reproduce the measured comparison with one command.

```powershell
WASEL/.venv/Scripts/python.exe -B experiments/service-load/sustained.py compare --rate 60 --coordination-workers 6
```

The comparison runs three pairs by default in order A/B, B/A, A/B. Pass
`compare --rate RPM --turn-workers N` or `compare --rate RPM --coordination-workers N`
to vary one limit from 8/4. Both settings use the same schedule, workload and delays.
The root `suite.json` indexes the runs and includes machine and window statistics.
Per-run artifacts include the manifest, launch records, actual POST and delivery
times, worker samples, settings, the checker result and SQLite ledgers.

See [M139 results](results.md) for the measured capacity, comparison and recovery evidence.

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

## Scripted answers (M145, 2026-11-19)

Each scripted person gives the one fact that best matches the message (whole-word keywords), says
it once per case and then only refers back to it; call times come from the test clock's start
hour. `test_answers.py` checks this offline.

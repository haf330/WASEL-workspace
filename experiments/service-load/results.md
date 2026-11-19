# M139 load and recovery on the Windows test machine

## SV64 reply-triggered worker cap

The starting app was `86717efdcc53b880713c75922df109c73ecf9ea0`, a descendant of the
reviewed `b6215c1`. The workspace started at `be149d27f013012fce17050c7f92dae43dd69210`
and published reservation `f10934c` before the offline work. The app fix incorporates
the intervening upstream simulation-banner commit `1c37eef`.

The channel POST saves the event ID and text in the front-door burst inbox, then returns
`held`. The burst worker routes under the person's lock. The coordinator saves one
person-thread message, applies the existing attribution rules, attaches its exact words
to the case, cancels that person's silence deadlines and records a due wake marker.
The front door releases the person lock before dispatch. On the starting app,
`run_wakes` ran a one-case batch inline on the burst worker, outside the coordination
executor. The scheduled driver used the executor for groups of due cases. Both tallied
the same real cases in `/health`, so the limit could read 7 of 4.

The fix always dispatches the service's reply and deadline batches through the existing
coordination executor. The running service turns over the intake slot after storage and
submission. The due marker now records the replying role, so the existing deadline sweep
can resume the attributed wake with the same role after restart.

| App run at 8 intake / 4 coordination | Peak actual case execution | Peak `/health` coordination | Intake active at checkpoint |
| --- | ---: | ---: | ---: |
| `86717ef` control, regression failed | 7 | 7 | 3 |
| `48b2efa` control | 4 | 4 | 0 |
| `48b2efa` fresh-process restart | 4 | 4 | 0 |

Four scheduled cases entered and waited at a scripted gate. Three replies to distinct
open cases were accepted and a fifth scheduled wake became due, while two unrelated
merchant chats reached their matched shipment receipts. On the fixed app, all four excess
cases waited before the gate released or the process stopped. Both fixed runs reconciled
22 outbound messages to 11 recipients, three attributed replies, two unique WASEL shipments
and eight resolved due wakes, with zero reported lock failures.

### Fresh-process restart checkpoint

On app `48b2efa`, the parent saved `checkpoint.json` at
`2026-11-19T12:07:41.719448+02:00` before killing PID `31696`. Event `reply-cap-1`
had returned `held`. Both the inbound event ID and the text “The customer was away.”
were durable, attributed to case `3dc92020-e2ab-4d3d-af1c-f288b1541584` from
`whatsapp:synthetic:load-driver-006`. Wake `04d86dd1-0498-461b-8f8c-0804d1d0ca1a`
was due at `2026-11-19T12:07:34.904453+02:00`, still pending with note
`reply_from_parcel_holder` and no resolution time. Four scheduled cases were held
inside the agent, eight due wakes were pending including the four active ones,
zero intake workers or bursts remained, both shipments and receipts were saved,
and no follow-up had been sent.

The kill left attribution, wake markers and shipment rows intact. PID `10432`
opened the same two SQLite files without reseeding. Replaying `reply-cap-1`
returned `duplicate`. The saved wake ran once on the fresh child and sent one
follow-up to that driver. Both original shipments remained unique, with no
unresolved due wake or reported lock failure.

Raw evidence is under ignored `scratch/service-load/reply-cap-9gugc2ur/control/`
for the baseline and `scratch/service-load/reply-cap-8h7z_cqc/` for the fixed
control and restart. Reproduce both fixed runs from the workspace root with
`WASEL/.venv/Scripts/python.exe -B experiments/service-load/reply_cap.py --app 48b2efa`.
Use the [runner prerequisites](README.md) for the local Python and time zone data.

## Earlier sustained-load measurements

**50 orders/min kept up at 8/4. Due coordination wakes were the first queue to grow,
at 60 orders/min. Raising coordination from four to six workers moved median
throughput from 51.7 to 56.7 orders/min at the same load, an inconclusive difference
given the run-to-run spread.**

App `009ea93b36328941394142230daf268411809de5`. Windows 11, AMD Ryzen 7 4700U
(8 logical CPUs), Python 3.12.10 and SQLite 3.49.1. The single service process used
loopback HTTP, separate SQLite files per run and the scripted workload documented in
[the runner README](README.md). All model and integration calls were local fixtures.

## Default 8/4 capacity

At 60 orders/min, the service saved 32 receipts against 36 scheduled starts and
delivered 10 wakes while 12 became due. The table counts receipts and wakes
delivered in the measurement windows, including work carried over from warm-up.
All work reconciled after drain.

| Scheduled orders/min | Starts scheduled / sent / accepted | Completed orders | Completed orders/min | Wakes due / delivered | Median intake pending by window | Median due wakes by window |
| ---: | ---: | ---: | ---: | ---: | --- | --- |
| 40 | 24 / 24 / 24 | 24 | 40.0 | 8 / 8 | 4, 4, 4 | 1, 2, 1 |
| 50 | 30 / 30 / 30 | 30 | 50.0 | 10 / 9 | 6, 6, 6 | 4, 4, 4 |
| 60 | 36 / 36 / 36 | 32 | 53.3 | 12 / 10 | 7, 7, 7 | 4, 5, 6 |
| 80 | 48 / 48 / 48 | 28 | 46.7 | 16 / 9 | 9, 13, 18 | 5, 7, 9 |

The coarse sweep tested 40 and 80/min before the 50 and 60/min refinement.
At 50/min, end-of-window counts of due wakes without a delivery were 3, 3 and 4.
At 60/min, the due-wake peak reached 8 and all four coordination slots were active
in 36 of 44 samples in the last window. The intake pool hit 8 in 11 of 133 samples
over the full measurement and its pending peak was 9. End-of-window starts awaiting
receipts rose from 10 to 11 to 12. The driver's p95 scheduled-to-send lag was 0.28 s
against a 1.00 s interarrival interval, and all 36 starts were sent and accepted.
SQLite's `wake_started` trace gives a median due-to-start wait of 5.78 s at 50/min,
9.63 s at 60/min and 25.74 s at 80/min (10, 12 and 16 wakes respectively). At
60/min, median start-to-delivery was 3.98 s. The growing wait before a wake started
and the full coordination pool motivated testing six coordination workers. Each
trial used a 12 s warm-up and three 12 s measurement windows.

Sweep evidence is under ignored `scratch/service-load/sweep-r7xd_v6e/` and
`scratch/service-load/sweep-20ozqsrr/`. The first 40/min attempt in
`sweep-q_st_cjo/` preserved a failed checker result. The checker initially treated
the app's resolved case-opening markers as extra fixture wakes. The retry identifies
fixture wakes by their saved note and still checks for any unresolved due deadline.

## Worker comparison at 60 orders/min

Order within pairs was 8/4 then 8/6, 8/6 then 8/4, and 8/4 then 8/6. Each run had
36 scheduled merchant arrivals and 12 due wakes in the measurement windows.
Each latency entry gives the run's median and p95 in seconds, using 36 summary
and approval samples and 12 wake samples. The nearest-rank wake p95 is the largest
of its 12 observations.

| Run | Workers | Orders/min | Summary median / p95 (s) | Approval to receipt median / p95 (s) | Due wake to delivery median / p95 (s) |
| ---: | --- | ---: | ---: | ---: | ---: |
| 1 | 8/4 | 51.7 | 2.91 / 3.56 | 5.24 / 8.11 | 9.60 / 13.96 |
| 2 | 8/6 | 58.3 | 2.91 / 3.62 | 4.88 / 5.56 | 9.39 / 14.95 |
| 3 | 8/6 | 56.7 | 3.09 / 3.45 | 4.60 / 5.59 | 9.27 / 15.23 |
| 4 | 8/4 | 53.3 | 3.15 / 3.98 | 6.29 / 8.12 | 9.62 / 14.96 |
| 5 | 8/4 | 40.0 | 4.41 / 5.97 | 15.10 / 18.87 | 19.96 / 31.94 |
| 6 | 8/6 | 33.3 | 7.20 / 11.27 | 17.31 / 21.60 | 23.62 / 33.08 |

| Metric | 8/4 median across runs (min–max) | 8/6 median across runs (min–max) |
| --- | ---: | ---: |
| Completed orders/min | 51.7 (40.0–53.3) | 56.7 (33.3–58.3) |
| Merchant summary wait, median (s) | 3.15 (2.91–4.41) | 3.09 (2.91–7.20) |
| Merchant summary wait, p95 (s) | 3.98 (3.56–5.97) | 3.62 (3.45–11.27) |
| Approval to receipt, median (s) | 6.29 (5.24–15.10) | 4.88 (4.60–17.31) |
| Approval to receipt, p95 (s) | 8.12 (8.11–18.87) | 5.59 (5.56–21.60) |
| Due wake to delivery, median (s) | 9.62 (9.60–19.96) | 9.39 (9.27–23.62) |
| Due wake to delivery, p95 (s) | 14.96 (13.96–31.94) | 15.23 (14.95–33.08) |
| First details POST to first summary (s) | 2.65 (2.55–2.76) | 3.30 (2.74–4.05) |

Queue peaks count pending intake people and due pending wakes including active work.
Growth is the last window's median minus the first window's median.

| Run | Starts scheduled / sent / accepted | Receipts | Wakes due / delivered | Worker samples | Intake / wake peak | Intake / wake growth |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 36 / 36 / 36 | 31 | 12 / 11 | 144 | 9 / 6 | +1 / +1 |
| 2 | 36 / 36 / 36 | 35 | 12 / 9 | 145 | 9 / 6 | +0.5 / +2 |
| 3 | 36 / 36 / 35 | 34 | 12 / 12 | 147 | 8 / 6 | 0 / +2 |
| 4 | 36 / 36 / 36 | 32 | 12 / 11 | 127 | 9 / 7 | 0 / +1 |
| 5 | 36 / 36 / 36 | 24 | 12 / 8 | 104 | 12 / 9 | 0 / +2 |
| 6 | 36 / 36 / 34 | 20 | 12 / 9 | 65 | 17 / 12 | +5 / +4.5 |

The paired changes in orders/min were +6.7, +3.3 and −6.7. The two faster 8/6
runs also had shorter approval-to-receipt waits, while both still had rising wake
queues. Only the slowest 8/6 run exercised all six coordination slots, and both
queues grew in that run. The latency and throughput ranges overlap. There was
no consistent queue trade-off or repeatable performance gain at 60/min.
Scheduled-to-send p95 ranged from 0.22 to 0.67 s across the six runs. Each run's
36 scheduled starts matched 36 actual menu POSTs during measurement. Five
acceptances carried past the end, and two came in from warm-up. All six runs
passed the checker after drain, with 48 matching shipments and receipts and
16 resolved wakes per run.

Evidence is under ignored `scratch/service-load/compare-2g24nt6m/`, including
the suite index and the wake stage timings extracted from saved SQLite traces.

## Original fixture reproduction

The unchanged runner exported from workspace `04b882c` ran first on the same pinned app.
Both pools were full in the same sample with additional waiting work in every profile.
No active count exceeded its limit.

| Profile | Intake active / pending | Coordination active / pending | First detail to first reply (s) | Fresh process to drain (s) |
| --- | ---: | ---: | ---: | ---: |
| 1/1 restart | 1 / 3 | 1 / 3 | 2.537 | 10.922 |
| 8/4 restart | 8 / 12 | 4 / 8 | 2.667 | 14.812 |
| 8/4 uninterrupted control | 8 / 12 | 4 / 8 | 2.581 | — |

Original reproduction evidence is under ignored `scratch/service-load/saturation-p8ol8_q4/`.

## Independent restart verification

The extended runner saved the expected IDs, recipients, shipment inputs and wake IDs
before sending the first inbound event. At the kill checkpoint, both model fixtures
had signalled from the service child. SQLite had every approval still queued and
every fixture wake due and pending. The approval model was paused before returning
its decision, and the coordination model was paused before sending its follow-up.
The shipment job table was empty. The simulator held zero WASEL shipments both
immediately before and immediately after the kill. The seeded portal orders already
existed.

| Profile | Intake active / pending | Coordination active / pending | Child PID → fresh PID | First detail to first reply (s) | Restart to drain (s) |
| --- | ---: | ---: | --- | ---: | ---: |
| 1/1 restart | 1 / 3 | 1 / 3 | 4156 → 26356 | 2.381 | 18.438 |
| 8/4 restart | 8 / 12 | 4 / 8 | 23848 → 27044 | 3.512 | 23.890 |
| 8/4 uninterrupted control | 8 / 12 | 4 / 8 | 27344 | 3.006 | — |
| 8/6 restart | 8 / 12 | 6 / 8 | 26776 → 24792 | 3.049 | 17.047 |

Fresh children reopened the same files without reseeding. Both 12-order restarts
ignored six replayed approval IDs. Each passed the independent SQLite checker
with 37 original inbound events, 64 saved replies, 12 matching shipments and
receipts, and eight resolved fixture wakes. Both queues drained and all sampled
active counts stayed within their limits, with zero reported lock failures.
The clean checker CLI returned 0 on both restarts. It returned 1 on each
disposable copy after the deletion of receipt sequence 39 for
`whatsapp:load-shop-003-sender`. The clean databases retained the receipt.

Evidence is under ignored `scratch/service-load/saturation-lq68rftm/` for the
small, default restart and control, and `scratch/service-load/saturation-ljdms9q2/`
for 8/6. Those directories include the kill checkpoints, PIDs, timelines and
standalone checker outcomes.

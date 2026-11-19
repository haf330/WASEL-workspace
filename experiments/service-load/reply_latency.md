# Coordination reply latency at 8/4

Starting application `c8b88fd8352828b1b46fa2a223fa5867f2aa4188`, workspace
`1d1a40db2fff7085ea3996859b595267c9f62ce9`, and published reservation `23623f9`.

The historical [SV64 report](../../latest/live_load_test_plan_2026-11-18.md) measured
25 s median and 90 s p95 to the next message in the case with the old worker bypass.
Its raw run directory was unavailable in this checkout. The saved
[R172 and R173 traces](../coordination-runs/log.md) each show seven `decide` calls and
three `read_confirmation` calls. The two report-writing calls took 30.49 s and 27.52 s,
respectively. These traces describe one scenario per run. They do not establish that any
of those model calls can be removed while preserving current behavior.

The first offline baseline, `scratch/service-load/reply-latency-7jeehqbq/`, observed one
company details read per targeted reply during attribution, then another inside each
wake. A plain reply from a person with one open case, no pending clarification, and no
reply-to, tap or released-message references has no competing name anchor to resolve.
The app now skips the attribution lookup on that path while using the same guards for
unlisted orders and ungrounded numbered references. The wake still reads current
company details, and signalled or multi-case replies still load their anchors.

The runner joins the durable event ID through attribution and the saved wake to the
expected recipient and exact channel delivery reference. Burst timing begins at the
saved inbox timestamp. Queue time starts at the end of attribution and ends when the
wake enters execution. Company timing includes reads inside attribution and wake
execution, so it overlaps the other reported intervals. The fixture adds 600 ms per
scoped order-details read and 120 ms per scripted model call. Results characterize
this fixture, with zero live provider calls.

## Comparison runs

The first comparison used the candidate working tree, later committed as `12a6c14`,
while focused tests were running. Across six samples per profile and revision, light
attribution p95 fell from 1.291 s to 0.232 s. The light delivery p50 fell from
4.449 s to 4.051 s, but its p95 rose from 5.075 s to 5.303 s, so the end-to-end
latency check failed. Mixed delivery p95 rose from 15.014 s to 15.850 s.
All 24 replies completed at the intended recipient and all cases were open,
waiting and unflagged. Raw evidence is in `scratch/service-load/reply-latency-1o398zyh/`.

The first pinned rerun exposed two invocations of one wake marker and one actual send.
The timing checker now joins the channel reference to the specific invocation that sent it.
The interrupted run is preserved in `scratch/service-load/reply-latency-a7v2zncl/`.

The completed pinned comparison ran both archived revisions in opposite order across
two pairs after the test suite stopped. Each reply profile has six observations per
revision. Merchant rows have four. These are nearest-rank percentiles, so p95 is the
maximum at both sample sizes.

| Interval | Baseline p50 / p95 (s) | Candidate p50 / p95 (s) |
| --- | ---: | ---: |
| Light reply to expected delivery | 4.372 / 4.649 | 3.687 / 4.251 |
| Light attribution | 0.845 / 0.886 | 0.163 / 0.365 |
| Mixed reply to expected delivery | 14.218 / 16.722 | 13.286 / 14.066 |
| Mixed attribution | 0.892 / 1.056 | 0.213 / 0.307 |
| Mixed merchant details to summary | 1.686 / 2.232 | 1.398 / 1.469 |
| Mixed merchant approval to receipt | 2.137 / 2.748 | 2.570 / 3.079 |

Across both profiles the candidate removed all 12 attribution details reads, retained
12 wake details reads, and took two model calls per reply before delivery. All cases
reconciled. The pinned run passed the reply and summary comparisons. Its receipt p95
rose 331 ms and missed the runner's 250 ms local jitter allowance. The slowest receipt
included slower approval handling and a longer interval outside the recorded turn.
With four receipts per revision, these mixed results do not establish receipt latency
parity. Raw evidence is in `scratch/service-load/reply-latency-331u3007/`.

## Larger receipt-guard validation on the published app

Published app base `e697f2605b9a5e0bac5d0ad217b496b5569f187f` includes M140 and
M142. The candidate `5e9b5f6b1739851cfa07a42bdb5d1d2c91edd65b` has that commit
as its only parent. Git range-diff confirms that the cherry-pick carries the same
patch as the preserved original `12a6c14b6498813f1860fc8d92e1737cd37fd956`.
Workspace start `422ed22d19cd6fec0e3c13bceedebc23566a50b2`.
Published reservation `7ce289872cd54f0596abfed160eef4d44ed331d4`.

### Single-wave fixture check

Five alternating pairs ran with eight merchants per arm and all eight approvals
submitted in one concurrent wave. Each fresh service used isolated SQLite,
scripted providers and 8 intake / 4 coordination workers. All 80 receipts were
matched. Six arms failed the pressure check because reply-wake order-details
reads began after the last receipt, even though reply attribution and the scheduled
wakes overlapped the approvals. The planned comparison therefore failed fixture
validation. Its partial runner aggregate, which included 8 baseline and 24 candidate
receipts with qualifying overlap, measured a +268 ms p95 difference. Reconstruction
from all 80 receipts gives a −835 ms p95 difference. Both aggregates are diagnostic.

| Pair | Order | Baseline receipt p50 / p95 (s) | Candidate receipt p50 / p95 (s) | Δ p95 (ms) | Overlapping reply-wake reads, baseline / candidate |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | Baseline first | 6.945 / 9.400 | 6.141 / 9.190 | −210 | 2 / 3 |
| 2 | Candidate first | 7.032 / 11.587 | 8.127 / 10.478 | −1,108 | 0 / 0 |
| 3 | Baseline first | 8.300 / 14.705 | 9.655 / 13.509 | −1,196 | 0 / 0 |
| 4 | Candidate first | 7.040 / 9.983 | 6.992 / 11.389 | +1,406 | 0 / 1 |
| 5 | Baseline first | 5.766 / 8.216 | 6.305 / 9.426 | +1,210 | 0 / 1 |
| All measured | | 7.040 / 12.362 | 7.750 / 11.526 | −835 | |

Single-wave merchant summary p50 / p95 was 2.461 / 2.808 s for the baseline
and 2.062 / 3.648 s for the candidate. Raw databases, logs, the original runner,
and recovered row-level measurements are in `scratch/service-load/receipt-guard-ygd3nalw/`.
The original assertions and incomplete aggregate are in `summary.json`.
`all-measured-receipts.json` preserves all measured comparisons and overlap counts.

### Two-wave receipt guard on `e697f26`

Each arm starts a fresh service process and new SQLite files with the same eight
invented merchant chats, three plain driver replies, five scheduled wakes and
scripted models at 8 intake / 4 coordination. Four due cases fill the pool before
merchant details are sent. The driver replies arrive just before the first four
approvals. The first scripted approval adds the fifth due wake and releases the
pool. The remaining four approvals start when the first driver reply wake enters
case execution. Scoped company details reads have the same 600 ms delay in both
arms. Scripted coordination model calls add 120 ms and the order model adds 50 ms.
The runner verifies timing-window overlap from spans and uses the same release
rules in both arms. Zero live provider calls.

Each merchant approval is joined by the durable inbound approval ID, the draft ID
observed when that approval enqueues the job, the saved submission reference,
and the simulator's shipment number. The receipt must carry that exact number
for the same merchant and match the local channel's stored recipient, text,
timestamp and delivery reference. Reply matching uses the attribution's saved
wake ID and joins the precise invocation that sent the expected message.

Receipt time runs from the local client's approval POST start to the exact local
channel delivery timestamp. Burst wait includes ingress, burst hold and delay
before the turn starts. Approval processing is the front-door turn. Completion
is the remaining time from that turn's end through shipment and receipt. The
background worker may begin before the approval turn returns. The diagnostic
queue time runs from enqueue return to worker entry, so its boundaries differ
from completion. The runner also records job entry to shipment creation,
creation itself, and shipment creation to receipt. Merchant summary time is
measured from the first details POST to the saved summary.

All five alternating pairs qualified. In each arm, all three reply attributions,
all three reply-wake details reads, and all five scheduled wakes overlapped an
approval-to-receipt window. There were 40 receipts, 15 targeted replies and 40
resolved wake markers per revision, with every delivery and shipment reconciled.

**Receipt guard passed.** Pooled nearest-rank p95 fell by 1.070 s, from 6.442 s
to 5.372 s. The threshold was 6.692 s. The per-pair p95 is the maximum of
eight receipts. The pooled p95 is the 38th of 40 receipts.

| Measurement | Baseline p50 / p95 (s) | Candidate p50 / p95 (s) |
| --- | ---: | ---: |
| Approval to receipt | 3.950 / 6.442 | 3.690 / 5.372 |
| Burst wait | 0.961 / 1.255 | 0.916 / 1.073 |
| Approval processing | 1.514 / 2.302 | 1.501 / 2.293 |
| Turn end to shipment and receipt | 1.395 / 2.939 | 1.296 / 2.819 |
| Enqueue return to background worker entry | 1.160 / 2.444 | 1.110 / 2.535 |
| Worker entry to shipment call | 0.227 / 0.429 | 0.225 / 0.396 |
| Shipment creation call | 0.033 / 0.065 | 0.029 / 0.054 |
| Shipment created to receipt | 0.310 / 0.561 | 0.248 / 0.391 |
| Merchant details to summary | 2.342 / 2.598 | 2.186 / 3.185 |
| Coordination reply to expected delivery | 11.778 / 14.137 | 10.781 / 11.936 |
| Coordination reply attribution | 1.038 / 1.400 | 0.380 / 0.728 |

Merchant summary p95 rose 587 ms and its median fell 156 ms. Summary timing
is reported separately from the approval-to-receipt guard. The summaries all
arrived before the driver replies were posted, so the changed attribution path
had not run during those measurements.

| Pair | Order | Baseline receipt p50 / p95 (s) | Candidate receipt p50 / p95 (s) | Receipt Δ p95 (ms) | Baseline summary p50 / p95 (s) | Candidate summary p50 / p95 (s) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Baseline first | 4.343 / 6.475 | 3.487 / 5.168 | −1,307 | 2.421 / 2.866 | 2.009 / 2.597 |
| 2 | Candidate first | 3.612 / 4.944 | 3.822 / 5.776 | +831 | 2.199 / 2.396 | 2.110 / 2.499 |
| 3 | Baseline first | 3.328 / 4.968 | 3.567 / 5.204 | +237 | 2.550 / 2.737 | 1.959 / 2.412 |
| 4 | Candidate first | 3.671 / 5.806 | 3.537 / 5.140 | −666 | 2.318 / 2.598 | 2.298 / 2.583 |
| 5 | Baseline first | 4.224 / 7.119 | 4.221 / 6.285 | −833 | 1.970 / 2.339 | 2.829 / 3.339 |

The three slowest receipts per arm show the observation used for pooled p95
in the third row of each arm. The background queue time on each of these receipts
was longer than the corresponding shipment creation call.

| Arm | Pair | Approval ID | Receipt (s) | Burst (s) | Turn (s) | Completion (s) | Job queue (s) | Job entry rank |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 5 | `load-shop-006-sender-approve` | 7.119 | 1.260 | 2.545 | 3.314 | 3.168 | 8 |
| Baseline | 1 | `load-shop-001-sender-approve` | 6.475 | 0.894 | 2.300 | 3.282 | 3.212 | 4 |
| Baseline | 5 | `load-shop-005-sender-approve` | 6.442 | 1.263 | 2.339 | 2.840 | 2.423 | 7 |
| Candidate | 5 | `load-shop-001-sender-approve` | 6.285 | 0.968 | 2.379 | 2.939 | 2.553 | 4 |
| Candidate | 2 | `load-shop-008-sender-approve` | 5.776 | 0.883 | 2.055 | 2.838 | 2.606 | 8 |
| Candidate | 5 | `load-shop-002-sender-approve` | 5.372 | 1.007 | 2.293 | 2.072 | 1.552 | 3 |

Pair 2 is the only qualifying pair whose receipt p95 increase exceeded 250 ms.
The pooled result includes that pair. The candidate's slowest receipt in pair 2
was merchant 008, which ran eighth in both arms. Its 937 ms increase over the
matched baseline approval comprised 165 ms of burst wait, 243 ms in the approval
turn and 529 ms after the turn. Shipment creation took 29 ms on the candidate
and the queued job waited 2.606 s.

The candidate made zero pre-wake details
reads on all 15 targeted replies, compared with one per reply in the baseline.
Both arms read the correct order's company details once during each delivery-producing
wake and made the same two scripted model calls. Exact approval, shipment and
delivery IDs, per-pair stage percentiles, traces and SQLite files are in
`scratch/service-load/receipt-guard-gnj1fn_j/`, with a pooled `summary.json`.

Candidate `5e9b5f6` passed 285 focused application checks, including a simulator
probe that changed the customer phone between attribution and wake. The wake
read the new company value and sent exactly one follow-up to the scripted
recipient. The three negative controls failed as expected on archived `e697f26`
at the pre-wake details lookup. An app Ruff invocation from the workspace root
misclassified imports. Both checks passed from the application root. The first
M139 command inherited the focused script's app cwd and failed to launch. Its
workspace-root retry passed control and restart, with actual and reported case
concurrency both 4. Each mode reconciled 3 replies, 2 shipments, 8 resolved wakes,
22 sends and zero unresolved due wakes. The fresh process deduplicated the replay.
Logs and fresh-details probe are in `scratch/service-load/receipt-guard-ygd3nalw/`.
M139 raw evidence is in `scratch/service-load/reply-cap-8ng4qs0c/`.

Published app `main` advanced during verification. The reread fix at
`63b4980cc17cd3c56e2c8c424d53510d0f1cf95b` changes investigation code used
in case wakes. The repeat reservation on workspace base
`8295c0ae29de466174783e2b7eda31803911d351` was published as
`8f44f2e27c3f4d45d60d604d2149c62aa55f291a`.
The refreshed candidate `f03fa10dc9994f8c3abe34f6569f68cebbc55838` has only
the refreshed baseline as its parent. Git range-diff again confirms that its patch
matches `12a6c14b6498813f1860fc8d92e1737cd37fd956`.

### Two-wave receipt guard on `63b4980`

**Receipt guard failed.** The refreshed comparison qualified in all five pairs
and joined 40 approvals to 40 unique shipments and their exact receipts per arm.
Every trial again observed all three reply attributions, all three reply-wake
details reads and all five scheduled wakes overlapping merchant approval windows.
Pooled receipt p95 rose from 7.036 s to 7.372 s, an increase of 336 ms against
the 250 ms allowance. The candidate exceeded the threshold by 86 ms and stays local.

| Measurement | Baseline p50 / p95 (s) | Candidate p50 / p95 (s) |
| --- | ---: | ---: |
| Approval to receipt | 4.363 / 7.036 | 4.797 / 7.372 |
| Ingress and burst wait | 0.991 / 1.420 | 0.934 / 1.158 |
| Approval POST to durable inbox | 0.064 / 0.213 | 0.058 / 0.115 |
| Durable inbox to approval turn | 0.908 / 1.054 | 0.833 / 1.088 |
| Approval processing | 1.934 / 2.633 | 1.791 / 3.517 |
| Turn end to shipment and receipt | 1.569 / 3.258 | 1.798 / 3.608 |
| Enqueue return to background worker entry | 1.423 / 2.787 | 1.197 / 3.338 |
| Worker entry to shipment call | 0.291 / 0.678 | 0.259 / 0.696 |
| Shipment creation call | 0.037 / 0.057 | 0.033 / 0.072 |
| Shipment created to receipt | 0.286 / 0.546 | 0.307 / 0.515 |
| Merchant details to summary | 2.506 / 3.946 | 2.484 / 3.021 |
| Coordination reply to expected delivery | 13.456 / 15.913 | 12.899 / 17.231 |
| Coordination reply attribution | 1.119 / 1.413 | 0.377 / 1.455 |

Merchant summary p95 improved by 925 ms. The median reply and median attribution
improved, and both reply p95s rose on this fixture. Each arm reconciled all 15
targeted replies and 40 due wakes. The 15 pre-wake details reads in the baseline
fell to zero on the candidate. Both arms read the correct order once during each
delivery-producing wake and ran the same two scripted calls.

| Pair | Order | Baseline receipt p50 / p95 (s) | Candidate receipt p50 / p95 (s) | Receipt Δ p95 (ms) | Baseline summary p50 / p95 (s) | Candidate summary p50 / p95 (s) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Baseline first | 3.934 / 5.419 | 3.435 / 5.999 | +580 | 2.314 / 2.506 | 2.121 / 2.256 |
| 2 | Candidate first | 4.763 / 7.700 | 4.021 / 6.200 | −1,499 | 2.436 / 2.798 | 2.241 / 2.430 |
| 3 | Baseline first | 4.997 / 7.071 | 4.049 / 5.973 | −1,098 | 3.863 / 4.643 | 2.717 / 3.056 |
| 4 | Candidate first | 4.363 / 6.453 | 5.648 / 7.372 | +919 | 3.097 / 3.283 | 2.811 / 3.149 |
| 5 | Baseline first | 3.469 / 4.817 | 5.208 / 11.237 | +6,420 | 2.127 / 2.452 | 2.546 / 3.021 |

| Arm | Pair | Approval ID | Receipt (s) | Burst (s) | Turn (s) | Completion (s) | Job queue (s) | Job entry rank |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Baseline | 2 | `load-shop-006-sender-approve` | 7.700 | 0.850 | 2.633 | 4.216 | 3.462 | 8 |
| Baseline | 3 | `load-shop-005-sender-approve` | 7.071 | 1.617 | 2.225 | 3.229 | 2.590 | 8 |
| Baseline | 3 | `load-shop-003-sender-approve` | 7.036 | 1.012 | 2.766 | 3.258 | 2.918 | 4 |
| Candidate | 5 | `load-shop-004-sender-approve` | 11.237 | 0.650 | 1.705 | 8.882 | 8.808 | 4 |
| Candidate | 5 | `load-shop-001-sender-approve` | 10.691 | 0.628 | 1.680 | 8.383 | 5.536 | 3 |
| Candidate | 4 | `load-shop-003-sender-approve` | 7.372 | 0.835 | 3.562 | 2.975 | 2.609 | 4 |

The third-slowest receipt sets p95 in each arm. Comparing those observations,
the candidate spent 796 ms more in approval processing, with 177 ms less before
the turn and 283 ms less after it. Its matched approval in baseline pair 4
took 4.363 s. That matched increase was 1.512 s in the approval turn and
1.683 s after it, offset by 186 ms less burst wait. Its job ran fourth in the
candidate and second in the baseline.

The two slowest candidate receipts were first-wave approvals in pair 5. The
serial background worker spent 2.318 s from shipment creation to receipt and
another 1.950 s from receipt to job exit on merchant 002. Merchant 001 then
waited 5.536 s for worker entry and took 2.920 s from entry to the creation call.
Merchant 004 waited 8.808 s before its job started. Those two shipment calls took
22 ms and 27 ms. Merchant 004's matching baseline receipt took 4.817 s, including
1.940 s waiting for worker entry. The two slow candidate receipts were delivered
before any reply-triggered wake began executing in that trial. Scheduled wakes
were active, and no SQLite lock failure was reported. The spans locate the
delays in approval handling and the serial background worker. They do not
establish the cause of the longer app intervals.

Full timings, approval-to-delivery joins and case traces are in
`scratch/service-load/receipt-guard-ed8oqo0q/`. `trace-tail.txt` records the
job, shipment and delivery sequence for pairs 4 and 5. Zero live provider calls.

The refreshed candidate passed 128 focused app checks and scoped Ruff lint and
format. The fresh-details probe again read the value written after attribution
and delivered one message to the intended recipient. The three negative controls
again failed on the archived baseline at its pre-wake details read.
M139 control and abrupt restart passed on `f03fa10`, each with peak actual and
reported coordination of 4, 3 attributed replies, 2 shipments, 8 resolved wakes,
22 outbound messages and no unresolved due work. Restart reopened the same
databases and ignored the replayed reply ID. App logs and the fresh-details probe
are in `scratch/service-load/receipt-guard-ed8oqo0q/`. Control and restart reports
are in `scratch/service-load/reply-cap-fxgr1gtj/`.

## Reproduce and verify

From the workspace root with an application environment that can load the
`Asia/Beirut` timezone, run the five-pair guard:

```powershell
WASEL/.venv/Scripts/python.exe -B experiments/service-load/receipt_guard.py --baseline 63b4980cc17cd3c56e2c8c424d53510d0f1cf95b --candidate f03fa10dc9994f8c3abe34f6569f68cebbc55838 --pairs 5
```

The earlier pinned run is reproducible with the retained original commit:

```powershell
WASEL/.venv/Scripts/python.exe -B experiments/service-load/reply_latency.py --baseline c8b88fd --candidate 12a6c14
```

The three plain-reply regression cases failed on the old app at the unexpected details read
and pass on the candidate. The routing suite passed 35 tests and the focused service,
investigation and concurrency suite passed 87 tests, with overlap between the suites. The
M139 control and restart kept both measured case concurrency and `/health` at four.
Replay was deduplicated and deliveries, shipments and due wakes reconciled.
Cap and restart evidence is under `scratch/service-load/reply-cap-5pftzwie/`.

The live 60 s p95 target remains unverified on the capped service.

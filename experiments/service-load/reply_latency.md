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

## Reproduce and verify

Run with the local candidate commit available in the application checkout.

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

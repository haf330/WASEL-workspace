# Live coordination load test — plan (2026-11-18, proposal)

Owner (haf330): plan a live load test. Talabetak told the owner to expect about **100 rejected
cancellations and 100 delays per day**. Working hours are not confirmed; this plan uses two
assumptions: 9 hours (heavier) and 08:00–21:00 (13 hours, our night rule M42).

## Expected load (estimate)

Per case, from today's paid S4 runs (short cases, no manager report): 16–20 model calls,
about 6 wakes, 150–220 s of model time, USD 0.013–0.014, about 110k prompt tokens. Cases that
end in a manager report are assumed up to twice that.

| | 9-hour day | 13-hour day |
|---|---|---|
| New cases per hour (average) | 22 (one every 2.7 min) | 15 |
| Wakes per minute (6 per case) | 2.2 | 1.5 |
| Coordination workers busy on average (of 4) | 1.1–2.4 | 0.8–1.7 |
| Same at a peak hour of twice the average | 2.2–4.9 | 1.5–3.4 |
| Prompt tokens per minute, average / peak | ~40k / ~80–100k | ~28k / ~55–70k |
| Model cost per day (200 cases) | USD 2.8–6 | same |

What this means: on average four coordination workers are enough. At a busy hour the heavy
end reaches or passes four, so replies would queue and people would wait longer. **08:00 is a
special risk:** clocks that end overnight all fire at 08:00 (M42), so a morning burst is
likely. The provider's rate limit is unknown, and Azure was rate-limited before (fallback
added 2026-11-12). Order chats are extra load on their own 8 workers and are not in these
numbers.

## The test

Real models (Luna), simulated company and messaging, scripted people who answer what they are
asked from case facts (as in S4). People answer after 30–120 seconds instead of minutes or
hours, which is heavier than real life and gives a safety margin.

1. **Average:** 20 minutes at the 9-hour average rate (about 7 cases).
2. **Peak:** 20 minutes at twice that rate (about 15 cases), plus 5 order chats.
3. **Morning burst:** 8 cases opened within one minute.

About 30 cases, about one hour, estimated USD 0.5–1.

**Measured:** wait per reply (median, 95th percentile, longest), worker use and queue length
from `/health`, model call times, rate-limit errors, retries and fallback use, failures, cost
and cache reuse per case, and correctness (each case ends in an agreement or a report, no lost,
repeated or misdirected message).

**Proposed bar (owner to accept):** 95% of replies within 60 s in phases 1–2 and within 3
minutes in the burst; no lost, repeated or misdirected message; no stuck case; rate limits
absorbed by retries or the fallback with no failed wake.

## To build

A live profile for `experiments/service-load/` (Moustafa's runner, scripted models today):
schedule case triggers, answer as scripted people, sample `/health`, and write the report.
Offline dry run first with scripted models, then one live run with the owner's go-ahead.

## Open inputs

Talabetak's working hours and busiest hours; whether 100 + 100 is a normal or a peak day; the
provider's rate limits (to ask OpenRouter or read from the account).

## Result of the first live run (SV64, 2026-11-18/19)

App `35a8d5a`, runner `experiments/service-load/live.py --profile live`, owner "Yes, build and
run". Report: ignored `scratch/service-load/live-20261118T233841-live/`. 30 cases (7 average,
15 peak with 5 order chats, 8 burst), 635 model calls, 223 wakes, **USD 0.38 (0.013 a case;
200 cases a day about USD 2.6)**, 69% of prompt tokens reused, **no rate-limit error or retry**.

- **Waits, from the service's records:** after a person's reply, the agent's next message in
  the case came after a median 25 s; 95% within 90 s (average phase 86 s, peak 90 s, burst
  88 s); longest 140 s. Queueing before the agent started: median 0 s, 95% within 41 s at the
  peak. So most of the wait is model time (calls: median 6 s, 95% within 24 s, longest 105 s),
  not load. The proposed 60 s bar is **not met**; the queueing part is small.
- **Endings:** 12 agreements, 14 reports, 3 handoffs to the Branch Manager, 1 stuck. All 30
  opened; no message to the wrong person; no lock or worker errors. Order chats ran at 14–17 s
  per turn during the peak.
- **Finding 1 — the 4-worker limit is not applied to replies.** A person's reply wakes its
  case on the front-door turn worker (`run_wakes` runs a single case inline), so up to 7 cases
  ran at once and they share the 8 order-chat workers. Throughput was fine here; under heavier
  load coordination could slow order chats, and `/health` shows "7 of 4". M139 area (Moustafa).
  **Fixed offline in `48b2efa`.** Both paths share one pool. The mixed regression
  and fresh-process recovery are in [M139 results](../experiments/service-load/results.md).
- **Finding 2 — one stuck case.** A model answer took about 100 s and did not fit the format;
  the correction resends that answer, which pushed the input past `max_input_bytes`
  (150,000), so the wake failed (1 of 223). **Fixed** (owner "Yes, fix it", 2026-11-19): a long
  unusable answer is resent shortened (first 3,000 and last 1,000 characters); offline test.
- **Test limits:** scripted people answer by keywords, so they repeat answers that do not fit
  the question (one identical driver answer was relayed to the manager twice), and the "2 pm"
  facts clash with the 10:00 clock; three cases ended in a handoff over the call date. Cases
  were therefore longer and heavier than real ones. The first runner report also measured waits
  until the same person heard back, which includes waiting for others; it now reads the
  service's records and counts handoffs as endings.

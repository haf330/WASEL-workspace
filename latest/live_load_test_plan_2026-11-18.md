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

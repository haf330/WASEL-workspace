# Monitoring and alerts — plan, 2026-11-22

**Approved** (owner, 2026-11-22: "Approve all six"): choices M1–M6 as recommended.

Owner, 2026-11-22: "Monitoring and alerts" (the next part of the monitoring dashboard to plan,
after Insights). From `evaluation_and_dashboard_plan_2026-11-20.md` §3 and §5.6,
`tracing_and_failure_design_2026-11-20.md` §4–5 and the monitoring additions in
`evaluation_dashboard_deployment_research_2026-11-20.md`. 

## What it is for

Insights (built) answer "where are the weak spots this week?" when someone opens the page.
Monitoring answers "is it working **right now**, and is it getting worse?" with graphs over time,
and alerts tell a person when something breaks, without anyone having to look.

## What exists today

- Every step is a saved span with its time, result, failure code, model cost and version
  (tracing). Insights read them for 7 or 30 days.
- `/health` reports workers, timers, queues, errors and the company connection, but only to
  whoever asks; nothing watches it.
- "Needs you" on the operations page shows cases a person must handle, but only when it is open.
- **Missing:** numbers over time, targets, and any way to tell a person when something fails.
  Also missing: a hosted server (the service runs on a laptop or in Docker locally; VPS hosting is
  pending) and an agreed channel to the owner (WhatsApp/email not decided).

## The main choice: where graphs and alerts live (M1)

| | Grafana Cloud free plan | A page built into the app |
| --- | --- | --- |
| Graphs over time | Yes, ready-made | We draw them (more work) |
| Alerts reach a person | Yes: email from Grafana, no setup of our own | Only if we add email/WhatsApp sending; needs a channel decision |
| Alerts when the service is **down** | Yes: "no data arriving" fires from outside | **No**: a dead service cannot warn anyone |
| Cost | Free (reported: 10,000 metric series, 14 days kept; to confirm on grafana.com before building) | Free |
| Needs | The owner creates an account and puts two keys in `WASEL/.env` | Nothing new |
| Data sent out | Counts and timings only, no message text or names | None |

**Recommended: Grafana Cloud free plan.** The deciding reason is the third row: only an outside
watcher can say "the service stopped". The app sends its numbers out the same way it already sends
traces to Langfuse (the OpenTelemetry standard; the needed library is already installed), so
nothing else changes, and without the keys nothing is sent. The operations page keeps a small
"Targets" line (met / at risk / missed) worked out from the same spans, with a link to Grafana, so
staff still work in one place.

## What is measured (M2)

All numbers come from the spans and `/health`, with the same meanings as Insights and the
scorecard.

| Signal | Examples |
| --- | --- |
| **Up** | A heartbeat every minute; workers and timers running |
| **Traffic** | Messages in, replies out, cases opened, order jobs |
| **Errors** | Failed steps by failure code and part of the system; failed or unconfirmed sends |
| **Slowness** | Reply time, model call time, company call time: typical, slowest 5%, slowest 1% |
| **Busy-ness** | Queues waiting, workers in use, lock waits |
| **Model provider** | Errors, slowness and fallbacks per provider; spend per hour and day |
| **Quality** | Message rule breaks on real cases, open "needs you" items, stuck cases, over-limit questions |

Each graph shows the last 24 hours against the 7-day normal. Test runs (scorecard) are labelled
"test" and kept off the main graphs.

## Targets (M3)

Proposed starting numbers. **These are guesses**: there is no real traffic yet, so each will be
reviewed after the first real week.

| Target | Proposed |
| --- | --- |
| Reply to a person | 95% within 30 s |
| Model calls that fail even after the fallback | under 2% |
| Sends that fail or stay unconfirmed | under 1% |
| A coordination report | within 15 min of the last needed answer, 95% |
| Service up | heartbeat every minute |

The alert fires when a target is being **used up too fast** (for example, a day's allowance of
slow replies gone in an hour), not on every single slow reply. When there are too few events to
judge, the target shows "too few" and does not fire (the same rule as Insights).

## Alerts (M4)

**Right away (email):**
- The service stopped (no heartbeat for 5 min).
- A worker or timer stopped, or storage failed.
- A model provider failing for most calls over 10 min.
- Spend in one hour over a set amount (proposed USD 2).
- A message rule broken on a real case.

**Daily summary (email, 08:00 Beirut):** targets at risk, slow trends, stuck cases.

Alerts go only to the owner's email, entered in Grafana (never in the repository). While the
service runs on a laptop, "service stopped" would fire whenever the laptop sleeps, so alerts are
**off until a setting marks the service as really running** (proposed: on once VPS hosting is up).

## Runaway spending (M5)

The research note proposed an automatic stop if spend runs away. This **conflicts** with the owner's
2026-11-01 decision that the usage ledger has no spending limit. **Recommended:** alert only, no
automatic stop, keeping that decision. *Alternative:* stop new model calls above a daily cap (a
revision of that decision).

## Kept in the repository (M6)

**Recommended:** the Grafana dashboard and alert rules are saved as files in the app
(`deploy/grafana/`) and loaded with one command, so they can be rebuilt and reviewed like code.
*Alternative:* made by hand in Grafana's screens (faster first time, easy to lose).

## Done when

- With the keys set, the numbers above arrive in Grafana every minute; without them nothing is
  sent and the service runs as before (tests for both).
- Tests on invented spans show each number and target worked out correctly, including "too few".
- The dashboard and alert files load into Grafana; each "right away" alert is set off once on
  purpose (stop the service, break a model call in the simulator, send a rule-breaking message)
  and the email arrives.
- The operations page shows the Targets line, checked in a browser on desktop and phone.
- Fewer than 1,000 metric series in use (well under the free limit).

## Status

**Built 2026-11-22** (app `5cfa9c2`, full suite 2,633 pass): `wasel_runtime/targets.py` (the four
targets, met / at risk / missed / too few), `monitoring.py` (numbers to Grafana Cloud every minute
when `GRAFANA_OTLP_ENDPOINT`, `GRAFANA_INSTANCE_ID` and `GRAFANA_OTLP_TOKEN` are set),
`grafana.py` and `deploy/grafana/monitoring.toml` (12 panels, 6 right-away and 3 daily alerts, each
gated on `service.monitoring_alerts`), a Service targets table and a Grafana row on the operations
page. 11 tests on invented spans and cases, a local stand-in endpoint and a mocked Grafana API;
browser-checked at desktop and phone. The heartbeat is a target only in Grafana (an outside
watcher), so the page shows four. **Not checked yet:** a real Grafana Cloud stack (no account):
numbers arriving, the metric names Grafana gives them, the dashboard loading, and each alert's
email.

**Live check, 2026-11-22** (owner's Grafana Cloud stack, EU central; keys in the ignored
`WASEL/.env`): numbers sent and accepted; every metric name the dashboard and alerts use is stored
as expected (`wasel_steps_total`, `wasel_step_duration_seconds_bucket`, `wasel_failures_total`,
`wasel_model_cost_usd_total`, `wasel_model_fallbacks_total`, the gauges); `grafana-load` created
the dashboard (12 panels), the email contact point, the 08:00 window, the notification policy and
9 rules, all evaluating healthy and quiet (alerts off). The check left a few invented
`live_check` points in Grafana. **Alert emails (owner approved the test):** a test batch with
alerts on and one broken rule waiting fired "a message broke a rule" and its email reached the
owner; when the batch stopped, "the service stopped" fired about 6 minutes later and its email
arrived too. That alert was then silenced in Grafana until 2026-11-23 08:55 UTC, when the test's
alerts-on mark ages out. The other right-away alerts were not set off one by one; they evaluate
healthy and use the same email path.

**Review fixes live check, 2026-11-23** (`loftybread1859.grafana.net`, app `c878a5f` with the
`8a27ac3` fixes): `grafana-load` loaded all 12 panels and 10 rules gated on
`last_over_time(wasel_alerts_on[1d]) == 1`; a live pickup turn (`openai/gpt-6-luna` via OpenAI)
exported `wasel_model_calls_total{provider="openai",result="ok"} = 1` and single-counted
`wasel_model_cost_usd_total = 0.000240425` (matching `model_try` `wasel.cost_usd`, with
`model_call` `cost_usd=None`). With alerts switched on, 7 failed `azure` calls (`1 -> 7` in
10m) fired `wasel-provider-failing` ("A model provider is failing most calls.") and the email
reached the owner; switching alerts back off (`alerts_off`) before stopping the service
dropped `last_over_time(wasel_alerts_on[1d])` to `0` at the next export and returned all 10
rules to `inactive` without needing a silence.

## Costs and risks

- Free. No model calls.
- The owner must create the Grafana Cloud account and add the keys; I cannot create accounts.
- Free plan keeps 14 days; longer history stays in the app's own spans (Insights reads 30 days).
- Alert emails could become noise; the "used up too fast" rule and the daily summary are meant to
  keep the right-away list short.

## Choices to approve

| | Choice | Recommended |
| --- | --- | --- |
| M1 | Where graphs and alerts live | Grafana Cloud free plan; a Targets line on our page |
| M2 | What is measured | The seven signals above; test runs kept apart |
| M3 | Targets | The five above, as starting guesses reviewed after the first real week |
| M4 | Alerts | Five right-away email alerts and a daily summary, off until the service is really hosted |
| M5 | Runaway spending | Alert only, no automatic stop (keeps the 2026-11-01 no-limit decision) |
| M6 | Dashboard and alert rules | Saved as files in the app |

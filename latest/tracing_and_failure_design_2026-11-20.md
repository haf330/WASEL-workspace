# Tracing and finding failures — the foundation under evaluation and the dashboard, draft 2026-11-20

Owner, 2026-11-20: "we have to track multiple things in our system, from tool calling to retries,
fallbacks, failures, traces ... safety, reliability, latency, these are important even at the
microlevel. with such a system, when a failure occurs, we should be able to pinpoint the source
of it easily." Planning only; nothing is built. This is step 1 ("foundations") of
`evaluation_and_dashboard_plan_2026-11-20.md`, made concrete. It builds on the gaps listed in
`observability_snapshot_2026-11-16.md`.

## 1. What exists today, and the gap

- **Recorded:** coordination case traces (39 kinds of event), wake diagnostics, model cost and
  tokens, provider error codes (about 30 failure codes such as `model_timeout`,
  `temporarily_unavailable`, `invalid_model_output`), job phases, send results, the operations
  action log.
- **Missing:** one thread joining them. A slow or failed reply today means reading several files
  by hand. Failure codes are not one catalog, timings are not recorded the same way everywhere,
  retries and fallbacks are partly visible, and some logging failures are swallowed silently.

## 2. One trace per piece of work

Everything that starts work starts one **trace**: an incoming message, a company event, a timer
(reminder, check, silence), an operations action, a test-story try. Inside it, each step is a
**span** with a parent, so the trace is a tree:

```
incoming message (trace)
├─ receive and save
├─ burst wait
├─ route to a case or the order chat
│   └─ model call: router (try 1)
├─ case wake
│   ├─ read company record (tool)
│   ├─ decide, step 1
│   │   ├─ model call: decide (try 1 → provider error 429)
│   │   ├─ wait before retry
│   │   └─ model call: decide (try 2, fallback provider → ok)
│   ├─ check: order_steps (tool)
│   ├─ write message
│   │   └─ model call: write_message
│   ├─ rule checks on the message
│   └─ send (claimed → sent → delivery confirmed)
└─ schedule next deadline
```

**Every span records the same fields:**

| Field | Example |
| --- | --- |
| What, and its layer | `model_call:decide`, layer `model_provider` |
| Start, end, duration | 10:15:02.140, 1.84 s |
| Result | ok / failed / refused / gave up |
| Failure code, from one catalog | `model_provider.timeout` |
| Attempt | try 2 of 3; fallback from Azure to OpenAI |
| Links | case, person, order, message, deadline, run of a test story |
| Version stamp | prompt version, settings version, model, app commit |
| For model calls | model, provider, tokens in/out, cached tokens, cost, finish reason (complete or cut off) |
| For tools | tool name, arguments in short, result size, refused reason |
| For sends | channel, state changes, delivery result |
| Safety | rule-check results, refused actions and why |

The trace identity travels with the work: into background jobs, into the next deadline the
work schedules, and into the outgoing message, so a reply that fails hours later still leads back
to the message that started it.

## 3. Pinpointing a failure

- **One failure catalog.** Every failure has a code `layer.reason` (for example
  `company_api.read_failed`, `model_provider.rate_limited`, `agent.action_refused`,
  `storage.locked`, `channel.delivery_unknown`), a plain sentence, whether it is temporary, and
  who acts (nobody, retry, staff, us). Today's codes are mapped into it, none dropped.
- **First cause is recorded.** When a failure causes others, the trace marks the earliest failed
  span as the cause. The dashboard says "failed at: company record read, timed out after 10 s, in
  the 16:30 check of case X", not "wake failed".
- **Waterfall view.** For any slow or failed trace: each step with its time, so "where did the 8
  seconds go" is visible at a glance (queue wait, burst wait, model time, tool time, send time).
- **Retries and fallbacks are first-class.** Each try is its own span with its wait; how often
  each provider fails, retries and falls back is counted per hour.
- **Nothing is silent.** If recording itself fails, the work still goes on (as today), but the
  failure is counted and shown on the dashboard.

## 4. Safety, reliability and latency, at the small level

- **Safety:** every outgoing message carries its rule-check results; every refused tool call
  carries its reason; suspected manipulation in an incoming message is flagged. Counts per day,
  each linked to its trace.
- **Reliability:** success rate per layer and per step; retry rate; fallback rate; "sent but not
  confirmed" sends; stuck cases; overdue deadlines; restarts and what they recovered.
- **Latency:** for every kind of step, typical, slowest 5% and slowest 1%, against the 7-day
  normal; targets set per step, such as "router answer under 3 s for 95%".

## 5. One recording standard, read by all three tools

Recommended: **OpenTelemetry**, the open standard for traces and metrics, including its
conventions for AI model calls. WASEL records once in this standard:

- **Langfuse** reads the traces (it accepts OpenTelemetry) for model and agent detail.
- **Grafana/Prometheus** read the metrics for graphs and alerts.
- **Our dashboard** reads the same records for case pages, "needs you" and the waterfall.

So the three tools never disagree, and changing a tool later does not mean re-instrumenting.
Before building: confirm Langfuse's current OpenTelemetry support and the AI conventions' status.

## 6. Finding the system's weak spots (aggregated views)

Owner, 2026-11-20: "not only knowing each one independently, we have to aggregate some metrics
to identify weaknesses in the system that need tackling." Single traces explain one failure;
these views show where failures, slowness, cost and human effort pile up.

**Grouped by:** kind of step, failure code, part of the system, model and provider, prompt and
settings version, kind of case (delay, cancellation, clock, order, pickup), branch and merchant,
person's role, language, hour of day.

**The views:**

| View | Answers |
| --- | --- |
| **Top problems** | Which failure codes happen most, how many cases each hurt, how much staff time each cost — ranked, so the biggest wins come first |
| **Hot spots** | A grid of steps against outcomes (retried, failed, slow, refused): where trouble concentrates |
| **Where time goes** | Each step's share of the slowest replies; which step to speed up first |
| **Where money goes** | Cost per case split by step; the costliest kinds of case |
| **Where cases get stuck** | For each kind of case, how many reach a report, an agreement or a close, and how long they wait at each stage |
| **Why people stepped in** | Take-overs and corrections grouped by the failure list; how often the manager decides against the suggestion, by kind of suggestion |
| **Version against version** | Every measure compared between the live and the previous version; a real drop is flagged |
| **Unsteady areas** | Kinds of case where consistency across tries or between similar live cases is low |
| **Test against reality** | Kinds of case that pass in tests but fail live: the test stories are missing something |
| **Test coverage** | Kinds of case and paths with no test story at all |
| **Links** | Whether failures go with a language, a time of day, long messages or one provider |

**A weekly weakness report** (owner, 2026-11-20: "Yes, weekly"), made automatically: the top five weak spots, each with its numbers,
the trend, three example traces, and a suggested next step (a fix, a new test story, a setting).
It feeds the list of what to tackle next and the new test stories.

**Care with numbers:** each figure shows how many cases it rests on; small groups are marked "too
few to judge"; versions are compared only on similar work, so noise is not chased.

**Where:** an "Insights" section on our dashboard for the views and the weekly report; Grafana for
trends and alerts on them; Langfuse for the example traces.

## 7. Making sure the tracing itself is right

- **Tests on every failure path:** each test that makes something fail also checks that the
  right failure code, first cause and spans were recorded.
- **Failure drills (part of the evaluation):** in the simulator, deliberately break one thing at
  a time — model provider slow or down, bad model output, company API down, storage locked,
  channel not confirming — and check that the dashboard names the right source and that the
  system recovers as designed. A drill passes only if the source is pinpointed correctly.
- **Low overhead:** recording adds no noticeable time; measured in the load test.

## 8. Recording policy (to settle for real data)

For invented data: record full model inputs and outputs. For real data: decide what is stored,
hidden (names, phones, addresses) or kept for how long, with Talabetak (T001), before any real case
is traced.

## 9. Order of work

1. Failure catalog and mapping of today's codes (free, small). **Done** (app `fe427a8`): 63 names
   `layer.reason` covering 112 raw codes; a test fails on any unnamed new code. Not used at run
   time yet.
2. Trace and span recording through the whole path, with the version stamp (largest piece). Detailed
   plan: `tracing_step2_plan_2026-11-20.md`.
3. Tests per failure path; first failure drills in the simulator.
4. Metrics for reliability and latency, and the aggregated weak-spot views and weekly report.
5. Then the scorecard and the dashboard build on these records (joint plan steps 2 onward).

## 10. Choices to settle

Owner, 2026-11-20: "these are good so far" — the three choices below are accepted.

1. Adopt OpenTelemetry as the one recording standard. (Recommended.)
2. Failure drills count as part of the evaluation: a version is not ready if a drill fails.
   (Recommended.)
3. Full inputs and outputs recorded for invented data now; the real-data policy decided with
   Talabetak later. (Recommended.)

# Operations monitoring — research and plan, 2026-12-03

**Status: proposal for owner review.** Nothing here is built yet. Owner, 2026-12-03: research what
similar applications show across the whole operations dashboard (numbers, charts, alerts) and how
they present and organise it; plan how to adapt it to WASEL. The professor wants meaningful
monitoring, not numbers stapled on a website.

## 1. What the research says

### Which numbers

- **Services: the four golden signals.** Latency, traffic, errors and saturation. Alert on what
  users feel (symptoms), not on internal causes ([Google SRE book, ch. 6](https://sre.google/sre-book/monitoring-distributed-systems/)).
  Grafana calls the service version RED (rate, errors, duration) and says alerts belong on those
  dashboards ([Grafana](https://grafana.com/docs/grafana/latest/best-practices/common-observability-strategies/)).
- **Targets with an allowance, alerted by burn rate.** Fire when the allowance is used up fast,
  using a long and a short window together, in two tiers (1 h at 14.4×, 6 h at 6×)
  ([SRE workbook, ch. 5](https://sre.google/workbook/alerting-on-slos/),
  [Grafana](https://grafana.com/blog/how-to-implement-multi-window-multi-burn-rate-alerts-with-grafana-cloud/)).
- **Support operations.** Backlog and *backlog age* matter more than counts; SLA breaches and
  cases *about to* breach; escalation rate, read together with whether escalations were right.
  "Handled by AI" (deflection) misleads alone: pair it with "and did not come back"
  ([HubSpot](https://blog.hubspot.com/service/customer-support-analytics),
  [Voiceflow](https://www.voiceflow.com/blog/customer-service-metrics),
  [Helply](https://helply.com/blog/customer-support-dashboard-examples)).
- **AI agent products.** Intercom's Fin leads with three numbers: involvement, resolution and a
  quality score, then a flow chart of where conversations went
  ([Intercom](https://www.intercom.com/help/en/articles/11390083-monitor-fin-s-performance-with-clarity-and-confidence),
  [automation rate](https://www.intercom.com/help/en/articles/13533623-fin-ai-agent-automation-rate)).
  Datadog's agent dashboard separates operational health (traces, errors, latency) from cost and
  from evaluations ([Datadog](https://docs.datadoghq.com/llm_observability/monitoring/)).
- **Agent quality in production.** Run cheap code checks on every case; grade a *sample* with a
  model judge (vendors report 5–20%), weighted towards risky cases; check the judge against
  human grades regularly, because judges drift; fold real failures back into the test set
  ([MLflow](https://mlflow.org/articles/continuous-llm-evaluation/),
  [W&B](https://wandb.ai/site/articles/evaluating-llms-in-production/),
  [Amplitude](https://amplitude.com/explore/analytics/what-is-an-online-eval)). Watch whole agent
  loops (steps, tool calls, retries), and do not trust the agent's own account of success
  ([MLflow](https://mlflow.org/articles/tags/agentic-ai-oversight)).
- **Delivery exceptions.** Exception rate by type, time from detection to recovery, and causes
  broken down by zone, driver or reason ([Locus](https://locus.sh/blogs/logistics-visibility-dashboard-real-time-metrics/),
  [Burq](https://www.burqup.com/blogs/last-mile-delivery-metrics-to-improve-your-service)).
- **Human oversight.** An approval step alone does not prove oversight; record each consequential
  action with its decision and reason, not only monthly averages
  ([EU AI Act art. 14](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14),
  [Futurium](https://futurium.ec.europa.eu/en/node/18812)).
- **Low volume.** Shares from few cases swing wildly. Show a range (Wilson interval) and only
  judge after a minimum count ([NIST](https://itl.nist.gov/div898/handbook/prc/section2/prc241.htm),
  [p-chart](https://www.wikipedia.org/wiki/P-chart)).

### How it is presented and organised

- **Overview first, then zoom and filter, then details on demand** (Shneiderman's mantra). The
  overview deserves the most care; details come last
  ([paper](https://www.cs.umd.edu/users/ben/papers/Shneiderman1997next.pdf),
  [EU data guide](https://data.europa.eu/apps/data-visualisation-guide/the-information-seeking-mantra)).
- **Hierarchy with drill-down.** A top dashboard links to the next level; rows follow the flow of
  work; every dashboard has one goal, or should not exist; tell a story from general to specific
  ([Grafana](https://grafana.com/docs/grafana/latest/visualizations/dashboards/build-dashboards/best-practices/),
  [AWS](https://docs.aws.amazon.com/grafana/latest/userguide/v10-dash-bestpractices.html)).
- **Role-based views.** Staff need today's queue; leads need breakdowns; leaders need a short
  summary ([HubSpot](https://blog.hubspot.com/service/service-desk-analytics),
  [ServiceNow](https://www.servicenow.com/docs/r/now-intelligence/cco-db-tabs.html)).
- **One screen, context for every number.** Few's first pitfall is spilling past one screen; a
  number without a comparison forces the reader to remember one
  ([Few](https://blogs.ischool.berkeley.edu/i247s13/files/2013/02/WhyMostDashboardsFail.pdf),
  [Metabase](https://www.metabase.com/blog/top-5-dashboard-fails)).
- **Bullet bars, not gauges.** A value against its target and bands in one hue, small
  ([bullet graph](https://Www.wikipedia.org/wiki/Bullet_graph)).
- **Stable meaning.** Red, amber, green only for status; same order, names and thresholds every
  time; time series for "when did it change", a single number for "where is it now"
  ([Last9](https://last9.io/blog/time-series-chart-dashboard-design/),
  [DigitalOcean](https://docs.digitalocean.com/products/insights/concepts/dashboard-best-practices/)).
  Compare against an earlier period on the same chart ([Google Cloud](https://docs.cloud.google.com/monitoring/charts/working-with-charts)).

## 2. What WASEL already has

More than most course projects. Facts from the code on 2026-12-03:

| Area | Exists | Gap |
| --- | --- | --- |
| Overview | Needs you, overdue checks, open, 7-day share handled without staff, needs-you list (app `70e6439`) | Backlog age; only "now", no trend |
| Production agent | Fix held (≥80%), manager agreed (≥70%), safety breaks (0), cost per solved case (≤ USD 0.05), how cases ended, case timeline, people's signals, stuck cases, to rate | No case-flow chart; no time-to-close; no quality sample on real cases; no case-mix check |
| Service health | 5 targets with allowance and burn; reply time, spend per hour/day, providers per hour, workers | Only 24 h; one burn tier |
| Testing | Gate stories, safety, expected vs actual ending, failure reasons, story × version grid | Says "No judge built yet" — stale: the release judge exists since 2026-12-03 |
| Releases | Release gate with code and judge scores, per ability, chart per release (GitHub Release) | Not shown in the app over time; no markers on time charts |
| Alerts | 10 Grafana rules by email (service stopped, worker stopped, provider failing, spend spike, rule broken, fast burn, consider going back, target missed, cases stuck, messages unsent) | No alert on needs-you waiting or overdue checks; no quality drift; no written runbook per alert; not shown firing once on purpose. Whether Grafana is wired on the Azure host is **unverified** |
| Weekly report, Ratings | Weekly summary; staff ratings of messages | Not tied into one review loop |

**Honest limit.** There is no real traffic. Every chart today is fed by the simulator, tests and
the release runs. The plan keeps that label visible ("simulated") and uses the simulator to show
the charts and alerts working.

## 3. Proposed organisation

### Pages by question (sidebar)

Each page answers one question, in the order a person uses them: now → is it working → is a
change safe → what to improve.

| Group | Page | The one question | Who |
| --- | --- | --- | --- |
| Now | **Overview** | What needs a person right now? | Staff |
| Is it working? | **Outcomes** (was Production agent) | Is WASEL solving cases, fast enough, at a fair cost? | Manager |
| | **Agent quality** (absorbs Ratings) | Is it behaving well, and is that getting worse? | Team |
| | **Service health** | Is the system up, fast and affordable? | Team |
| Is a change safe? | **Testing and releases** | Is this version ready, and did the last release hold? | Team |
| Improve | **Weekly review** | What went wrong this week, and what do we change or add to the tests? | Team |
| Admin | **System** | Are the switches, connections and queues in order? | Admin |

### The same layout on every page

1. **Title, question, answer pill.** Already there. The pill is the page's verdict.
2. **Headline row: at most four numbers.** Each shows its target, the comparison (last 7 days or
   the last release) with an arrow, and a seven-point sparkline. Status colour only when it
   misses or nears its target.
3. **Trend charts.** Time on the x-axis, a dashed target line, a faint previous-period line, and a
   vertical marker at each release ("0.2 released").
4. **Breakdown.** Sorted bars or small multiples by case kind, reason or role.
5. **Cases behind the number.** Every number links to the list of cases that make it up
   (details on demand), and every case to its timeline.
6. **Definitions behind "?"** from one metric registry in the app, so the page, the alerts, the
   weekly report and the course report all use the same words and limits.

Presentation rules: bullet bars instead of gauges and donuts; a range when a share rests on fewer
than 30 cases and "too few to judge" under 5; at most 2 decimals; whole cases, never "0.004829600";
real cases and test runs never mixed on one chart.

## 4. Metric catalogue

Each metric states the question, the target or baseline, the chart, and what to do when it is
off. Targets are starting guesses until real traffic; they come from the scorecard and the
release baseline.

### Overview — what needs a person now

| Metric | Target | Shown as | When off |
| --- | --- | --- | --- |
| Needs you (cases + System queues) | 0 waiting > 2 h | Number + list with reason and wait | Open the oldest first |
| Overdue checks | 0 for > 30 min | Number (amber) | Agent's watcher fell behind: Service health → workers |
| Open-case age | none > 3 days | **New:** small bar of open cases by age (< 4 h, 4–24 h, 1–3 d, > 3 d) | Read the old ones' timelines |
| Handled without staff, 7 days | ≥ 70% | Number + 7 daily bars | See Outcomes |

### Outcomes — is WASEL solving cases

| Metric | Target | Shown as | When off |
| --- | --- | --- | --- |
| **Case flow** (new) | — | Flow chart: opened → solved alone / reported → manager agreed / changed → closed, handed to staff, still open (like Fin's sankey) | Follow the widest leak |
| Solved without staff **and held** 7 days | ≥ 80% held | Paired bars, never "handled" alone | Read the reopened cases |
| Time to close (median, slowest 10%) by case kind (new) | per kind, set after a week | Line per kind, release markers | Compare with case-mix change |
| Time from last needed answer to report | ≤ 15 min (target exists) | Line + target | Service health |
| Handed to staff, by reason | baseline | Sorted bars | Were hand-offs right? (Agent quality) |
| Manager agreed as written | ≥ 70% | Bullet bar | Read changed plans |
| Cost per solved case | ≤ USD 0.05 | Line + target | Spend by step |
| Cases opened and closed per day | — | Two lines (traffic) | Backlog growing if gap widens |

### Agent quality — is it behaving well

| Metric | Target | Shown as | When off |
| --- | --- | --- | --- |
| Safety: messages breaking a rule on real cases (code checks on every case) | 0 | Count, each linked | Alert now; review the message |
| **Judge sample of closed real cases** (new): the release judge's sheet on a sample, all hand-offs, reopenings and safety notes plus a random share | no more than 10 points below the live release | Line per week with release markers and the release baseline as a band | Read the failed ones; add a tuning story |
| Judge trust: agreement with hand grades | ≥ 90% (EV11) | Number + last check date | Re-measure the correction; pause judge-based alerts |
| Staff ratings marked wrong, by problem | baseline | Sorted bars | Rating queue |
| **Leading signs per case** (new): wakes, questions asked, repeat questions, tool calls refused, drafts rejected by the second reader, retries | release baseline | Small multiples per sign, by version | A rise often comes before failures |
| People's signals: "what do you mean?", not answering, manager changed the plan | baseline | Daily bars (exists) | Read the messages |
| **Case mix** (new): share of case kinds and languages, and kinds not in the tuning set | close to the tuning set | Bars this week vs tuning set | New kinds → new tuning stories |

### Service health — is the system up, fast and affordable

Keep the five targets (reply ≤ 30 s, model calls, sends confirmed, reports ≤ 15 min, company
reads) and add: a second burn tier (6 h at 6×), 7-day history per target with the allowance left,
company system errors by kind, WhatsApp sends unconfirmed, and spend per day against a budget line.

### Testing and releases — is a change safe

| Metric | Shown as |
| --- | --- |
| Release gate per release: code, judge, both, safety | **New:** line per release with the bars and the noise band (the same agent moved about 3 plays and 6 judge points between runs) |
| Per ability (solve, cause, report, follow through, unclear, failures, manipulation) | Small multiples per release |
| After a release: live release vs previous on fix held and judge sample | Two lines; "consider going back" when worse (exists as an alert) |

Fix the stale "No judge built yet" with the real judge agreement.

### Weekly review — what to change

One page, made each Monday: the week's headline numbers vs last week, the top three failure
reasons with example cases, hand-offs that were wrong, new case kinds, cost, alerts that fired and
whether they were useful, and **proposed new tuning stories from real failures**. This closes the
loop the research asks for: production failures become tests.

## 5. Alerts

Rules from the research: alert on what people feel; every alert names what it means, the first
three things to check and the page link (a runbook); no alert on too few events; two speeds.

| Speed | Alert | Status |
| --- | --- | --- |
| **Now** (email at once) | Service stopped | exists |
| | Worker or timer stopped, storage failed | exists |
| | Messages may not have arrived | exists |
| | A real-case message broke a rule | exists |
| | Model provider failing | exists |
| | Spend over USD 2 in an hour | exists |
| | Target burning fast (1 h, 14.4×) | exists |
| | **Needs-you item waiting over 2 h** | new |
| | **Checks overdue over 30 min** | new |
| **Morning summary** | Target missed over 24 h; **target burning (6 h, 6×)** | exists / new |
| | Cases stuck | exists |
| | New release doing worse: consider going back | exists |
| | **Quality drift**: judge sample or fix held more than 10 points below the live release | new |
| | **Judge trust dropped** below 90% | new |
| | **Case mix moved**: a case kind not in the tuning set reached 10% | new |
| | **Cost per solved case** above target for 3 days | new |

**Alert drill (evidence for the professor).** On the simulator, cause each alert once on purpose
(stop a worker, fail the company system, inject a rule-breaking message, delay a check) and keep
the email, the page state and the time to fire. A one-page drill record shows the monitoring
works, not just that it exists.

## 6. Plan

| Step | What | Size | Needs |
| --- | --- | --- | --- |
| 1 | Metric registry (one definition per metric: question, formula, target, minimum count, action) used by pages, alerts and report; ranges for small counts; fix "No judge built yet" | 1 day | — |
| 2 | Shared page layout (headline row with comparison and sparkline, trend charts with release markers and target lines, bullet bars); apply to every page; sidebar by question | 1–2 days | — |
| 3 | Outcomes: case flow chart, time to close, held pairing, opened vs closed; open-case age on Overview | 1–2 days | — |
| 4 | Agent quality: leading signs per case by version, case mix vs tuning set, ratings merged in; judge sample of closed real cases | 2 days | Owner yes on judge sampling (paid, about USD 0.07 per graded case at the release judge's price) |
| 5 | Alerts: the six new rules, the 6 h tier, a runbook line per alert; check Grafana on the Azure host | 1 day | Grafana keys on the host |
| 6 | Alert drill on the simulator and the weekly review page | 1 day | — |

Steps 1–3 need no paid calls. All of it goes to the hosted app in one release at the end (about
USD 3), as agreed for the screen-by-screen review.

## 7. Decisions for the owner

1. **Organisation.** Pages by question as in section 3, with the same layout on every page.
   Recommended: yes; it is the main thing the research agrees on.
2. **Judge sampling on real cases.** Grade all hand-offs, reopenings and safety notes plus a
   random 20% of other closed real cases with the release judge. Recommended: yes, with a weekly
   cap (USD 1); with no real traffic today it costs nothing until cases arrive.

**Decided (owner, 2026-12-03).** Decision 1: yes ("organisation" approved, steps 1–3 built in app
`a8cbc5c`). Decision 2: yes, with the cap: "start 4-6 in the same session with the cap". The
judge sample grades closed released-version cases (all hand-offs, cases that came back and
safety notes, plus a random 20%) with the release judge, under a hard USD 1 per week cap enforced
in code; when the cap is reached grading stops and Agent quality says so. Steps 4–6 built in app
`0c17ecb` (see `latest/alert_drill_2026-12-03.md`).

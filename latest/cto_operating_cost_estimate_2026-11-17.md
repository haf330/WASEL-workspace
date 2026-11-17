# CTO operating-cost estimate — 17 November 2026

## Correction after audit of reported AI charges

This section supersedes the AI budgeting recommendation below. The earlier
$0.01–$0.05/case and $0.003–$0.01/order were planning assumptions, not calculated
production averages. The $0.183/case stress example used a reservation, not reported
spend, and must not be presented as measured operating cost. Hosting/maps calculations
below are separate scenarios, not an all-in quote.

| Saved run | Reported USD | Unit interpretation |
| --- | ---: | --- |
| S1/S2, `sv43-s1s2` | $0.008257875 total, 15 calls, 2 orders | $0.000550525/call; $0.0041289375/order |
| S4, `sv48-s4` | $0.014443470 total, 17 coordination calls | $0.000849616/call; 1.444347 cents for this tested case |
| R160 | $0.003505410, 6 calls | Silent-holder tested case |
| R162 | $0.016255945, 16 calls | Repeat delay after agreement tested case |
| R163 | $0.005402525, 11 calls | Cannot-act/manager tested case; known early-closure finding |
| R164 | $0.007673715, 15 calls | Cannot-act/manager replay tested case |

These are provider-reported charges saved by the application, not independently
reconciled invoices. Individual calls are fractions of a cent. Cases and orders can
need many calls. Runs cover different paths and versions, so do not pool them into
a claimed production mean. The R163 path had a known defect; cheapness is not quality.

S4's reservation was $0.1829561, approximately 12.67 times its reported $0.01444347.
The corrected sum includes per-call reported_cost_usd once each from coordination
trace model entries, without also adding the wake-level reported-cost summaries.
S4 covers the tested path through an agreement, not the cost of every later lifecycle
follow-up. No new calls were made for this audit.

Monthly projection if each case follows this S4 path, using 30 days:

| Daily cases | Arithmetic | AI USD/month |
| --- | --- | ---: |
| 190 | 190 × 30 × $0.01444347 | $82.33 |
| 270 | 270 × 30 × $0.01444347 | $116.99 |
| 350 | 350 × 30 × $0.01444347 | $151.66 |
| 500 | 500 × 30 × $0.01444347 | $216.65 |

Intake at the measured two-order mean: 33,000–48,000 orders × $0.0041289375
= $136.25–$198.19/month, excluding geography. Geography's separate reported model
mean below adds $20.89–$30.39 if all those orders use it once. Combining these with
190–500 S4-like cases/day gives about $239–$445/month of AI, excluding hosting,
Google, messaging, pickup, later/reopened work and other unmeasured paths. This is a
sample-based projection, not a guaranteed production range or an approved budget.

Raw source paths (invented test data): `scratch/service-acceptance/sv43-s1s2/report.md`,
`scratch/service-acceptance/sv48-s4/S4/wasel.sqlite3` (`coordination_trace`), and
`experiments/coordination-runs/runs/R160-*/results.json`, `R162-*/results.json`,
`R163-*/results.json`, `R164-*/results.json`. Private source payloads are not copied here.

## Earlier planning scenario — superseded AI recommendation

Planning estimates in USD for 30 days, not a quote or production capacity guarantee.
Preferred proposal: WASEL and the integration together on a cloud server we operate;
Talabetak must agree access/location. Cloud account ownership/payment remain to settle.
S2 deployment packaging is authorized/in progress in another session; no live deployment
or new runtime decision is made by this estimate.

## Inputs and their limits

- Recorded company-volume inference: 1,100–1,600 orders/day; 190–270 first-delay
  cases/day. Source: [aggregate company evidence](stage4_coordination_discussion.md#evidence-from-company-data).
  Small sample and uncertain workbook period; not confirmed production counts.
- The older 350–500 cases/day estimate used creation-based 72-hour triggering, which
  differs from the accepted branch-registration clock. Treat 350–500 as a broader
  workload scenario only, not a verified unique-case forecast. Do not add it to delays.
  Rejected cancellations, repeat work and no-action volumes remain unknown.
- Intake planning assumption: $0.003–$0.01 per completed chat order, excluding maps.
  Selected live records include S1 $0.005483 and S2 $0.004620; combined S1/S2 later
  $0.008257875. Small selected samples, not a representative mean.
- Coordination planning assumption: $0.01–$0.05 per investigated case, including its
  model turns, not per message. Earlier plays R162/R164 report $0.0163/$0.0077.
  This is a provisional range, not a measured production distribution or maximum.
  Latest S4 reserves $0.1829561; this is an upper allowance for that test, not its
  reported invoice cost. Complex/reopened cases can exceed the planning range.
- Geography reused-key run: 150 resolutions, 115 Google searches, $0.09497 reported
  model cost. Hence 0.7667 searches and $0.000633 model cost/resolution. The benchmark
  mix is not established as representative of live addresses; extra evidence APIs,
  retries and geography during collection are outside this simple projection.

## Prices checked today

- [DigitalOcean](https://www.digitalocean.com/pricing/droplets): basic 2 GB $12/month,
  4 GB $24, 8 GB $48; weekly percentage-based backups add 20%. For an initial single
  server budget $30–$75 including a backup/operating allowance. This is a budget,
  not measured capacity at full volume. Extra network/storage/redundancy can add cost.
- [Google global pricing](https://developers.google.com/maps/billing-and-pricing/pricing):
  Text Search Pro has 5,000 free monthly events then $32/1,000 through 100,000.
  Current resolver requests displayName/addressComponents/etc., which are Pro fields
  per [Text Search documentation](https://developers.google.com/maps/documentation/places/web-service/text-search).
  Assume the full free cap is available on the billing account. The historic configured
  $0.017/request allowance is not the current Text Search Pro list price; do not use
  it as an invoice estimate. No configuration changed in this task.
- Frinzo account entitlements, subscription/incremental fees and applicable WhatsApp
  message rates are not verified. Public Frinzo pricing could not be fetched (403).
  Do not assume service replies or the existing subscription make WASEL messaging free.

## Monthly scenarios

| Scope | Assumption | Estimated subtotal before messaging, labour and taxes |
| --- | --- | --- |
| Coordination: delay workload | 190–270 cases/day; $0.01–$0.05/case; $30–$75 hosting | $87–$480 |
| Coordination: broader planning workload | 350–500 cases/day under the same unit assumption | $135–$825 |
| Full-volume intake and geography added | All 1,100–1,600 daily orders pass through chat intake and the resolver once, plus 190–500 daily coordination cases | About $860–$2,350 |

The coordination rows are alternatives. A first coordination connection does not
incur intake/geography cost for every company order. Actual WASEL adoption matters.

Full-volume component arithmetic:

| Component | Low | High |
| --- | ---: | ---: |
| Server/backup allowance | $30 | $75 |
| Coordination (5,700–15,000 cases at $0.01–$0.05) | $57 | $750 |
| Intake (33,000–48,000 orders at $0.003–$0.01) | $99 | $480 |
| Geography model (benchmark mean) | $20.89 | $30.39 |
| Google Text Search (25,300–36,800 searches, less 5,000 free, at $0.032) | $649.60 | $1,017.60 |
| Total | $856.49 | $2,352.99 |

No volume discounts needed at this search count. This excludes other Google SKUs and
assumes unused free allowance. At 1,300 orders/day, 250 cases/day, $0.005/intake,
$0.02/case and $40 hosting, this gives about $1,207/month before messaging/labour/tax.
A 20% contingency on the full scenario gives approximately $1,030–$2,825; a verbal
planning envelope of $1,100–$2,900 is reasonable, with the exclusions explicit.

Stress sensitivity: if the S4 reserved allowance of about $0.183/case were spent
on 350–500 cases/day, coordination alone would be $1,922–$2,745/month before hosting.
That is not the measured mean or an enforced budget ceiling. No low quote should be
promised until actual reported charges on representative cases are measured.

Messaging sensitivity, not a tariff: 10,000 chargeable outgoing messages at a
hypothetical $0.01/$0.03/$0.05 each add $100/$300/$500. Actual quantity, recipients,
categories, account rates and provider fees must come from Talabetak/Frinzo. Pickup
usage, extra channels, engineering, support labour, taxes, payment fees, managed
company databases, dedicated VPNs and high availability are not priced here.

## Meeting position

Discuss server cost separately from AI, maps and messaging. Offer coordination-first
as the first integration scope. Ask for unique daily cases by trigger, average message
count and existing Frinzo billing, plus the share of all orders WASEL will process.
Agree an initial spending envelope and a representative metered test before a fixed
operating quote. Documentation estimate only; no new calls or deployment.

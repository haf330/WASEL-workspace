# WASEL usefulness: Lebanon evidence and workload sizing

Research checked on 2 October 2026. This is a discussion note, not a change to the adopted architecture or proof of commercial demand. The project has no measured operator workload, local exception rate, or deployment results. External quantitative evidence is collected separately in [the external evidence note](wasel_usefulness_external_evidence.md).

## What local sources establish

| Published fact | What it supports | What it does not establish |
| --- | --- | --- |
| Wakilni's FAQ asks clients to allow 20–30 minutes for WhatsApp support replies, noting replies usually come sooner. | Delivery operations include a staffed message channel and response expectations. | This is not a measured average wait, case-resolution time, or proof of poor service. |
| Its FAQ describes drivers waiting up to 10 minutes for merchant responses about collections/exchange rates. | Some decisions have a short operational deadline and affect a working driver. | This is a different interaction from general WhatsApp support; comparing the two numbers does not prove a service failure. |
| The online-store proposal describes up to two driver calls, then a customer-success call, then a merchant WhatsApp question when a customer remains unreachable. It allows automatic return after three days without merchant feedback. | Exceptions involve several parties, pending replies and persistent follow-up. | A retry sequence can itself be deterministic. These rules do not prove an agent is required. |
| That proposal lists standard delivery at $5 and a return fee of $2.50; its terms also describe return fees as 50% of delivery fees. | Returns can impose an additional merchant charge. | These are published customer tariffs, not courier marginal costs, profit margins, or savings WASEL would realize. |

Sources: [Wakilni FAQ](https://www.wakilni.com/faq), [Wakilni online-store proposal](https://wiki.wakilni.com/quotations/online-stores-proposal). These undated public pages were checked on the research date; actual contracts and applicable versions need operator confirmation. Some public service descriptions differ, so no single transit time or universal tariff is inferred.

Wakilni also already describes order synchronization, warehouse-triggered SMS tracking and live tracking. WASEL must offer a benefit beyond those existing features. [Wakilni e-commerce services](https://www.wakilni.com/e-commerce).

The US International Trade Administration's Lebanon guide, dated 23 February 2026, describes cash on delivery as prevalent and transactions through websites and social media. It provides no COD percentage in that passage. No numeric COD share is inferred. [Lebanon eCommerce guide](https://www.trade.gov/country-commercial-guides/lebanon-ecommerce).

No sufficiently supported public Lebanese courier exception/failure rate or staff-minutes-per-case figure was identified in this search. Foreign failure rates should not fill that gap.

## The business problem to test

Our hypothesis: the courier has to spend staff time reconciling incomplete or conflicting updates, finding a feasible next action, and retaining ownership until the affected goods are accounted for. A visible status does not by itself complete that work.

Four potential losses:

- Staff effort: repeated contacts, reading history, reconciling accounts and changing plans.
- Capacity: a driver waits or a route departs late while a decision remains unresolved.
- Rework: an avoidable failed attempt requires another trip or return handling.
- Accountability: a deferred order has no confirmed next action or an unsupported completion claim hides outstanding work.

The present design can be tested on these losses. Frequency, severity and preventability are still unknown locally. A parcel held until its intended dispatch day is normal work, not evidence of failure.

## Where agent reasoning might add value

The strongest candidate is a compound exception: several orders share a driver or route, information comes from several parties, and a useful next question depends on previous replies. For example, the agent may discover that one delayed order cannot reach the warehouse before departure, while another can be prepared soon and a ready order has a recipient closing time. It must investigate current facts, assess feasible alternatives and keep every deferred order assigned or explicitly unresolved.

Ordinary code should continue to handle scheduled checks, simple retries, status transitions, quantity accounting and constraint validation. Structured data entry and tracking improvements may be more useful than agent reasoning for a company whose main problem is missing identifiers or inconsistent recording. Need for software and need for an agent are separate claims.

## Transparent workload example

Every input below is an illustrative assumption, not a Lebanese statistic, target, or WASEL result:

| Assumed input | Value |
| --- | ---: |
| Orders per day | 500 |
| Share needing staff intervention | 10% |
| Active staff time per intervention | 8 minutes |
| Net reduction in active staff time with WASEL, including monitoring and escalation | 30% |

Daily baseline: `500 × 0.10 × 8 = 400 staff-minutes`, or 6 hours 40 minutes summed across staff. The assumed reduction releases 120 staff-minutes, or 2 hours per day. Over 26 operating days that is 52 hours. Actual savings must include agent-created work, verification, failures and escalations.

Sensitivity with the same 8-minute handling assumption and 30% net reduction:

| Interventions per day | Baseline staff time | Hypothetical time released |
| ---: | ---: | ---: |
| 10 | 1 h 20 min | 24 min |
| 50 | 6 h 40 min | 2 h |
| 100 | 13 h 20 min | 4 h |

Released hours do not automatically reduce payroll. They can be useful if the company can handle more orders, reduce backlog or redeploy staff. A business case must compare the value of that capacity and documented avoidable rework against model usage, messaging/call costs, integrations, support and added mistakes. Do not treat published delivery tariffs as courier internal costs or count staff savings twice.

## What would confirm or weaken the idea

Observe one operator for a working week; keep identifiers and source evidence, and record intervention type, active staff minutes, contacts, elapsed wait, affected orders, actual outcome, whether a simple rule could handle it, and whether missing cooperation/capacity made it unavoidable. Follow unresolved cases past the end of the observation period rather than treating them as resolved.

Useful evidence would show recurring cases with meaningful staff effort and actions the company could delegate within clear policy. Weak evidence would show mostly simple repetitive issues, very low intervention volume, inaccessible records, or physical constraints that additional communication cannot change.

For the prototype, replay anonymized cases with the same available information and tools. Check actual case outcomes and all remaining obligations, measure net human effort, and compare against competent ordinary automation. Agent novelty alone is not a business benefit.

## Candidate problem statement

Delivery companies must continually reconcile updates from senders, warehouse staff, drivers and recipients. When a plan breaks, staff have to discover what happened, arrange a feasible next step and keep every affected order accounted for. WASEL aims to reduce this manual exception-handling work through one autonomous Operations agent, with validated actions and human escalation.

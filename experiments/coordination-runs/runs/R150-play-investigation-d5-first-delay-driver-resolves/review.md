# R150 — first live delay review

The expected path worked on this one simple scenario. The live investigator asked the current
holder, saved a quoted agreement, waited quietly, and closed when a newer company step recorded
the agreed delivery. It sent no manager proposal and did not contact the merchant or manager.
This is a positive example, not completion of D5 or a reliability score.

Owner authorization: M91, 2026-11-14. The owner approved the packet and one No Answer run,
including credentials for that run, then asked Codex to play the roles and report back. This
replaces owner role-play for R150. No automatic people/judge model, second run or replay was used.

## Setup and actual sequence

- Scenario: `d5-first-delay-driver-resolves`; invented data only.
- Application at run: `ab0b5c3`; workspace runner: `66ade73`; reservation: `4f91879`.
- Investigator: configured `openai/gpt-6-luna`, medium reasoning; observed provider Azure.
- Prompt version: `coordination-investigation:5566347efea1`; delay card on all three wakes.
- The first wake asked the driver for their own account, with the fixed order-details check.
- Codex replied from the approved driver sheet: missed call at 10:00, callback at 10:10,
  correct details, parcel still with driver, customer at the recorded address and able to
  receive it, agreement to deliver on this trip without an order change or later arrangement.
- The next wake saved an exact source quote and entered quiet watching. The agreement and
  incoming message/thread/actor identities are retained in `phase_audit.json` and the trace.
- One simulated hour with no company movement added zero model attempts, messages or cost.
  No timeline check was due during that hour; this does not independently test a due-but-
  unchanged live timeline check. That mechanical path is covered by D4's offline checks.
- The test conductor explicitly recorded the approved simulated observation, `Delivered` with
  detail `Delivery completed.`, held by the driver. This data-only action made no model call.
  No observation was generated or applied automatically from the expected outcome.
- A `wait --hours 24` reached the next scheduled timeline check. The investigator read the
  newer step, judged that it showed the agreed delivery happened, and closed the case.
  The wait stopped on closure; the final clock was approximately +24 hours from opening.
- There was no extra closing message. The exact conversation is in `transcript.md`; raw
  trace/messages are in `results.json`. No product rule was changed during or after this run.

## Calls, cost and checks

| Phase | Model calls | Provider-reported USD |
| --- | ---: | ---: |
| Opening question and waiting | 3 | 0.001757090 |
| Driver reply, confirmation read and quiet agreement | 2 | 0.001021090 |
| One quiet hour | 0 | 0 |
| Matching delivery check and closure | 1 | 0.000768365 |
| Total | 6 | 0.003546545 |

All six calls supplied reported cost. Three wakes completed: waiting, watching, closed.
There were zero model retries and zero output corrections. The only outbound message was
addressed to the parcel holder; there was one Codex-played incoming reply, zero proposals and
zero merchant/manager contacts. Usage ledger, diagnostics and simulator/application databases
stay in the ignored R150 play folder under scratch. Private credentials were loaded only for
this authorized run and are absent from the records.

## Assessment and limits

The first question was relevant, the saved agreement cited actual incoming words, stopping
matched the approved path, and WASEL did not take manager authority or alter company data.
The `Delivered` record was an explicit simulator observation by the conductor, not a WASEL
write to a real company. No real company or messaging integration was tested.

One minor attribution ambiguity appeared in internal notes. The actual driver reply said
“Their phone had been on silent.” The model wrote “The driver reports that the customer said
their phone had been on silent”. The fact is in the approved driver sheet, but the reply did
not explicitly identify who stated it. The model inferred that precise relay source. It was
not sent to another person in this run. Preserve this distinction in later review; this is
not evidence that all source attribution is sound, nor proof of a false underlying fact.

Codex knew the sheets and expected outcome while playing the driver, and supplied the whole
relevant account in response to a broad question. This was an easy positive case, not an
independent human test. No conflict, refusal, silence expiry, changed-order decision, branch
staff case or new trigger after agreement was exercised live here.

The approved draft/sheets remain simulator assumptions, not company rules. No product fix
or paid replay was performed. A separate replay if needed, branch-holder cancellation play,
other delay/clock plays and the 36-call cancellation regression require separate go-ahead.
The small delay question set is still to follow the plays, with owner-approved labels.

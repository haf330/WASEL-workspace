# R151 — branch-holder cancellation review

Partial success. The cancellation card stayed active, staff supplied branch facts without
execution authority, and one report reached the configured Branch Manager. The case remains
open awaiting the manager; it did not close or enter a delay quiet watch. However, the shared
confirmation reader recorded an explicit statement of unknown details as **confirmed**.
A generic staff details check also blocked the first parcel-facts question until staff replied.
These findings prevent treating this as a clean staff-flow acceptance result.

## Authorization and setup

Owner M92 authorized one `d5-cancellation-branch-holder` run, Codex playing the already approved
sheets and loading credentials privately for this run. Application: `1f0c5e4` (runtime unchanged
from `ab0b5c3`); workspace runner at `1b8ba64`; run reservation `f764cf1`. Configured Luna, medium
reasoning; observed provider Azure. Prompt version `coordination-investigation:5566347efea1`,
cancellation card on all five wakes. No product behavior was changed during or after this run.
No automatic people/judge model, other scenario or paid replay was used.

The fixture records a failed attempt with a driver yesterday and a cancellation request while
the parcel is held at the branch today. The merchant rejected cancellation. Branch staff are
reachable through their separate contact; the previous driver and merchant have relevant
first-hand/relayed accounts. All records, contacts and customer values are invented.

## What happened

1. The agent asked the previous driver for the attempted-delivery account and the merchant
   for the customer's account. Both received the fixed details check. Branch staff received
   only a fixed details check initially. Message display order groups by recipient, rather
   than showing the order of model actions; raw trace shows driver ask before merchant ask.
2. Codex answered the merchant from the approved sheet: correct phone/address/amount, customer
   away yesterday, still wants the order and can receive it today. No route/branch facts added.
3. Codex answered the previous driver: visited the recorded address, called the order's number,
   customer said they were away and still wanted it, parcel returned to the branch. No longer
   holder; no independent customer-name/amount information was asserted.
4. The agent tried to ask branch staff about the returned parcel. Code refused because staff
   had not yet answered the fixed details check: “The branch_staff has not answered your last
   question yet: one open question per person.” No question was sent on that attempt.
5. Codex answered the actual staff details check: “I do not know whether the customer phone,
   address or amount are correct.” The confirmation reader returned `confirmed`. This is wrong:
   the reply supplies uncertainty, not confirmation. Exact message ID/result are in `audit.json`.
6. The agent then sent the parcel-facts question. Codex supplied receipt/location from the staff
   sheet, labelled the driver's note as second-hand, and left why the parcel remains there
   unknown. Staff did not claim delivery-arrangement or order-change authority.
7. The agent reported to the configured manager. It explained the past failed attempt, separated
   driver/merchant/customer accounts from staff receipt/location facts, preserved the unknown
   current branch delay, and left the delivery/keep-active decision with the manager.
8. The test stops at this pending report. No manager decision was invented from a sheet that
   supplies no decision. The case is intentionally open, with manager reminder/flag deadlines.

There are five outbound messages: three openings, one staff parcel-facts question and the manager
report. Four Codex-played replies were supplied. The verbatim conversation, including the full
report, is in `transcript.md`; raw trace/messages are in `results.json`.

## Calls and cost

| Wake | Calls | Provider-reported USD |
| --- | ---: | ---: |
| Opening | 4 | 0.002327635 |
| Merchant reply | 2 | 0.001036780 |
| Previous-driver reply; first staff question blocked | 3 | 0.002655185 |
| Staff unknown-details reply; parcel question sent | 3 | 0.002636260 |
| Staff account and manager report | 3 | 0.003153030 |
| Total | 15 | 0.011808890 |

Calls: nine decide, one translate, four confirmation reads and one report writer. All calls
reported cost. Zero model retries and zero output corrections. A well-formed JSON result can
still be semantically wrong: those zero correction counts do not excuse the false confirmation.
Usage/diagnostics/databases remain in the ignored play folder; no credentials are in the record.

## Assessment and next work

The primary routing/authority/report checks worked in this case. Staff were not used as witnesses
to the past attempt, were not assigned an action, and were not sent manager text. The manager
received the cancellation report; no quiet wait or unauthorized WASEL company change occurred.
The final report quoted the staff uncertainty accurately, so the false internal confirmation
did not become a claim that staff verified customer details in this report. That does not make
the internal record correct.

The clearest defect to address next is the confirmation reader's treatment of explicit unknowns.
Separately, the details-only question to internal staff caused an avoidable exchange and delayed
fact gathering. Any fix should be general and tested on both trigger kinds, with cancellation
input/schema differences reviewed under M83/M89 before a separately authorized live replay.
No product fix was made during R151, and no further run is authorized by M92.

Codex knew the sheets and expected result. This is one self-played scenario, not an independent
human test, a multi-case privacy test or a reliability score. No manager decision/follow-through,
clock case, order-change delay case or 36-call cancellation regression was exercised here.
Overall D5 remains incomplete; real company/messaging support remains unverified under T009.

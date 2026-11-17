# CR14 final order-task/runtime live test — 2026-11-15

Application `3d9477b`, workspace `f7fb38e` plus the new opt-in `live_runtime_replay.py`.
Owner: “go on then do the live test”. One invented-data run. Real intake and semantic
review model calls; supplied unresolved geography (no Google); local simulator and
recording messages. Timer interval 0.05 s and accelerated clock; product defaults unchanged.

## Result

State/timer paths completed: initial reviewed summary; real process restart and same
active order identity; confirmation produced exactly one accepted simulated submission;
checkpoint removed; second unfinished order automatically saved on idle; a fresh process
reopened its real draft; one day-6 reminder; day-7 deletion cleared draft/checkpoint payloads.
Three merchant model turns, 9 model calls, USD 0.004708780 reported, USD 0.54 conservative
reservations, zero unknown costs. This is a narrow wiring test, not a general reliability claim.

The first confirmation process stopped after the successful simulated submission because
my harness checked `execution.result.status` instead of `execution.result.submission.status`.
The continuation inspected the saved receipt and did not resend confirmation or repeat its
model calls. Four processes ran in total (prepare, confirm, local-check continuation, drafts).

## Findings

1. **Open: internal routing exposed.** The model told the merchant “Geographic routing is
   unresolved in the available mapping.” The accepted design keeps internal route classification
   out of the merchant chat. No model instructions changed and no second paid run was made.
2. **Corrected offline after the run: expiry dates.** After reopen, the idle-save notice promised
   24 Nov while the stored deadline/reminder used 23 Nov. The notice calculated from current
   time instead of the stored last-change time. Inspection also found first idle saving started
   retention at save time instead of prior topic activity. Both now use the existing CR7 rule:
   seven days from the last topic activity. Two regression cases fail before the correction and
   pass after it (app `3e0c46e`). Full checks: 2,194 app tests, 97 playground tests,
   55 harness checks, Ruff and 11 README examples pass. No claim that the correction was
   rechecked with paid model calls.

No production company/channel, Google or deployment. Exact outputs below retain the original
incorrect dates; they are evidence, not current expected wording.

## Exact conversation

**merchant**

> [menu: order]

**wasel**

> New order / طلب جديد
> Please send the order details: customer, phone, address and price.

**merchant**

> Order for Synthetic Customer, +12025550123, price 20 USD, 5kg, Beirut Hotel Dieu, main entrance. That is all the details.

**wasel**

> New order
> SIMULATED COMPANY CHECKS · Review this order:
> Full order summary
> Customer: Synthetic Customer
> Phone: +12025550123
> Original address: Beirut Hotel Dieu, main entrance
> Order price (excluding delivery charge): 20 USD
> Parcels: 1
> Weight: 5 kg
>
> Confirm these details to proceed, or tell us what to correct.

**wasel**

> New order
> Your details have been saved. Geographic routing is unresolved in the available mapping. Please review the summary shown and confirm if it’s correct, or tell me what you’d like changed.

**merchant**

> Yes, I confirm this order.

**wasel**

> New order
> SYNTHETIC COMPANY · The company confirmed your order. Official order number: SIM-6f2d1cc9a0f2425fab65e98396daa113-000001

**merchant**

> [menu: order]

**wasel**

> New order
> Please send the order details: customer, phone, address and price.

**merchant**

> New order for Draft Customer. I will send the remaining details later.

**wasel**

> New order
> Draft Customer saved. Please send the customer’s phone number, delivery address, and order price when you’re ready.

**wasel**

> Your unfinished order was saved as a draft. You can open it until 23 Nov.

**merchant**

> [tap: Open draft]

**wasel**

> Draft order from 15 Nov
> Here is where you left off:
> Draft Customer saved. Please send the customer’s phone number, delivery address, and order price when you’re ready.

**wasel**

> Your unfinished order was saved as a draft. You can open it until 24 Nov.

**wasel**

> You have a draft order from 15 Nov. Finish it or it will be deleted on 23 Nov.

## Process evidence

- `prepare` process `97986`: 5 cumulative calls, USD 0.003253430 reported.
- `confirm` process `98218`: 7 cumulative calls, USD 0.004467235 reported.
- `confirm` process `98605`: 9 cumulative calls, USD 0.004708780 reported.
- `drafts` process `98594`: 9 cumulative calls, USD 0.004708780 reported.

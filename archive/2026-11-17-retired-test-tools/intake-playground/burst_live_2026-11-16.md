# MB1 burst live check — 2026-11-16

Owner go-ahead: "Yes, run it". Runner: `live_burst_probe.py`. Invented data, real intake model
(`openai/gpt-6-luna` via Azure on OpenRouter), simulated company. Single runs, read by hand;
this is a narrow check, not a reliability claim.

- **Run 1:** stopped at step 3 by a mistake in my runner (it used the in-memory review store,
  which the order task loses between turns). 5 calls, USD 0.003566985. Steps 1–2 matched run 2.
- **Run 2 (runner fixed):** 11 calls, USD 0.004408895, no unknown costs. Stopped at step 3 by
  the runner's own assertion; step 4 (a two-message approval) was not reached.

Total: 16 calls, USD 0.007975880.

## Run 2, word for word

**merchant** (four messages in a row)

> New order for Rana Khoury
> her number is +12025550123
> Beirut Hotel Dieu, main entrance
> price 20 USD

**wasel** (one reply)

> New order
> Saved Rana Khoury’s phone number, the address, and the order price of 20 USD. Is there anything else to add, or are these all the order details?

**merchant**

> That is all the details.

**wasel**

> New order
> SIMULATED COMPANY CHECKS · Review this order:
> Full order summary
> Customer: Rana Khoury
> Phone: +12025550123
> Original address: Beirut Hotel Dieu, main entrance
> Order price (excluding delivery charge): 20 USD
> Parcels: 1
>
> Confirm these details to proceed, or tell us what to correct.

> New order
> Please confirm the summary above or tell us what to correct.

**merchant** (two messages in a row)

> Yes
> wait, make the price 25 USD

**wasel**

> New order
> I couldn’t save the price change; the order still has 20 USD. Should I change it to 25 USD?

## Findings

1. **Burst read as one turn: yes.** Four messages gave one reply. Each field was saved with
   evidence from its own message (name m1, phone m2, address m3, price m4).
2. **"Yes" then a correction did not confirm: yes.** The model returned a correction, not an
   approval, citing the second message. Nothing was confirmed or submitted.
3. **The price change was refused by an existing rule, not by burst handling.** The model
   cited the whole message, "wait, make the price 25 USD", as the price evidence; the price
   evidence check rejects an excerpt that contains a comma ("separators or multiple candidate
   amounts"). The same single message would be refused without bursts. The agent told the
   merchant plainly and asked. Not changed here.
4. **Not checked:** a two-message approval; a message arriving while a turn runs (skipped
   reply, stopped confirmation) with a real model; Arabic.

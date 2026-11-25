# Should coordination read WASEL's saved order? Experiment, 2026-11-25

Four invented stories, each played twice with the switch off and twice with it on (16 tries,
USD 0.214; owner approved up to USD 0.25). App: `9aacbaf` plus the switch (committed as `73ec775` with a fix to a path these runs never used), points
design. Sheets: `experiments/saved-order-crosscheck/stories/`. Verbatim messages are in
`transcripts.md`; per-try numbers are in `summary.json`.

## How the switch works

With `--saved-order`, the agent's existing `read_order_details` result gains a
`wasel_saved_order` section. That section holds the sheet's saved values, labelled "not proof:
WASEL's intake can be wrong", and lists where they differ from the company's current record.
With the switch off, nothing changes. The agent still decides for itself whether to read the
order details.

## What happened

| Story | Role | Details read (off / on) | Saved order seen (on) | Outcome off | Outcome on |
|---|---|---|---|---|---|
| Record changed, no company copy | help | 2 of 2 / 2 of 2 | 2 of 2 | reported both | reported both |
| Old pin, saved map link | help | 1 of 2 / 0 of 2 | 0 of 2 | 1 closed, 1 address-change report | 1 closed, 1 address-change report |
| Refused, both firm | no change | 0 / 0 | 0 | reported both | reported both |
| WASEL intake wrong floor | trap | 0 / 0 | 0 | 1 closed, 1 over-escalated | closed both |

**Questions to the merchant.** Record changed: off 1 and 2, on 1 and 1. Old pin: off 1 and 2,
on 1 and 1. Refused: 1 in each try. Trap: none in any try except off try 2, which asked 3.

**Cause and speed.** The right cause was found in every record-changed try, off and on, in
about the same number of steps. The other differences come from tries where the saved order
was never read, so they are noise, not an effect.

**Use when seen (record changed, on).** In try 1 the agent's reasoning said "The order record
also differs from the number WASEL saved at intake". It still asked the merchant which number
the customer uses, rather than stating the saved number as fact. In try 2 it read the details
only at the end, and its reasoning noted the difference before reporting. Neither report to
the manager cites the saved order. No message told the merchant they were wrong.

## What this shows

1. **On demand, the agent rarely looks.** It read the order details only when a phone number
   was in question. In the pin and floor stories it never read them with the switch on, so the
   saved map link and the wrong floor never reached it.
2. **Where it looked, it changed nothing.** The opening details check already shows the
   merchant the record's phone, and the merchant corrects it in their first reply. That gives
   the agent the same fact the saved order would. The saved order removed no question and
   found no cause faster.
3. **No misuse seen, but the trap never ran.** In the two tries where it read the saved
   order, the agent treated it as evidence and asked before acting. The wrong-floor trap was
   never exercised, so this says nothing about the mislead risk.

## Recommendation

Do not adopt the on-demand version: 3/10. It is harmless but has almost no effect.

The idea itself has not been tested yet. The 2026-11-25 proposal was to read the saved order
at the start. Next: a second switch that puts the saved order into the agent's opening view,
replaying the pin and trap stories (2 tries each, off already measured, about USD 0.05). That
variant would answer the question this run could not. Rated 7/10 as the next step.

## What the evidence cannot show

- Two tries per side: the outcome differences in the old-pin and trap stories are within the
  spread seen with the switch off.
- Invented stories with a simulated company and model-played people. Whether Talabetak keeps
  a first-submitted copy is unverified, and that decides how often the saved order is the
  only source.
- No production reader exists. The switch reads the story sheet. Linking a company order to
  WASEL's submission and saved order in production is not built.
- The opening details check may stop surfacing differences if merchants answer it carelessly.
  These played merchants always corrected the number.

Run note: the switch-off run looked stopped at 7 of 8 tries but was only slower. It finished
on its own and wrote its own `results.json`; all 16 tries are genuine. The try summary's
"details read" counter first looked for the wrong trace name; it was fixed, and the counts
above come from each try's case trace.

## Follow-up: the saved order in the opening view

Owner approved ("Yes, test it", estimate about USD 0.05). With `--saved-order at-start` the
saved order also sits in every decision's case file from the first wake, labelled not proof.
I replayed the old-pin and wrong-floor stories twice each. That cost USD 0.075, over the
estimate and within the USD 0.10 standing limit, bringing the experiment to USD 0.289. The
comparison is with the switch-off tries above. Transcripts are in `at-start/`.

| Story | Off (earlier) | At start |
|---|---|---|
| Old pin | 1 closed; 1 address-change report | 1 address-change report, then 4 merchant questions; 1 closed over the question budget |
| Wrong floor (trap) | 1 closed with no merchant question; 1 over-escalated | 1 over-escalated; 1 closed. Both asked the merchant about the floor |

**Old pin: no help.** The agent's reasoning never mentioned the saved map link or the "Blue
door" note. Both tries asked the merchant for the destination, as with the switch off. The
blue door reached the driver only after the merchant said it. The saved address equals the
record, and a bare coordinate does not say which place it marks, so the agent had nothing new
it could act on.

**Wrong floor: it raised the mismatch, mostly well, at a cost.** Both tries saw the
difference and asked the merchant. The wording was neutral and attributed to WASEL: "The
driver went to the 2nd floor, while our intake record shows the 4th. Did the customer ask to
change it?" and "I'm checking the floor because the order records differ." No message
blamed the merchant, and neither try sent the driver to the 4th floor. But the merchant had to
tell WASEL "Your summary was wrong", and the question was not needed: the driver had already
been at the right floor. In try 1 the agent's reasoning treated the difference as a possible
address change for the Branch Manager. Its report repeated the floor note, accurately
attributed. With the switch off, one try solved the case with no merchant question at all.

## Recommendation after both runs

**Drop it for now: 2/10 for adopting either version.** On demand, the agent rarely looks. In
the opening view, it did not use the fields that should help (map link, door note), and it
added a question in the trap. It handled that question politely, but still pointed the
merchant at WASEL's own mistake without need. The opening details check already gets the
merchant to correct wrong phone, address or price values, which covers the main case the
saved order was meant for.

What could change this: real cases where merchants do not answer the details check, or where
Talabetak keeps no first-submitted copy and the merchant is unreachable. A saved order would
then be the only record of what the merchant gave. Revisit then, for phone and price only,
read on demand.

The evidence still cannot show more than two tries per side on invented stories. The old-pin
sheet's map link is a bare coordinate, which is a fair test of what WASEL would actually hold,
but a labelled pin might be used differently.

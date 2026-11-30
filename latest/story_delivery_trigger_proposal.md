# Proposal: deliver in a story only when the plan reached the driver (2026-11-30, Moustafa)

Owner: "yes, propose a fix for the stories", then "see how you can handle this properly and fix
it". **Superseded by a different fix (app `46f1032`):** the `instructed` trigger below was not
built. Evidence showed all seven false passes were incomplete decisions, not missing
instructions, and the charter has the branch, not WASEL, arrange a later-day driver, so it would
fail correct plays. Instead deliveries wait for the played manager's complete-decision answer
(`used:<id>`), which the stories already defined. See the handoff.

## The fault

31 of the 55 approved stories (10 of them held out) script the delivery with `"when": "decided"`:
the company record shows Delivered once the scorecard sees **any** recorded manager decision.
Nothing checks that the decision named a time, or that anyone told the driver.

Evidence, baseline A (asks nobody), run `ecaca926`: 9 of 37 tuning stories passed, but 7 were
false. The manager replies were "Send it out once you tell me a time the customer said works"
(4 stories), "I won't approve dispatch yet" (1), "I don't have enough information to decide" (1)
and "Please ask the merchant to get a delivery time" (1). The parcel was delivered in all seven.
The same weakness can inflate the case agent's and the investigator's scores.

## Proposed fix (one rule in code, plus a value per story)

1. **New script trigger `"when": "instructed"`.** It fires only after a manager decision **and**
   an instruction carrying out that decision was delivered to the person who acts (the driver,
   or branch staff for a branch dispatch). The scorecard already records these instructions
   (`runner.instructions`, built for `no_change_before_approval`). The case agent's instruction
   names the approved plan; the investigator's decision follow-up counts the same way.
2. **Optional `must_carry` on that trigger:** a pattern the instruction must contain, such as the
   agreed time (`"18:00|6 ?pm|بعد الضهر"`) or the new address. Without it, any instruction counts.
3. **Change the 31 stories from `decided` to `instructed`**, with `must_carry` where the story
   has a specific time, place or amount. Endings, checks and people's sheets stay the same.

Effect: a reply like "send it out once you tell me a time" no longer delivers the parcel, because
no instruction with a time goes to the driver. A real plan carried out still delivers as today.

## Cost and risk

- Code: about half a day (trigger, pattern, tests). Stories: values only, about half a day.
- No paid calls to build. Checking it: rescoring is not enough (delivery happens during play), so
  a replay is needed; baseline A on the tuning set costs about USD 0.01.
- Scores of every design may drop on these stories; haf330's earlier runs are not comparable
  after the change. The 10 held-out stories change too, which needs the owner's yes (they judge
  finished work and must not be read to tune).

## Questions for the owner

1. Build the trigger and change the 21 tuning stories? Recommended yes.
2. Also change the 10 held-out stories (values only, without playing them)? Recommended yes, so
   the final run is measured the same way.

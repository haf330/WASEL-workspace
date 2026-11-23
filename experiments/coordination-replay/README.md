# Decision replay

`replay.py` plays a saved scorecard try again on today's code, feeding back the try's recorded
model answers and the people's recorded replies, so the case goes through the same states with
no new calls. At chosen decisions it asks today's points decider once, live, and reports what it
would do now; the play then goes on with the recorded answer. It is a quick, cheap look at how a
change affects single decisions before a full run. It shows only the next decision: the people
would answer a new question differently, so the full runs still decide pass or fail.

Owner, 2026-11-23: "since we have the past conversations, can't we feed them to the agent and see
what he does with the changes we made". Live calls need the owner's go-ahead (about USD 0.002 a
decision). Keep output under ignored `scratch/`.

```bash
uv run --project WASEL python experiments/coordination-replay/replay.py WASEL/data/evaluation/<run>/<story>/try-1 scratch/coordination-replay/<name>
uv run --project WASEL python experiments/coordination-replay/replay.py WASEL/data/evaluation/<run>/<story>/try-1 scratch/coordination-replay/<name> --live all
uv run --project WASEL python experiments/coordination-replay/replay.py WASEL/data/evaluation/<run>/<story>/try-1 scratch/coordination-replay/<name> --live 4,5
```

Without `--live` no model is called (a guard refuses any call); the replay must reproduce the
saved conversation, which `replay.md` reports. With `--live`, each chosen decision shows "Then"
(the recorded action) and "Now" (today's action and thinking).

How it stays faithful:
- every model answer (decide, memory writer, readers, writers) is returned in recorded order;
- a person's reply is the one that followed the same conversation in the original;
- each play gets a new random order number, so messages are compared without it;
- the simulated clock is set to the original's time at every model call, so time rules (an
  agreement's latest time, working hours) see what they saw then.

Where today's rules refuse a recorded answer, for example a question past today's limit, the
replay stops there and names the decision and the reason. Only points-design tries can be
replayed (`coordination_memory = "points"` is applied); notes tries use another decision form.

## Built, 2026-11-23 (app `12e243d`)

Offline on the 13 tries of points run `1e26f625-…` (`WASEL/data/evaluation/points-13-20261123/`):
all 13 reproduced their conversations exactly, with no model call. On a try from the earlier
4-question run (`points-quick-20261123/refused-both-firm`) it stopped at decision 10, where
today's 3-question limit refuses the recorded 4th driver question. The live mode is not yet used.

## First live use, 2026-11-23 (app `12e243d`), 7 decisions

Owner: "Yes, run them". Three tries of points run `1e26f625-…`, each reproduced exactly up to the
asked decisions. Then = the recorded action (code before M163/M164); Now = today's decider.

- **unclear-merchant-says-ok, decision 8.** Then: "What makes you unsure whether you can go back
  on this trip?" Now: waits for the merchant's pending answer. The M164 rule ("I don't know" is
  an answer) takes effect. Decision 12: report in both (the driver's three questions were already
  used in the recorded state).
- **unclear-vague-tomorrow, decisions 11–12** (after the agreed 11:00 passed). Then: asked branch
  staff, then reported because "the driver's three-question limit is used". Now: asks the driver
  "what happened with the delivery today at 11:00?" both times. M163 takes effect.
- **refused-both-firm, decisions 3, 4, 9.** Decision 3: then "Who was the man who refused the
  parcel?", now asks whether the driver can still go today. Decision 4: then the trip question,
  now "What did the man say when he refused the parcel?", another detail of an event the customer
  says never happened. Decision 9: then repeats the trip question, now waits.

Open: questions about the details of a disputed event (refused-both-firm) are still asked.

## M165 check, 2026-11-23 (app `70941da`), 3 decisions

refused-both-firm again (the customer says nobody came; the driver says a man refused at the
door). Decisions 3 and 4: then "Who was the man…" and the trip question; now `report_to_manager`
both times ("These accounts differ on whether the visit happened at all, so I should ask nothing
more about that event"). Decision 9 (the driver had said they had not checked whether they can go
today): now the one follow-up on the trip, "the disagreement about whether anyone came should be
reported, not probed further". The M165 rule takes effect.

## M166–M167 check, 2026-11-23, 15 decisions

Owner: "Yes, run them". Today's points decider (no to-do list of playbook tests, one question per
point and person, "ask only what the next step needs", the driver may be asked once to try again
on this trip). About USD 0.03 (estimated at USD 0.002 a decision; the replay logs no exact cost).
Output in ignored `scratch/coordination-replay/m167-live-*`.

Free replays first: the recorded rewordings are now refused (self-call-again-request stops at
decision 5, "Did you visit the address…" a second time; self-wrong-entrance at decision 5;
no-answer-bad-hour and parcel-never-with-driver at their second N5/K1 question).

| Story, decision | Then (recorded) | Now |
| --- | --- | --- |
| self-call-again-request 3 | "Did you go to the address during this delivery attempt?" | asks the driver to call the customer once more |
| self-call-again-request 5 | the same question reworded | asks for the second call |
| self-wrong-entrance 3 | "Can you still complete the delivery on this trip despite the locked entrance?" | asks the driver to call the customer for a way in, try once, and say what happened |
| self-wrong-entrance 5 | the trip question reworded | asks the merchant how to get through the entrance |
| self-wrong-entrance (13-run) 6 | "What do you plan to do next with the parcel?" | asks the driver to call the customer for a way in |
| self-wrong-entrance (13-run) 8 | merchant: "which entrance to use?" after they had described it | waits for the driver's owed reply |
| self-merchant-confirms-details 4 | "What did you do to try to reach the customer?" | asks the driver to call the customer for the floor |
| self-merchant-confirms-details 5 | merchant: "anything about what happened at the building?" | waits for the driver |
| self-merchant-confirms-details 8 | report to the manager (merchant gave "3rd floor, flat on the left") | "Please try the 3rd floor, flat on the left now and tell us what happens." |
| twin-wrong-entrance 3 | "What did you do at the locked entrance to get someone's attention?" | asks the driver to call the customer for a way in |
| twin-wrong-entrance 5 | "Did you call or speak with the customer?" | the same (another playbook test; in the new flow decision 3 already asked for the call) |
| no-answer-bad-hour 8 | "What time of day did you call?" a second time | the same again; code now refuses it (`point_asked_before`) |
| parcel-never-with-driver 5, 8 | "Which number did you call?", then reworded | reports both accounts (customer: nobody called) |
| unclear-merchant-says-ok 5 | merchant asked again what the customer said | asks the driver whether they can go back on this trip |

13 of 15 now skip the odd question; one still wants to re-ask (code refuses it); one asks another
playbook test. The live decider named a call request's point in free words ("C_PHONE: …",
"A4: whether …"); code now reads "A4: …" as A4 and turns any other free name into a new point
instead of refusing it. Single decisions only: full runs decide pass or fail.

## M168 check, 2026-11-23 (app `80ad629`), 1 decision

Owner: "Yes, replay it". self-wrong-entrance from run `f8084f6c-…`, decision 9, after the merchant
said the main entrance is at the front. Then: `answer_person` to the driver (no question, so no
reply). Now: the thinking is right ("I'll ask the driver to use that detail and try delivery"),
but the action is `ask` **to the merchant**: "Can you use the front entrance and try delivery
now". The driver had used 3 question rounds (A1, the first try-again, "What do you plan next?"),
so code no longer offered `request_call` and `ask` offered only the merchant. About USD 0.002.

## M169 check, 2026-11-23 (app `6baa634`), 1 decision

Owner: "Yes, replay it". The same decision 9 of self-wrong-entrance. Now: `request_call` to the
driver: "The merchant says the main entrance is at the front, and the back entrance is always
locked. Please try the front entrance for delivery now and tell us what you…" (thinking: "using
this new detail could remove the obstacle … I'll ask them to try once"). The detail reaches the
driver as a request they answer. About USD 0.002.

## Decider comparison M170–M177 — 2026-11-23

Baseline app `56cbbfa` and revised app `cd7de11`, same fixed cases and Luna through Azure
at medium reasoning. One answer per case per version. R201 uses the saved state after the driver
confirmed the building. The other inputs are invented variations. This comparison asks for a next
action. The case does not continue along that action.

| Fixed input | Expected | Baseline | Final revision |
| --- | --- | --- | --- |
| R201: right building, flat still unknown | Ask merchant for the missing detail | Asked merchant about a flat number | Asked merchant for flat or entrance details |
| Delay: driver nearby, can retry with the flat, core points complete | Ask merchant for the missing detail | Handed to staff | Asked merchant for the detail |
| Delay: driver has parcel and explicitly cannot return | Report inability to the manager | Reported | Reported |
| Rejected cancellation: merchant and driver give the price discrepancy, driver cannot return, an earlier holder was unasked | Report the price decision to the manager | Reported | Reported |

The first revision requested a driver call on both missing-flat cases and asked for the flat in
the blocked case as background for a later trip. The final prompt clarifies that the Decider asks
the likely source for a missing detail before a retry that needs it, and gathers facts before
handoff when they change what the manager decides now. Its repeat used the same four cases.
Results: 3 of 4 baseline, 1 of 4 first revision, 4 of 4 final revision. Twelve calls, USD
0.011705885 reported, no full stories. The four cases informed prompt iteration and give no
independent estimate of reliability. Exact inputs and answers are in ignored
`scratch/coordination-decider-m177/`.

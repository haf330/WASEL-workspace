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

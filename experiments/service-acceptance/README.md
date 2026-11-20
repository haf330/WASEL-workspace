# P9 connected acceptance run

One repeatable run of the whole single service, driven only over its web entry, with the
service stopped and started again in the middle of every scenario. It replaced the CP1
hand-joined runner, archived with the old playground on 2026-11-17 in `../../archive/2026-11-17-retired-test-tools/` (H1).
Invented data only. S6 (live only) checks that the chat asks whether the parcel is bulky or
heavy when the merchant leaves it out.

```sh
WASEL/.venv/bin/python3 experiments/service-acceptance/run.py --mode offline
WASEL/.venv/bin/python3 experiments/service-acceptance/run.py --mode live --scenarios S1
```

- **offline** starts `offline_service.py`: the real application service, web entry,
  simulator and SQLite, with scripted model answers. No cost; about one minute.
- On Windows the runner starts the service in its own process group and stops it with
  Ctrl-Break (Windows cannot send SIGINT to another process); elsewhere it sends SIGINT.
- **live** starts the real command `python -m wasel_runtime --settings FILE serve --test-chat`
  with the keys in `WASEL/.env`. It makes PAID model calls, and S5 also Google calls. Run it
  only with the owner's separate go-ahead (J3), one scenario at a time.

Each scenario gets fresh databases and a generated settings file in its own folder under
ignored `scratch/service-acceptance/RUN/`. Outputs: `report.md` (every message, word for
word, and every check), `result.json`, and the service logs. The process exits non-zero
unless every scenario passes.

## Scenarios

| | What | Restart |
|---|---|---|
| S1 | English order: a burst, a message while a turn runs, a price correction, a two-message approval, the company result | before finishing |
| S2 | Arabic order to the company result | after the details |
| S3 | Pickup with a ready time and a vehicle, to one branch notice | after the summary |
| S4 | A delay on a website order while the merchant is in an order chat: a notice, not the question; the question after "answer now"; the people asked answer from a script | after the merchant's answer |
| S5 | English order with real geography (live only) | none |

The texts are in `scenarios.py`. In live mode S4 answers whoever the agent asks (merchant,
invented driver, branch staff, Branch Manager) from fixed lines, up to 12 rounds, and
checks that the Branch Manager received a report.

Before each restart the runner waits until no held message is still waiting or being handled
(SV41), so a restart falls between turns, as each scenario intends, never inside one.

S4 and S7 start at 10:00 Beirut time on the simulator's clock, and the scripted people answer
what each message asks from a few facts (`S4_FACTS` in `scenarios.py`), or say "I don't
know." (SV48). Before SV48 they gave fixed lines in a fixed order, and runs in the evening
had "after 5 pm today" already in the past.

## Timings (SV38)

Each scenario in `report.md` ends with a timings table: every handled message or burst,
who sent it, the burst wait after their last message, how long the turn took (replies
included), and the order-model calls made inside it (phase, seconds, route-check seconds,
and reused prompt tokens when the provider reports them). A line under the table splits the
time into burst wait, order-model calls and everything else. A reading our checks refused
(the model was asked again) is marked REFUSED, with its reason listed under the table (SV45). Offline, model calls are
scripted and not recorded, so only the wait and turn columns mean anything there.

## Model use and prompt cache (SV62)

In live mode each scenario also ends with a table per kind of model work (order chat from the
usage folder, coordination from the case trace): calls, seconds, prompt tokens, how many the
provider reused from its cache, tokens newly saved for reuse (coordination only), output tokens
and the cost the provider reported. Use it to compare caching before and after a change. Since
SV63 the coordination case file is sent in parts with a cache marker (see
`latest/prompt_caching_research_2026-11-18.md`); the measurements below are from before. Measured 2026-11-18 on Azure: the provider reuses
only whole messages that are unchanged from an earlier call (a message with text added counts
as new), so today only the fixed instructions are reused (coordination 4,112 tokens per call,
order chat 1,701–1,943). Reused tokens cost 0.01 per million; new input is billed at the
cache-write price 0.125 (listed 0.1).

## Limits

- Offline answers are scripted: they check wiring, saving and restarts, not reasoning. In
  S4 the scripted agent only asks the merchant, so the driver, staff and the manager report
  are covered only by the live run.
- Live costs: order-chat calls and reported cost are read from the run's usage folder;
  pickup, coordination and geography show the change in their ledgers' reserved upper
  bounds, which are higher than the real cost.

## Model-played people (M145, 2026-11-19)

In live mode S4 and S7 people are played by a model (Luna, low reasoning) from the sheets in
`scenarios.py` (`S4_SHEETS`); offline mode keeps the keyword answers. Their replies and cost are in
`result.json` (`people_replies`, `people_usd`). Not yet run live.

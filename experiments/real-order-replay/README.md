# Real-order replay (step 1: WASEL's rules on real orders)

Plan: [`latest/real_order_replay_plan.md`](../../latest/real_order_replay_plan.md). Results:
[`latest/real_order_replay_results.md`](../../latest/real_order_replay_results.md).

Real September 2026 order histories are played one step at a time, at their real times, through the
app's own rule code: cases open from delays and the 72-hour clocks, the case agent's quiet watch
runs, due checks fire. Where the rules hand a case to the AI, a stand-in records it and does nothing
else. No model calls, no messages, no cost.

## Files

- `replay.py` — selects the orders (every order with a delay, a cancel request or a 72-hour gap
  while a driver holds it, plus 1,000 random ordinary orders) and replays each in its own simulated
  company and case store. Writes one JSON line per order.
- `score.py` — turns those lines into the seven checks, with 95% ranges and anonymized timelines.
- `test_replay.py` — invented orders with known answers (quiet watch closes on delivery, hands over
  at 48 h, a high-risk delay hands over at once, `Picked Up` + detail `Delayed` opens nothing, a
  plain transfer opens nothing).

## Run

The export holds personal data. Keep it, the converted CSV and per-order results out of both
repositories (`scratch/` is ignored).

```powershell
cd WASEL
uv run pytest ../experiments/real-order-replay -q -p no:cacheprovider
uv run --with openpyxl python -I ../experiments/real-order-replay/to_csv.py <export.xlsx> ../scratch/real-order-replay/data
uv run python ../experiments/real-order-replay/replay.py ../scratch/real-order-replay/data/order_events.csv ../scratch/real-order-replay/results.jsonl --workers 7
cd ..
python -I experiments/real-order-replay/score.py scratch/real-order-replay/results.jsonl scratch/real-order-replay/summary.md
```

`to_csv.py` writes each workbook sheet to a CSV. The full
run of about 15,000 orders takes roughly an hour on 7 workers.

## Assumptions

- One branch with the demo settings' 72-hour late and no-action limits (real limits unknown, T009).
- Clocks are swept the moment they fall due (best case; the hosted sweep interval adds delay).
- Times are moved forward by whole weeks, keeping the Beirut weekday and time of day.
- A cancel the merchant refused cannot be seen in the export, so refused-cancel cases never open.
- Holders: role `Driver` is a person; every other role is a company placeholder.

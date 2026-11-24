# Changes kept while an order is being sent — live check (step 4)

Three invented chats for `latest/order_amendments_in_flight_plan_2026-11-24.md` (AM17-AM20).
Each chat confirms a new order with the free scripted chat of the application tests, so it is
still being sent. The merchant picks Change an order, types her change and picks the order:
the change is kept. Then the real order model takes over and the worker sends the order.

| Chat | What it tests |
|---|---|
| en-created, ar-created | Price change kept; order created; change chat starts with her words; yes sends it |
| en-not-created | Phone change kept; the company refuses the order; one added line, no model call |

Run from the workspace root with the application's Python environment:

```powershell
$env:PYTHONUTF8='1'
WASEL/.venv/Scripts/python.exe experiments/order-being-sent/run.py offline
WASEL/.venv/Scripts/python.exe experiments/order-being-sent/run.py live
```

`offline` uses the scripted model throughout, so the created chats cannot show change lines;
it checks the flow only. `live` has a USD 0.10 cap and its own ledger
`scratch/order-being-sent/paid-calls.db`; an existing live folder stops an accidental repeat.
Results are in `results.md`. Not covered: an unknown result with a real model, Arabizi.

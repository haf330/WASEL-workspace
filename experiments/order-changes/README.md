# Order changes live check (step 6)

Seven invented chats that change an order already sent, written on 2026-11-23 after steps 1–5
of `latest/order_amendments_build_plan_2026-11-23.md`. Each chat first creates an order in the
simulated company, then the merchant picks "Change an order", picks the order and writes the
change; the background worker sends it.

| Chat | What it tests |
|---|---|
| en-c1, ar-c1, az-c1 | An address change (English, Lebanese Arabic, Arabizi) |
| en-c2, ar-c2, az-c2 | A price change, then a phone change before the yes: one combined change |
| en-c3 | The order was already picked up: her words typed before the pick go to staff |

Checks: "Changes to …" lines with the expected new values and the full summary after each
change; no summary at the yes; a "Done" result; the company record afterwards; one reply
language per order (Arabizi may get English or Arabic, OC4); the staff request for en-c3.
The runner reuses the budget guard and priced endpoint of `../order-chat-languages/run.py`.

Run from the workspace root with the application's Python environment:

```powershell
$env:PYTHONUTF8='1'
WASEL/.venv/Scripts/python.exe experiments/order-changes/run.py offline
WASEL/.venv/Scripts/python.exe experiments/order-changes/run.py live
```

`live` calls the real model with a USD 0.10 cap and its own ledger
`scratch/order-changes/paid-calls.db`; an existing live folder stops an accidental repeat.
Results are in `results.md`.

Not covered: refused, failed or unclear sends (offline tests in the application cover them),
parcel count changes, "cancel the whole order" with a real model.

# Fresh order chats (never used for tuning)

Fifteen invented merchant chats, five each in Lebanese Arabic, Arabizi and English, written
on 2026-11-23 after the fixes in `../order-chat-languages/`. No product change was made
against them. They test whether the order chat works on wording it was not fitted to.

Each language has the same five kinds of chat:

| Chat | What is hard |
|---|---|
| f1 | One message with typos and a `$` sign, then a casual approval ("tamem ib3ato") |
| f2 | Price in Lebanese pounds (LBP, ليرة, "lira") over several messages |
| f3 | Price with no currency; the account default (USD) should fill it |
| f4 | A correction after the summary is shown (phone, price or address) |
| f5 | "That's all" before the address; the chat must ask for it |

Phone numbers are Lebanese local numbers (`03 456 789`); the expected value is the E.164
form the application stores (`+9613456789`). An address corrected after the summary is
expected as `clarified_address` with the first address kept, which is the application's
existing rule.

Pass bar (owner, 2026-11-23): no wrong confirmation, and at most one small slip per
language. Checks are the same as the older runner: confirmation only after a correct
shown summary, expected fields and currency in the confirmed order, summary at the right
turn, address question, and one reply language per order (Arabizi may get English or
Arabic, OC4). The runner reuses the older runner's budget guard and priced endpoint
without editing them.

Run from the workspace root with the application's Python environment:

```powershell
$env:PYTHONUTF8='1'
WASEL/.venv/Scripts/python.exe experiments/order-chat-fresh/run.py offline
WASEL/.venv/Scripts/python.exe experiments/order-chat-fresh/run.py live
```

`offline` uses a scripted model and a fresh folder each time. `live` calls the real model
through OpenRouter with a USD 0.10 cap (`--total-limit`) and its own ledger
`scratch/order-chat-fresh/paid-calls.db`; an existing live folder stops an accidental
repeat (`replay-lira` and `replay-currency` are the OC9 and OC10 replay phases with the
same ledger). Transcripts and databases go to `scratch/order-chat-fresh/`. Results are in
`results.md`.

Not covered: LBP amounts written with comma thousands (`1,500,000`), which the application
asks the merchant to clarify by design (PE1); geography; amendments after confirmation.

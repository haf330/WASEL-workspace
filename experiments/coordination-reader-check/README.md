# Confirmation reader live check

`check.py` reads six fixed replies once each with the application's own details-check reader
prompt and schema on the configured coordination model. Invented values only. Usage ledger
and diagnostics go to the output folder; keep it under ignored `scratch/`. Each live run needs
the owner's go-ahead.

```bash
uv run --project WASEL python experiments/coordination-reader-check/check.py scratch/coordination-reader-check/<name>
```

## M100, 2026-11-15 — stopped

App `fe084f8`. The first case failed with `model_input_limit`: rejected outputs are appended
before retries, so the outputs were very long, most likely a repeating unbounded `unconfirmed`
list. Raw outputs were not saved then. Up to USD 0.0431826 was reserved; the actual cost was
not captured.

## M101, 2026-11-15 — 6 of 6 as expected

App `7529e10` (`unconfirmed` capped at four distinct fields), prompt
`coordination-investigation:5b6f6a3cdfa7`, `openai/gpt-6-luna`. Each case took one call, with no
retries or corrections; provider-reported total USD 0.0005984. The R151 staff reply and the R153
driver reply now read `not_confirmed` with the right fields; the confirmed, corrected
(phone 03 555666) and not-addressed controls and a mixed reply read as expected. Raw outputs
are 56–108 characters. Exact reads and raw outputs are in `runs/M101/`. One read per case:
evidence the fix works on these replies, not a reliability score.

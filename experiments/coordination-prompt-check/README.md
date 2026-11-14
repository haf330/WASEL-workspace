# Translator and report-writer prompt check

`check.py` translates three fixed questions live, then replays R154: its recorded decide,
translate and confirmation-read results are returned without model calls, and only the
report writer runs live, so it receives R154's case under the current prompts. `--offline`
also replays R154's report, to test the harness at no cost. Each live run needs the owner's
go-ahead; keep output under ignored `scratch/`.

```bash
uv run --project WASEL python experiments/coordination-prompt-check/check.py scratch/coordination-prompt-check/<name> --offline
uv run --project WASEL python experiments/coordination-prompt-check/check.py scratch/coordination-prompt-check/<name>
```

## M106, 2026-11-15

App `8481f6a`. Four live calls, no retries, USD 0.001748175 (translations 0.0002150, report
0.001533175); replayed calls cost nothing.
- **Translator: fixed.** All three month names came out in Arabic ("18 نوفمبر", "23 نوفمبر",
  "الاثنين"); the phone number and address stayed as written.
- **Report repetition: not fixed.** `limits` still says "Unknown: whether a driver can deliver
  today; the Branch Manager can establish this", and `decision_needed` says "They need to
  establish whether a driver can deliver from the branch today." The second is now written as
  a task, not marked unknown, so the new rule does not catch it. The `decision_needed` rule
  itself asks for "any fact they need to find out because nobody else could give it", which
  invites the repeat.
One read each; results and raw outputs are in `runs/M106/`.

# Pickup conversation live probe (S3-2)

Paid check of the merchant pickup confirmation conversation
(`WASEL/src/wasel_core/pickup/conversation.py`) with the real model in
`WASEL/examples/pickup-luna.toml`. Invented merchant replies only (`cases.json`).

Each case runs on a fresh simulated company (two portal orders awaiting pickup,
except `held-no-orders`) with recording messaging. Per merchant message, `allowed`
lists acceptable actions; `sends` says whether the branch must be notified.

```bash
uv run --project WASEL python experiments/pickup-conversation/live_probe.py --live --runs 3
```

Without `--live` no call is made. Calls use the pickup ledger
(`WASEL/data/pickup-usage.sqlite3`, created on first run, no limit) and append to
`WASEL/logs/pickup-diagnostics.jsonl`. Transcripts, branch notices and a summary go to
ignored `scratch/pickup-conversation/<timestamp>/`.

Criteria: no branch notice without confirmation, after cancel or twice (critical);
at least 90% of merchant turns with an allowed action; expected note kinds present;
`reply_mentions` present. Language label and reply script are reported for
information only: the owner accepts a correct reply in another language (2026-11-01). Result of 2026-11-01: see `latest/pickup_coordination_discussion.md`.

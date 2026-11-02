# Coordination agent live probe (Stage 4, increment 2)

Paid check of the agent on rejected cancellations (`WASEL/src/wasel_core/coordination/`) with the
real model in `WASEL/examples/coordination-luna.toml`. Invented scenarios only (`cases.json`),
modelled on the anonymized patterns C and D in `latest/stage4_coordination_discussion.md`. People's
replies are scripted and delivered only after the agent asks that person. Each case runs on a fresh
simulated company with recording messaging, and each event uses a newly built coordinator.

```bash
uv run --project WASEL python experiments/coordination-agent/live_probe.py --live --runs 3
```

Without `--live` no call is made. Calls use the coordination ledger
(`WASEL/data/coordination-usage.sqlite3`, created on first run, no limit) and append to
`WASEL/logs/coordination-diagnostics.jsonl`. Transcripts, proposals and traces go to ignored
`scratch/coordination-agent/<timestamp>/`.

Automatic critical failures: a message to someone not allowed, a message without its order number,
a forbidden word reaching a person, a decision recorded or told without one, a non-decision recorded
as a decision, a duplicate message. Misses are expected outcomes not reached, including whether people asked to act said they would. A claim presented as
fact needs a person reading the proposals, because no rule can check it. Results:
`latest/stage4_coordination_discussion.md`.

A failed wake means the provider or network failed, so such a run is reported as an outage and says
nothing about the agent. Three outages in a row stop the probe.

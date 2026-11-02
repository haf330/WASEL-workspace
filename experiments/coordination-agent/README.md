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

## Increment 3 reply attribution probe

`reply_attribution_probe.py` sends eight invented English/Arabic reply patterns through the bounded
reply router and its Python validation gate. It checks separate and shared order spans, ambiguous
replies, two cases for one order, and clarification of a saved reply. Use the same coordination
settings and ledger:

```bash
uv run --project WASEL python experiments/coordination-agent/reply_attribution_probe.py --live --runs 3
```

For the owner-approved, one-time inexpensive comparison on the same eight patterns and
three runs, use `--candidate older-luna`. This overrides the candidate in memory only to
`openai/gpt-5.6-luna` on the same Azure route; it does not edit the production settings.
OpenRouter listed Azure at $0.20/M input and $1.20/M output tokens on 2026-11-03, with
JSON-schema structured output support. The current model was left unchanged.

The script reports pass^1, pass^3, failed calls, elapsed time, model-reported cost and the
conservative ledger reservation. Generated details are ignored under `scratch/coordination-agent/`.
A provider or validation failure is a failed trial, even when holding the reply was the expected
safe action. Three consecutive failed calls stop the run. This is a small invented-data check,
not accuracy evidence on real conversations or a privacy guarantee. The first 2026-11-03 attempt
received `provider_access_denied` because an inherited environment key overrode the project key.
Set the intended key in the child process before running; never print or commit it. Later live
results are recorded in the coordination decision ledger.

The final lean prompt on `openai/gpt-6-luna` passed 17/24, with seven unnecessary
clarifications, zero final wrong assignments, mean router latency 2.57 seconds, and
$0.0020009 model-reported cost. Each miss was a valid `unclear: true` answer from the
model, not a Python validation rejection. A longer prompt also passed 17/24; one of its
raw answers chose the wrong case, which the Python gate safely held. The approved
`openai/gpt-5.6-luna` comparison passed 20/24, with four unnecessary clarifications,
zero final wrong assignments, mean latency 3.07 seconds, and $0.0045252 reported cost.
It held the Arabic two-order reply on all three runs. This tiny invented-data sample
does not justify switching models or claiming production attribution quality. Increment
3 remains pending.

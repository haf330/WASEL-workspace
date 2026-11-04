# Coordination agent investigation probe (Stage 4 redesign)

Paid check of whether the agent finds where a problem lies, or only relays statements. Design:
`latest/stage4_investigating_agent_design.md`. The 12 invented scenarios in `cases.json` each have a hidden true
cause. People are played by a model from private fact sheets and reveal facts only when asked; some are vague,
wrong or evasive. A separate model call judges each first proposal against the true cause.

```bash
uv run --project WASEL python experiments/coordination-investigation/live_probe.py --live --runs 3 --label baseline --change "What changed since the last run, and why."
```

Without `--live` no call is made. Calls use the coordination ledger. Results go to ignored
`scratch/coordination-investigation/<timestamp>-<label>/`.

`--reasoning low` runs the same set with that setting, through a temporary settings file in `WASEL/examples/`; delete it
afterwards.

`--agent decision` runs the one-decision agent and `--agent reviewed` adds the reviewer, both on application branch
`stage4-agent-redesign`. Each scenario has an `expected_conclusion` that code checks. `replay_review.py` runs the reviewer over a saved
`results.json` on fixed evidence, without rerunning the agent or people, and cannot send anything back or show per-step timing. Both take `--reviewer-settings` for the reviewer's model, such as
`WASEL/examples/coordination-reviewer-haiku.toml`.

Limits: the scenarios and judge rubric were written by the coding agent, so read the proposals as well as the
scores. Model-played people differ from real ones. `asked_key_question` is a rough word match. The driver or
merchant may also phrase a fact differently across runs.

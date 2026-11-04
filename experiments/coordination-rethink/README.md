# Stage 4 agent rethink: working record

The discussion and experiments behind `latest/stage4_agent_rethink.md`, in order. All data is invented.

- `brief-sol*.md`: what Claude sent the Codex session (`gpt-6-sol`, medium, read-only).
- `sol-round1.md`, `claude-round1.md`, `sol-round2.md`, `sol-round3.md`: the positions, with sources. Claude's round 1 was also sent to Sol as part of round 2.
- `luna/`: prompts and outputs of the frozen-point tests on `gpt-6-luna`, through the Codex CLI, one run per point. `points.json` holds the frozen cases, built by `make_points.py` from R048's ignored results.
  - `run_arms.py`: current prompt, Sol's, Sol's plus a thin list. Outputs in `results/current`, `sol`, `playbook`.
  - `run_steps.py`: fact extraction, next step, "if only this were fixed" conclusion. Outputs in `results/steps`.
  - `run_now.py`: the "what stopped it" conclusion. Outputs in `results/now`.

Run a script with `python3`. `run_arms.py` and `run_steps.py` skip outputs that already exist, and `run_now.py` overwrites `results/now`. These calls use the Codex login, not OpenRouter, so they are
not in the coordination ledger or `experiments/coordination-runs/`.

Limits: single runs, frozen points, read by the people who wrote the prompts. Experiments only: nothing here is product behaviour.

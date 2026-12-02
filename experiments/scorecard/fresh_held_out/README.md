# Fresh held-out stories (evaluation 2)

Ten stories written by Moustafa on 2026-11-30 from owner-approved outlines, for evaluation 2 of
the course claim (`latest/benchmark_dataset.md`, "Evaluation protocol for the course claim").

**Do not read these files while tuning the case agent, and do not play them on the case agent
before evaluation 2.** They are kept here, not in the app's stories folder, so they never enter
`--stories tuning`. Each was checked by one baseline A play only (no agent model).

Play them at evaluation 2 with:

```sh
uv run python -m wasel_runtime.evaluation final --live --story-folder ../experiments/scorecard/fresh_held_out --stories all --tries 1 --parallel 11
```

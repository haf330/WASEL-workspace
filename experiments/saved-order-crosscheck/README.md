# Saved-order cross-check experiment

Does reading WASEL's saved confirmed order, beside the company record, help the coordination
agent? Four invented story sheets carry a `saved_order`; the app's scorecard plays them with
the experiment switch off or on (off by default; nothing in production reads it).

```sh
cd WASEL
uv run python -m wasel_runtime.evaluation run --stories all --tries 2 --live --allow-draft \
  --story-folder ../experiments/saved-order-crosscheck/stories --output ../scratch/saved-order-crosscheck/off
uv run python -m wasel_runtime.evaluation run --stories all --tries 2 --live --allow-draft \
  --story-folder ../experiments/saved-order-crosscheck/stories --saved-order --output ../scratch/saved-order-crosscheck/on
cd .. && python experiments/saved-order-crosscheck/extract.py scratch/saved-order-crosscheck <out folder>
```

Paid: about USD 0.01–0.02 per try. Results of 2026-11-25:
`experiments/scorecard/runs/2026-11-25-saved-order-crosscheck/results.md`.

A sheet with `"submitted": null` gives the company no first-submitted copy. The sheets are
drafts (`approved: false`); their endings are not owner-approved scorecard stories.

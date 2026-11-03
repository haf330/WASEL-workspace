# Coordination agent run versions

Owner decision M53, 2026-11-03: test runs are versioned, and each version carries a brief explanation of its result.

`run_records.py` is called by `experiments/coordination-investigation/live_probe.py` and
`experiments/coordination-agent/live_probe.py`. A live run must pass `--change`, saying what changed and why. Before
the first paid call it saves `runs/R###-label/manifest.json`, so a crashed run is on record too. It holds both
commits and changed files, full settings, model and reasoning, version names and fingerprints for prompts, settings
and test set, and the scenarios and repeats. `prompts/` keeps an exact copy of each prompt version. `log.md` is
generated from the manifests.

After reading the results, write the explanation. It says what the result means, not just the scores:

```bash
python experiments/coordination-runs/run_records.py explain R006 "What the result means."
```

```bash
python experiments/coordination-runs/run_records.py check
```

`check` fails while a run has no explanation, so run it before committing.

Working rules: change one thing per comparison where possible; compare scores only on the same test version; a gap of
a few cases in 36 runs can be chance. Full transcripts stay in ignored `scratch/`, which means they can be lost; the
manifests and log are the lasting record. The fingerprint cannot detect a provider silently changing a model.

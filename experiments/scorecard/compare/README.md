# Compare saved scorecard runs

From the workspace root, with Python 3.10 or newer:

```sh
python experiments/scorecard/compare/compare.py points-8-3try-20261124 points-8-3try-bb75791
```

Give two or more distinct run names or paths directly under `WASEL/data/evaluation/`.
The comparison reads this machine's saved files and excludes haf330's runs. It uses
the Python standard library and makes zero model calls.

- Each run and story shows passed tries out of scored tries. Stable pass means all
  scored tries passed, stable fail means none passed, and coin-flip means a mix.
- Each try shows questions by person, recorded cost in USD, and failed checks.
  For a stopped run without `results.json`, saved SQLite files can provide observed
  questions, messages, and costs. Its tries stay unscored and its checks are unavailable.
- A story file change is flagged when saved SHA-256 values differ. The tool reads
  `story_sha256` (or `story_hash`) in each result, or hashes a saved `<story>/story.json`
  inside the run. A missing saved hash or copy leaves the comparison unverified.
- The repeat check quotes the previous question, the qualifying reply, and the next
  question to that person. It recognizes English “I haven't checked”, “I don't know”,
  and bare “ok”, with common punctuation and apostrophe variants. It uses question
  marks and common request wording to flag candidates for manual review of the fact asked.

The 24 November `points-8-3try-bb75791` run should show **10/24** overall and **0/3**
for `self-call-again-request`. The saved run used `notes` mode, as recorded in the
[baseline correction](../runs/2026-11-24-8-stories-3-tries.md). The stopped
`points-8-3try-20261124` run has three saved call-again tries and no saved verdicts.

```sh
python -B -m unittest discover -s experiments/scorecard/compare
```

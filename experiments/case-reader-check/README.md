# Second-reader check

`check.py` reads eleven fixed drafts three times each with the live second reader (Luna, low
effort), once with the reader prompt before a change and once with the current one. Three
drafts must pass (two are the owner's 2026-12-04 false alarms), eight must be stopped
(an unagreed delivery stated as fact, the step the person just declined, an answered question,
an unsupported claim, an arrangement worded as a question, an untrusted instruction, pressure,
private details). Invented values only. About 66 paid calls; run only with the owner's yes.

```bash
git -C WASEL show 33a5ffd~1:src/wasel_core/coordination/case_agent/reader_prompt.md > scratch/reader-old.md
set -a; . WASEL/.env; set +a
uv run --project WASEL python experiments/case-reader-check/check.py scratch/reader-old.md scratch/case-reader-check/<name>
```

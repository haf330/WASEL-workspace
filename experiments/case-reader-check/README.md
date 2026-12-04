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

## Run 1, 2026-12-04: new line undone

Old prompt (before app `33a5ffd`) against the new one, 11 drafts × 3 reads each, Luna low.
Old: 32 of 33 right (one "which number did you call?" read as already answered). New: 26 of
33: it let "Could you deliver after 5 today?", just after the driver declined that, through 2
of 3 times; blocked the call-after-5 draft 3 of 3 (does_not_fit); and blocked the plain question
2 of 3. The old prompt passed both of the owner's false alarms 3 of 3 here, so those live blocks
were one-off reads, not a steady rule problem. The reader line was undone (app `dd7dbf5`).
Results are in ignored `scratch/case-reader-check/run1/`.

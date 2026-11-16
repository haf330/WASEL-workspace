# CP1 connected offline acceptance checkpoint

This runner connects the existing playground composition to the application front door,
order task, intake turn, confirmation archive, background worker, simulator, reconciliation
and read-only history viewer. It is an offline acceptance checkpoint, not a new product feature.

From the workspace root, use a Python environment with the application's locked dependencies:

```sh
WASEL/.venv/bin/python experiments/acceptance-checkpoint/offline_checkpoint.py
```

If the environment lives elsewhere, substitute that environment's Python executable. The
default output is a new UUID directory under ignored `scratch/acceptance-checkpoint/`.
For a named run, pass `--output scratch/acceptance-checkpoint/NEW_RUN_NAME`. An existing output
directory is refused, preserving its data. Do not put generated databases/reports in tracked
paths. The `--phase` and `--scenario` options are internal child-process controls.

Two scenarios (`normal`, `lost_reply`) each run four sequential fresh Python processes:

1. Collect an invented order, finish collection, record its summary, correct the name and
   record the new summary. Verify no creation, permanent confirmation archive or job yet.
2. Reopen the same active topic/order after process exit, confirm the corrected summary,
   close the merchant task and queue one background job. Verify the immutable archive has
   both summary identities/texts, original/corrected values, correction source and exact approval.
3. Reopen the queued job, run background checks and initial simulated submission, record its
   outcome/notice, then run a second worker tick. The simulator must contain exactly one order.
4. Reopen again. For `lost_reply`, run the existing saved-unknown reconciliation. Read retained
   history and load the real viewer page over ephemeral localhost HTTP. Check exact evidence,
   initial/later outcome separation, one original dispatch, unchanged archive, closed task,
   merchant isolation and unchanged database bytes on reads. Reopened finished worker must
   resend neither creation nor notice.

The exact invented messages are constants in `offline_checkpoint.py`. `result.json` contains
phase process IDs, named checks, summary/reference correlations and explicit limits;
`transcript.jsonl` records the invented front-door exchange. Artifacts stay ignored. A failed
child stops the run and writes `failure.txt`; no partial run is labelled passed. Create a new
output directory to repeat a complete run.

## Offline boundaries and limits

`ScriptedEndpoint` handles only the fixed messages. It has no provider client and loads no
credentials. External TCP destinations and external DNS lookup through `getaddrinfo` are
refused; local viewer HTTP is allowed. The runner deliberately uses the existing
`intake_only=True` background profile: semantic review is disabled by application code.
Unexpected semantic-review requests fail instead of receiving a fabricated audit. Geography
is the composition's supplied unresolved result; company rules/account authority are fixtures.
Messages are recorded locally. There are no paid models, Google calls, real company calls
or real merchant deliveries.

The checkpoint establishes connected state/evidence behavior for these two fixed scenarios.
It does not establish natural-language understanding, semantic-review quality, geographic
accuracy, real channel delivery, Talabetak API compatibility, real authentication/retention,
concurrent multi-host operation, automatic production deployment or production readiness.
It does not extend coordination, observability, batch intake or amendments.

## Verification

```sh
PYTHONPATH=WASEL/src WASEL/.venv/bin/python -m pytest -q \
  experiments/acceptance-checkpoint experiments/intake-playground
WASEL/.venv/bin/ruff check experiments/acceptance-checkpoint
WASEL/.venv/bin/ruff format --check experiments/acceptance-checkpoint
```

Local loopback sockets must be available for the viewer HTTP checks. No external services
are needed. Tests include the connected runner, refusal of external TCP/DNS access, preservation
of existing output, rejection of unknown scripted messages and explicit semantic-review refusal.
See [the recorded CP1 result](checkpoint_2026-11-16.md).

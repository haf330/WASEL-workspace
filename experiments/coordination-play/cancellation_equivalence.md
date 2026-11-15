# Offline cancellation equivalence

D2a adds `cancellation_equivalence.py` for the owner's M83 proof. It imports the
existing 12-point builder and the scripted report path in the application tests.
No provider calls or credentials are used. Run each command in a fresh process
from the workspace root, with the application's existing environment:

```bash
WASEL/.venv/bin/python experiments/coordination-play/cancellation_equivalence.py capture scratch/coordination-delay-d2a/baseline
# Make the increment, then capture to a new path.
WASEL/.venv/bin/python experiments/coordination-play/cancellation_equivalence.py capture scratch/coordination-delay-d2a/after
WASEL/.venv/bin/python experiments/coordination-play/cancellation_equivalence.py compare scratch/coordination-delay-d2a/baseline scratch/coordination-delay-d2a/after
```

Keep generated state and payloads in ignored scratch, never in this experiment
folder. Capture refuses an existing output directory. Preserve the original
baseline when continuing to D3 and D4.

Each payload includes the 12 final decide inputs, actual system/user messages and
schemas from every scripted call along those paths, current prompt/schema
registries, and one reached `write_report` input. Metadata records the Git heads
separately. A head alone does not describe uncommitted source changes.

The capture controls fixture UUID generation before importing the application and
fixes the simulator's starting time. Clock advances from the stories still apply.
These controls affect only the capture process. Compare requires the raw parsed
payloads to be identical: it does not mask meaningful values, wording, schemas,
questions or timestamps inside people's messages. It is stricter than comparing
with random IDs and clock values removed. A difference writes `differences.diff`
and exits with status 1. Inspect and obtain owner approval before the next increment.
The broad registry comparison can also identify newly added unused prompt/schema
entries; distinguish those from actual cancellation inputs when reviewing a diff.

D2a evidence (2026-11-14): the pre-edit baseline at application `77d0bb5` matched
all 12 points, captured calls, prompts/schemas and one report after the fix. Its
`payload.json` SHA-256 is
`a5ff213aa0145c93da70e14d5559528665b546b1f7668f4b3fa843d24b1eb47f`.
The baseline is `scratch/coordination-delay-d2a/baseline`; the final comparison is
`scratch/coordination-delay-d2a/verified-after`. A negative control that changed a
merchant's opening words correctly failed the comparison.

These are scripted mechanics and input-equivalence checks. They do not establish
model reasoning quality. The 36-call regression and each live play still need
separate owner authorization.

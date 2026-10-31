# Candidate-first geographic probe

This is an exploratory script, not WASEL resolver behavior. It searches the local
partial test reference for exact normalized phrases in area, route-name and old-city
fields. Its simple ranking and five-candidate cap are experimental. It uses normal
service records only and does not determine service type, validate assignments,
handle spelling variations, or establish geographic truth. Context-only matches can
crowd out better candidates.

Use WASEL's configured Python environment and local test reference:

```sh
python experiments/candidate-first/probe.py --case marj
python -m pytest -q experiments/candidate-first/test_probe.py
```

To make paid calls with invented location examples, existing WASEL credentials, and
the existing geographic usage ledger and limits, explicitly add `--live`. This sends
the selected address and company-test candidate names to Google and the model. The
output includes provider findings; do not commit output, credentials or local routing
data. It is bounded to one optional follow-up and two model turns. An invalid action
or provider error is reported as such, not treated as an assignment.

The three cases demonstrate retrieval, not a representative accuracy evaluation.
The company-reference file is private and not supplied by this experiment. The local
configuration describes it as a partial test reference, not a validated map.

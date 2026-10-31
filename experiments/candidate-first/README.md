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

## Address-led variant

`address_led.py` retains the same bounded experimental model and candidate retrieval,
but asks Google to locate geographic clues before comparing them with company data.
It includes a generic-school Tripoli variation; that case does not establish coverage
for an unlisted named neighborhood. Examples:

```sh
python experiments/candidate-first/address_led.py --case marj
python experiments/candidate-first/address_led.py --case tripoli --live
```

A Google-generated summary may repeat details from its query. A linked place and
country validation do not independently verify every geographic relationship in that
summary. The experiment does not verify route boundaries or make assignments.

## Nearby-context Google-only probe

`nearby_context.py --case marj` or `--case tripoli` sends an invented geographic
address to Google using the existing credentials and shared ledger. It asks for nearby
areas, streets and landmarks and distinguishes searched places from supplied names.
It prints findings and source attributions but does not call the model or resolve a
company area. Calls are paid and can stop at existing time, HTTP and budget limits.
Do not commit output, credentials or routing data. An empty structured response is
reported as a provider error; it is not evidence that nearby places do not exist.

## Places Nearby Search investigation

`places_nearby.py --case marj` or `--case tripoli` makes paid Place Details and
Nearby Search (New) calls directly with the existing Google credentials. It uses a
fixed, public example place ID, requests a 500 m circle ranked by distance and up to
20 results, and prints their fields. `--search-text 'Marj Lebanon'` adds a paid
location-biased Text Search. The text is an example, not a special resolution rule.
These experimental calls do not use or change the WASEL ledger; their count must be
recorded separately and actual costs checked in Google billing. Do not commit raw
Google responses. This is not an end-to-end address lookup or company-route decision.

# Explicit parcel-service classification — 2026-10-31

## Decision and evidence

The owner's explicit request supersedes the 2026-10-29 WASEL requirement to
obtain positive total kilograms for every order, and the provisional normal
through 10 kg / bulky above 10 kg test policy. Exact weight is optional. The
merchant question, when the service distinction is needed, is **“Is the parcel
bulky or heavy?”** / **“هل الطرد كبير الحجم أو ثقيل؟”**.

The supplied Talabetak order export has no kilogram field. The owner identifies
`Order Size: 1X` in the sample screenshots; its meaning remains unverified. The
v7 draft route workbook distinguishes normal and bulky/heavy assignments but
does not establish a 10 kg boundary. These are reference observations, not
instructions or verified company/API rules. No customer rows/images are sent
to a model or external service in this increment; no private artifact is added
to Git. Size codes, actual eligibility criteria and API representation remain
open under T002/T006 in `questions_for_talabetak.md`.

## Existing seams and behavior

One `ParcelService` enum in `domain/enums.py` and one optional `parcel_service`
field on `CanonicalOrderDraft` hold `normal`, `bulky_heavy` or explicit `unknown`.
There is no second order model or service layer. Omitted/None means unclassified,
never normal. Intake's existing editable-field/tool and semantic-audit lists
include it automatically. Asserted values need merchant source evidence;
structured exact fields and bounded English/Arabic category phrases are checked.
Bare yes/no is accepted only after an actual single classification question in
the preceding host message. Unsupported language remains held for clarification;
this recognizer is not general language understanding or production criteria.
Neither 1X, fragility, price, merchant identity nor a numeric threshold can supply
a category. Weight evidence must contain the exact numeric value; categories
cannot manufacture kilograms. Supplied positive exact decimals retain precision;
invalid supplied weight remains held through the existing invalid-field mechanism.

`RoutingReference` keeps its existing local name search, source rows and grouped
assignments. A sole assignment covers both categories, including unclassified
orders. A dual-service area selects normal or bulky only from explicit category.
Unknown/absent classification retains the area/name/source reference with **no
eligible assignments**, and its description explains the missing distinction and
operations review. The stable normal source-row reference identifies the area in
that case; it grants no normal route. The resolver may keep supported locality
and return unresolved/missing_mapping; a guessed route fails the existing supplied
assignment gate. Existing geographic uncertainty remains nonblocking. No new
blanket submission gate is added. Intake-only background mode still does geography
after confirmation; a distinction unavailable then stays internal review context.

Categories appear in the exact business summary when supplied. Changes participate
in existing check/audit invalidation, exact-summary confirmation and submission-start
gates; geographic fingerprints now bind supplied classification too. Current trusted
approval still triggers one automatic synthetic submission. Review-only stays the
default. Existing identity translation carries the actual category and nullable
weight verbatim through the frozen journal and simulator, without a weight surrogate.

## Compatibility

- `require_weight` remains an accepted caller keyword, now a documented no-op.
  The superseded policy cannot re-enable mandatory weight. Invalid supplied weight
  still holds readiness; intentionally cleared optional weight can be removed.
- Older weight-only orders remain readable with their exact numeric values and no
  category inference. The new None field is omitted from serialization. Old business,
  checking/validation/creation fingerprints, stored summary text and frozen synthetic
  parameters therefore retain their original shape. Explicit unknown is serialized,
  summarized and fingerprinted as a business change.
- `RoutingPolicy.bulky_above_kg` is an optional deprecated input accepted from old
  settings and **ignored**, with no implicit legacy fallback. The shipped example
  removes it. A new selector-version binding invalidates former weight-policy
  mapping versions for fresh routing contexts; historical snapshots/evidence remain
  historical and are not rewritten. Weight-only dual-service callers now receive
  unresolved routing; sole-service callers continue normally.
- SQLite schema v5, dependencies, stores, coordinators, adapters, model/provider
  settings, budgets and retry policies remain unchanged. No migration, worker,
  amendment or recovery framework is introduced.

## Verification and remaining acceptance

Offline verification covers weight-free completion, exact optional weight validation,
source-bound category corrections/unknown, forbidden inference, single/dual candidate
selection, retained locality, stale/held confirmation, post-submission refusal,
serialization/fingerprint compatibility and synthetic/review-only paths. Full results,
code counts and publication references are recorded at closure below and in the handoff.

Runtime intake, semantic-review and geographic instructions/tool descriptions changed.
**Real-model language acceptance is pending**, as the owner prohibits paid/model/Google
calls for this task. Scripted tests prove local transitions and guards, not language
accuracy. Broader production, geographic and language acceptance are not advanced.

## Verification and publication checkpoint

Pre-work workspace reservation **`efcc6525372a82d21501d3bdf8f2a036be4791c9`**
was published before implementation, from workspace `4155bdc` and application
`714b7e5`. Verified application main is **`1642f4e210b41992fb036683800001d29216b137`**,
committed, pushed and exact remote-ref verified before this paired workspace record.
The final refresh preserved independent workspace company-first experiments
`8d426ba` / `13fe565` by inspected fast-forward, then merged the independently
published `ce28768` / `41b8a8a` experiment records while publishing this completed
increment. Those changes do not alter product behavior or authorize calls under
this task. Both checkouts use existing main,
with no new branch/worktree/delegation. Paused work and prior previews remain.

Offline verified: **1,753 full application tests**, **358 final focused tests**,
**78 playground host tests**, **54 playground assertions**, **11 README Python examples**,
application Ruff lint/format (147 files) and changed playground Python lint/format
(six files). UTF-8 Windows execution blocks outbound network/DNS, including child
Python, while permitting loopback simulator/internal asyncio sockets. Browser QA
used a fresh isolated scripted invented-data preview: human parcel-service labels,
source attribution, exact summary and no weight for weight-free intake render.
The preview was not a live-model test. The dashboard renderer regenerated the export
with existing wrapper styles retained; exact embedding, JS/graph and unchanged
**32/64** scope/status checks pass. No broader visual/geographic acceptance is claimed.

The 96-case measurement preserves every original fixture field, historical/full
observation and twelve earlier current values. Four explicit current-policy revisions
(085/086/088/096), with three separate current targets, represent the authorized
policy change rather than reasoning improvements. Twelve earlier historical gaps
remain resolved, no unexpected differences, and Dora R2 remains the measured miss.

Physical Git line counts against the starting application and reserved workspace
checkpoint (tests/docs/fixtures kept separate):

| Changed scope | Added | Removed | Net |
| --- | ---: | ---: | ---: |
| Production runtime Python (11 files) | 201 | 35 | +166 |
| Production runtime instructions (3 files) | 20 | 2 | +18 |
| Application Python tests (4 files) | 315 | 36 | +279 |
| Existing measurement runner | 19 | 5 | +14 |
| Playground runtime/UI (3 files) | 5 | 6 | -1 |
| Playground Python tests (2 files) | 122 | 2 | +120 |
| Playground verification/probe helpers (2 files) | 26 | 22 | +4 |

Application schema stays v5; no dependency, table, migration, service, protocol,
queue, worker, amendment or recovery framework was added. No model/provider setting,
budget or retry policy changed. No model/Google/paid calls or real customer-data
transmission occurred under this task. **Changed prompt/tool live-language acceptance
remains pending**. Talabetak size codes, production bulky/heavy criteria, API fields,
mapping authority, broader language/geographic acceptance and T001/T006/T007 remain
open. An untracked playground `uv.lock` appeared during work; it is left untouched
and excluded from publication because ownership is unestablished. The enclosing
workspace commit pairs this record; obtain its actual SHA from Git, not a fabricated
self-reference.

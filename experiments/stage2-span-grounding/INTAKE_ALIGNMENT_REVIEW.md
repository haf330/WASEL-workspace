# Intake alignment review — 28 October 2026

Current reviewed application: `446180dc81181e2f1e464d9a3319ceb3925b3561`, fetched
from `codex/single-order-intake`. Both original findings first observed at
`6c8c7846b06d0df1ea87246a90de02e2abeefd29` still reproduce. See the
[independent reconciliation review and acceptance matrix](INTAKE_RECONCILIATION_REVIEW.md)
for the current owner comparison, 25 application regressions, 21 independent
assertions and explicit limitations. Application main remains `03fb2e6`; this
checkout remains unchanged at `ecb8765`. Workspace main is `c3ab2a4`.

## Reservation relationship and owner's direction

The reservation is associated with the same Stage 2 intake/checking/review work
and starts from workspace main containing the preserved experiment. Preservation
commit `a5f9064` is an ancestor of reservation `891d4e5`; the preserved experiment
has no changes between that preservation commit and current shared main.

The initial reservation did not declare a software dependency on the experiment,
a Makeen reproduction or acknowledgment of the later plan `16d2613`. The application
implements its own `Evidence` / `Change` / `Proposal` / `Intake` classes and does
not import workspace experiment code. No explicit Makeen/plan reference was found
in its intake source, instructions, connected tests or product guide at this SHA.
That is a provenance/documentation observation, not proof of what its author read.

There is no reservation conflict requiring a takeover: the work does not delete,
replace or invalidate our preserved experiment or plan. The owner clarified that
no escalation is needed when the reservation does not hurt those artifacts.
Keep the existing implementation owner and this chat's independent review role.
No negotiation request, repository comment/issue, PR or message to another chat
was sent. No automatic monitor was created.

During this review, the implementation owner published
[`6c7e289`](https://github.com/haf330/WASEL-workspace/commit/6c7e289ab9b229bf1d980a97b866e459438f1a0c).
It explicitly acknowledges plan `16d2613`, says it was not reconciled in the
pre-implementation record, and commits to a criterion-by-criterion comparison of
code/tests, proposals and gaps. This is actual recorded acknowledgment, not proof
that every recommendation is implemented. The criterion comparison is now
published at workspace `dcfd205`, superseding its earlier pending status. It
acknowledges the source-normalization/scale, negation and reply-metadata gap
categories without disposing of these exact named probes. Neither original
finding is fixed or waived at the refreshed application SHA. No negotiation or
escalation is needed.

## Research boundary

The primary [Makeen paper](https://aclanthology.org/2026.arabicnlp-sharedtasks.211/)
describes Arabic function calling with extracted-span grounding and data-centric
evaluation. This supports investigating grounded arguments; it does not validate
WASEL's extractor, business rules or clarification/confirmation behavior. The
abstract was verified; the PDF could not be retrieved through the web reader.
Full-methodology reproduction and domain transfer remain unverified. Our 15-slot
dual representation and workflow gates are WASEL experiment/product choices, not
claims that every detail comes from that paper.

## Existing alignment

The published implementation keeps an exact quoted excerpt and source ID beside
proposed normalized values, validates source membership, applies code-owned
canonical validation, preserves independent valid updates and invalid-correction
holds, and provides automatic readiness, address clarification and current-summary
review gates. It retains the one proposal operation and stable acknowledgements.
Its guide explicitly separates a few live wiring probes from held-out language
accuracy. These are aligned directions; no need to duplicate their implementation.

## Two reproduced validation gaps for normal review

Using only the preserved synthetic messages, a read-only export of application
`446180d` and no extractor/network calls (the same results as `6c8c784`):

| Probe | Observed result | Follow-up before claiming source-grounded intake |
| --- | --- | --- |
| Existing `c06` reference control | `ready_for_checking`, as expected | Establishes that the adapter/control works before mutations. |
| `c06`: proposal price changed to `999`, still citing the actual `18.4500` source | `ready_for_checking` with price `999` | Check supported normalized numeric values against their cited source; type/range validation alone cannot establish this correspondence. |
| `r06`: fragility quote clipped from the negated phrase to `قابل للكسر`, proposed `true` | `ready_for_checking` with `fragile=true`, whereas reference is `false` | Preserve/check negation boundaries and treat unsupported/ambiguous interpretation as a hold. |

Relevant code: [`Intake.check_evidence` and normalization](https://github.com/haf330/WASEL/blob/446180dc81181e2f1e464d9a3319ceb3925b3561/src/wasel_core/intake/state.py).
The exact substring check and canonical type validation are separate checks;
neither currently connects the normalized price/fragility to the full source
meaning. These are deliberately supplied bad proposals, not observed LLM failures
or an extraction error rate. They are ordinary pre-integration review findings,
not a reason to transfer ownership or discard the experiment.

Reply metadata is also absent from the current message/proposal interface; the
preserved experiment's actual `reply_to_message_id` checks therefore need explicit
adoption or a documented limitation. No claim of that path working is made here.
The companion matrix now distinguishes verified correction/review transitions
from unimplemented same-message chain/reply/negation mechanisms. This remains a
bounded review; reference replay is not natural-language extraction evidence.

## Reproduce the review

From the workspace, export the reviewed source into ignored scratch without
switching the application checkout:

```powershell
git -C WASEL archive --format=zip --output=../scratch/stage2-span-grounding/intake-446180d-review.zip 446180dc81181e2f1e464d9a3319ceb3925b3561 src
Expand-Archive -LiteralPath scratch/stage2-span-grounding/intake-446180d-review.zip -DestinationPath scratch/stage2-span-grounding/intake-446180d-review
python -B experiments/stage2-span-grounding/review_intake_alignment.py --application-src scratch/stage2-span-grounding/intake-446180d-review/src
```

Use the existing application development environment. The script rejects network
connections/DNS and prints only case IDs, status and relevant scalar values.
Expected at this reviewed SHA: one successful control and two unsafe-ready
mutations, **exit code 1**. Exit 0 on later code means only that these probes found
no unsafe handoff, not general extraction accuracy. No new merchant conversations
were generated and no application file changed.

Preserve these findings as independent-review input. The owner's published
comparison acknowledges the gap categories; adopted/deferred status is no longer
wholly pending. The matrix records the narrower supported behavior, unresolved
mechanisms and superseded approval deferral. Corresponding code and regression
evidence are still required before either original finding closes. The separate
strict-float decoder fix is independently verified; it fixes neither finding.
The reservation is clear to continue, with no escalation or message to another chat.

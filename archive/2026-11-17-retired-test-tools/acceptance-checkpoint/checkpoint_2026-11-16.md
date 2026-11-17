# CP1 result — 2026-11-16

**Passed within the stated offline scope.** Application `4c5cd08`, workspace starting
`5717dd1`, published intention/reservation `db5132a`. No application edits were needed.

Command from the workspace root:

```sh
WASEL/.venv/bin/python experiments/acceptance-checkpoint/offline_checkpoint.py \
  --output scratch/acceptance-checkpoint/cp1-verified
```

Generated evidence: ignored `scratch/acceptance-checkpoint/cp1-verified/result.json`, phase
JSON, transcript and SQLite files. The shared runner reproduces the checks with new IDs/times;
this note records the verified outcome without publishing runtime databases.

| Scenario | Initial saved result | Later recorded lookup | Simulator order count | Fresh processes | Checks |
| --- | --- | --- | --- | --- | --- |
| Normal | accepted | not needed / not run | 1 | 4 | 48 |
| Lost reply | unknown | found, applied to local case | 1 | 4 | 50 |

Total: 98 named checks across eight fresh processes and ten scripted response generations.
Zero live model calls, Google calls or real company/channel calls. Both paths use the current
collection-only background composition, supplied unresolved geography and recording messaging.

Exact invented merchant messages, in order:

1. `Order for Checkpoint Customer, +12025550123, Invented Area Alpha, building A. Price 12.30 USD, 1 parcel.`
2. `That is all the order details.`
3. `Correct the customer name to Revised Checkpoint Customer.`
4. After process restart: `Yes, I confirm this corrected summary.`

The same topic and internal order identity survived restart. Correction created a new summary
identity. Confirmation retained both exact summaries, original/corrected values, supporting
source texts/times and the exact approval correlated to the corrected summary. Task closure
removed active state but preserved the archive before background processing. One queued job
survived into a fresh worker process. Creation used the corrected confirmed input. Repeated
worker ticks and another restart did not create another order or resend the outcome notice.

The final process read the real history viewer over localhost HTTP. Initial submission linked
to the archived approval. In the lost-reply case, the initial `unknown` stayed unchanged while
a separate `found` lookup was recorded and applied. The immutable archive stayed identical.
The viewer contained both exact summaries, approval and correction source. Reads preserved
database bytes, the other merchant scope listed nothing, and exactly one original dispatch
attempt remained. Local response cache policy was `no-store`.

Fresh verification also passes: 2,231 application tests, 102 combined playground/checkpoint
tests (97 existing plus five new), application/scoped-runner Ruff checks and formatting,
and all 11 README examples.

## Findings and limits

No application defect was demonstrated in these two scenarios. An initial harness assertion
expected semantic audits in collection-only mode; source inspection confirmed that the current
`intake_only=True` profile intentionally disables them (`wasel_runtime/intake_turn.py`). The
runner was corrected to check and report that boundary. An earlier local run was blocked at
HTTP bind by sandbox socket restrictions; the complete run above used loopback permission.
Neither earlier partial run is counted as passing evidence.

The ten scripted responses are fixed interpretations, not live model evidence. Semantic review,
model reasoning quality, actual geographic resolution and real message delivery were not
verified. There is no production acceptance, real authentication/retention approval or
Talabetak compatibility claim. The checkpoint is deliberately limited to the two connected
synthetic single-order paths; it is not a full-system or exhaustive failure campaign.

The production README and all three living documents were reviewed. This workspace-only
runner changes no product behavior, setup or supported command, so the product README needs
no edit. Playground documentation now points to CP1 and corrects its stale no-history-UI line.
Dashboard statuses/totals stay 46/79: this checkpoint supplies evidence, not another feature.

## Talabetak sequencing recommendation

Define the operations and guarantees WASEL needs from the existing internal ports, then
review them with Talabetak against its actual capabilities. Agree schemas, identity/permission
rules, failure meanings, timeout/correlation behavior, limits and test access before building
the company-specific adapter. Continue company-independent work against the simulator where
its assumptions are explicit. Revise WASEL workflows if a required guarantee is unsupported;
our internal port does not establish that the company offers the same operation.

This is a planning recommendation in response to the owner's question, not an agreed external
contract or a new authorization to build/contact Talabetak. Existing T001–T009 remain open.

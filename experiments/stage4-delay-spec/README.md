# Stage 4 delay triggers: offline specification

Scope: invented order timelines, pure Python, no model calls, services, application imports, schema changes, or production behavior. Base reviewed: application `48749e7` on `main`; workspace `9f5a81d` before the intention checkpoint. haf330 owns the active `stage4-agent-redesign` branch and coordination code. Run from the workspace root:

```text
python -m unittest discover -s experiments/stage4-delay-spec -v
```

`reference.py` is an executable **oracle for decided behavior and explicit holds**, not a drop-in trigger runner. The caller supplies the UTC clock, the complete authoritative timeline, branch limits, a set of already consumed trigger keys, and case state. It returns candidates and issues; `route` returns open/wake actions plus a copied state. The test suite uses only invented orders.

## Behavior matrix

| Input or event | Accepted rule | Oracle result / test |
|---|---|---|
| First or later `Delay` step | M6: every one triggers; M42: act immediately. | One stable order/sequence/reference key per step, including the first; duplicate feed, poll, and restart do not repeat it. No quiet-hour hold for a `Delay` step. |
| Late threshold | M7: first registration in any branch + delivery branch limit; M8 default 72 hours. | Exact UTC boundary, before/at 72 hours; a transfer does not substitute the current branch's limit. |
| No-action threshold | M8: newest step time + current step branch limit; reset on each new step. | A transfer changes the step and its branch limit. A previously fired episode followed by another step is labelled `needs_rearm_decision` and held. |
| Trigger while case open / after closure | M41 narrows M9: wake and record in the open case / open a new case. | `route` makes one case per order at a time. Closure is an explicit caller input; it is never inferred from a step. |
| Missing registration or delivery branch | M44: skip and log late; continue no-action. | `late_skipped_missing_registration_or_delivery_branch`; no-action still evaluated when its own inputs exist. |
| Clock ends 21:00–08:00 Lebanon | M42: fire next day. | `defer_next_day` gives no invented wake instant. An explicitly supplied next-day release can make it ready outside the quiet window. Spring and autumn DST tests use explicit UTC clocks. 21:00 defers; 08:00 is outside the interval. |
| Missing or conflicting step identity/time, non-monotone sequence times | No accepted fallback; no guessed clock. | Hold all affected trigger evaluation and report an issue. An exact duplicate event collapses. |
| Missing current branch / unconfigured branch limits | M8 accepts 72-hour defaults for an unconfigured branch; no missing-branch fallback is accepted. | Missing current branch holds no-action. A named branch with no override uses 72 hours. Late remains independent. |
| Manager decision names nobody | M43: find a reliable person or ask manager. | Outside scanner; an agent/contact integration test is needed later. No contact is inferred here. |

## Deliberate simulator assumptions and limits

- The caller supplies `registration_at` and `registration_reference` explicitly. The earlier simulator treats first `In Warehouse` as registration, but T009 has not verified that mapping with the company. This oracle does **not** infer registration from a status.
- Step `sequence` plus `reference` is stable in invented data. Exact duplicate events are collapsed; conflicting duplicates fail closed. Real company event identity, ordering, timestamp semantics, and delivery-branch guarantees remain unverified (T009).
- An aware timestamp is converted to UTC. A missing timestamp or backwards step time holds the timeline. A registration time after the supplied clock is inconsistent. The oracle does not assign an absent time or branch.
- The supplied `seen` set and `ReplayState` stand in for durable storage. Tests serialize the state conceptually by passing it to a second evaluation; they do not prove SQLite transaction or multi-process behavior.
- `release_next_day=True` means the caller has supplied a policy-approved next-day wake and the current Lebanon clock is outside the quiet window. The oracle chooses no hour. It does not promise a company event feed or exactly-once external send.
- A threshold candidate represents an episode keyed by registration/delivery branch or newest step. The oracle will not silently re-arm no-action after an earlier episode. An unresolved candidate cannot be routed.

## Owner decisions before Increment 4 runtime work

1. **No-action re-arm after another step:** Should a new step permit a fresh no-action case after the previous threshold fired, and does a new step during an open case merely wake that case? Recommendation: re-arm once per verified new step, using its identity, then apply M41; this avoids a permanently suppressed stalled order. Record this as a new owner rule before implementation.
2. **Exact quiet-window wake:** What local time on the next day should a clock that ends during 21:00–08:00 become eligible, including DST days? Recommendation: 08:00 Lebanon time on the next local calendar day, resolved with `Asia/Beirut`; keep `Delay` step triggers immediate per M42. This is a recommendation, not the oracle's default.
3. **Branch changes and uncertain fields:** If the delivery branch changes after a late trigger or the latest step has no branch, should a new late episode occur or a branch fallback be used? Recommendation: no fallback; log and hold the affected clock until the authoritative record is clear. Define whether a corrected delivery branch changes an already fired threshold identity.
4. **Company contract (T009):** Which event identifies first registration, are step references and UTC timestamps stable, can the feed omit or revise steps, and how is delivery branch known? Recommendation: require an authoritative full-history read with stable event identity before enabling triggers; treat missing/inconsistent records as diagnostic holds.
5. **Concurrent execution:** Can the first runner be single-process? Recommendation: yes initially, with a persisted checkpoint and trigger-key uniqueness; add a durable claim or lease before multiple workers. Existing in-process locking is not a cross-process guarantee.

## Minimal later application boundary

Add a deterministic scanner behind the existing `CompanyCoordinationPort.read_order_history` result and `CompanyPolicy.coordination_limits_for`. Persist a per-order checkpoint plus unique trigger keys and a one-open-case-per-order constraint in one transaction. Hand a verified trigger to `CaseCoordinator` as a case-open or wake request; its existing path re-reads the order before action and sending. Keep closure behind the existing M28/M11 gates, with the verified newer step or manager basis in the trace. The scanner should return explicit `ready`, `deferred`, and `held` results and diagnostics; it should never call a model for clocks or replay. The eventual trigger-to-case transaction must account for concurrent workers and a crash between recording a trigger and scheduling its wake.

The application already provides simulator order histories (steps carry sequence, status, time and branch), a delivery branch field, per-branch late and no-action settings defaulting to 72 hours, durable cases with unique `(merchant_id, trigger_reference)`, saved wakes/deadlines, re-read-before-action, and claim-before-send. `poll_rejections` currently opens cases from rejection events; `run_due` handles saved deadlines. No delay, late, or no-action scanner exists on `main`. The existing unique trigger reference does not enforce M41's one-open-case-per-order rule. The experiment proves deterministic calculations and routing under its supplied invented facts; it does not verify real company data, persistence races, actual next-day scheduling, external delivery, or the active redesign branch.

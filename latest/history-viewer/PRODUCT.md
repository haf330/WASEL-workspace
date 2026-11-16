# History viewer product context

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users and purpose

The owner/developers inspect saved synthetic confirmed-order evidence. They select an order
and determine what changed, which merchant messages support it, what exact summary was
approved, and what submission/reconciliation evidence was saved.

## Operating context

Independent local browser process in the application repository. One merchant is fixed at
startup. It reuses schema-17 business records. The accepted scope is CH2 in
`../order_change_history_discussion.md` (owner accepted all five choices on 2026-11-16).

## Constraints

Read-only. Invented data only. No production login, real-data retention, model calls, company
actions, editing or retries. Incomplete/absent records stay explicit. This is selected business
evidence, not a full chat or delivery history. Broader lifecycle/observability/batch/amendments
remain deferred.

## Product principles

Preserve exact evidence. Separate initial results from later findings. Do not invent missing
history. Make ordinary business evidence readable before exposing technical details.

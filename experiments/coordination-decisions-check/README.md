# Decisions endpoint zero-retention check

`check.py OUTPUT` makes two live calls to OpenRouter's alpha Decisions endpoint for
`openai/gpt-6-luna-decisions`, pinned to Azure and to OpenAI, with `zdr: true`,
`data_collection: deny` and no fallbacks, on invented text. Keep OUTPUT under ignored scratch.
Each run needs the owner's go-ahead.

## M119, 2026-11-15 — both refused before any model ran

- **Azure:** HTTP 404, "No endpoints found". OpenRouter's routing trace says the Azure
  endpoint is BYOK-only: it serves only requests using the customer's own Azure key.
- **OpenAI:** HTTP 404, "No endpoints found matching your data policy (Zero data retention)".
  The OpenAI endpoint does not offer zero data retention through OpenRouter.

No answer was returned and nothing was charged. Today the Decisions model cannot be used
through OpenRouter under WASEL's zero-retention rule. Routes that might work, not checked:
our own Azure key (BYOK) if Azure offers this model with zero retention, or OpenAI's API
directly on an account approved for zero data retention.

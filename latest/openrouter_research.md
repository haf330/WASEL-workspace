# OpenRouter assessment for Stage 1

Research date: 2026-10-27. Official documentation review only. No live API calls, model evaluation, account-setting inspection, or product implementation occurred. This note is research, not an accepted provider or data-handling decision.

Subsequent decision: the owner accepted OpenRouter as the initial replaceable gateway, explicit model/provider selection with automatic fallback disabled, and provider prompt caching subject to its data policy while disabling full-response caching. See the accepted answers 3–5 in `core_order_intake_discussion.md`. Recommendations below describe the research at the time; the ledger controls decision status. Exact endpoint, budgets and account/privacy verification remain open.

## Assessment

OpenRouter is a reasonable candidate for Stage 1: **8/10 as a provisional engineering judgment**. Its common API can make comparing models easier. It adds a gateway dependency and routing choices that must be explicit for repeatable evaluation. This score does not establish geographic accuracy, acceptable latency, cost, or permission to send customer information. Those require real evaluation and company answers.

## Documented capabilities and limits

- **Routing:** OpenRouter normally balances requests across providers. Request settings can restrict providers, choose their order, disable fallback, and require support for supplied parameters. Recommendation: start evaluation with a named model and explicit provider policy. Do not use automatic model selection or unrestricted fallback until the alternatives pass the same evaluations. This is a recommendation, not an accepted decision. [Provider routing](https://openrouter.ai/docs/guides/routing/provider-selection)
- **Client tools:** The model requests a tool; application code executes it and sends the result back. Recommendation: keep geographic evidence access behind WASEL's existing evidence interface. OpenRouter is the LLM gateway, not proof of geographic facts or company routing rules. [Client tools](https://openrouter.ai/docs/guides/features/tool-calling)
- **Structured output:** JSON Schema output is available on compatible endpoints. Support depends on the endpoint, and strict enforcement differs by provider. The docs recommend `require_parameters: true`; local validation is still necessary. Correct structure does not establish correct geography. [Structured outputs](https://openrouter.ai/docs/guides/features/structured-outputs)
- **OpenRouter data handling:** Its docs say prompt/response storage is opt-in, input/output logging is off by default, and request metadata is retained. The actual project account settings remain unverified. [Data collection](https://openrouter.ai/docs/guides/privacy/data-collection)
- **Upstream retention:** `provider.zdr: true` restricts inference to endpoints OpenRouter classifies as zero data retention. This does not cover separately enabled tools or plugins. OpenRouter considers provider in-memory prompt caching compatible with ZDR. Thus, ZDR is not proof that no transient cache exists anywhere. Verify the chosen endpoint and evidence service policies before real customer data use. [ZDR](https://openrouter.ai/docs/guides/features/zdr)
- **Response caching:** OpenRouter can return a previous complete response without calling a provider. It is enabled through request headers or a preset. Recommendation for the accepted Stage 1 no-reuse policy: do not enable response caching; ensure any preset does not enable it. A future cache requires WASEL freshness and invalidation rules, not merely the gateway's identical-request test. [Response caching](https://openrouter.ai/docs/guides/features/response-caching)
- **Prompt caching:** Providers can reuse processing of repeated input prefixes while still generating a new response. Some providers enable it automatically. This differs from returning an old resolver conclusion or old evidence. Recommendation: explain this distinction before interpreting the accepted application no-reuse decision as a ban on all provider prompt caches. [Prompt caching](https://openrouter.ai/docs/guides/best-practices/prompt-caching)

## Proposed boundaries

Keep the LLM integration behind an application-owned adapter. Keep `GeoResolution`, `GeographicResolutionPort`, evidence records, and company mappings independent of OpenRouter request formats. Record the requested model, actual provider/model where exposed, attempt count, elapsed time, usage, and failure category without adding raw customer content to routine logs. These are proposals requiring agreement where they affect behavior or data handling.

Do not build a cache now. Preserve a clean invocation boundary and explicit inputs so a later wrapper can implement caching. Before enabling it, settle cache scope, input identity, company-data identity, prompt/model versions, evidence freshness, expiry, invalidation, privacy, and bypass rules. A version label alone does not prove that underlying company data stayed unchanged.

## Unresolved decisions and checks

- Whether OpenRouter becomes the Stage 1 gateway, rather than remaining a candidate.
- Named model and allowed endpoint(s); separate evidence-provider choice.
- Permitted fallback, attempt counts, total deadline, and which layer owns retries. Gateway fallback must not silently multiply WASEL retry budgets.
- Whether provider prompt caching is acceptable under the application no-reuse decision.
- Data minimization and required retention policy; verified company permission remains an external question, not something this research can establish.
- Credentials and real LLM evaluations using the selected endpoint and live evidence connector. Use sanitized inputs until company data handling is settled.
- Test malformed outputs, unsupported parameters, refusals, unavailable endpoints, timeout, evidence failure, ambiguous/conflicting geography, and incomplete company mappings. Document actual quality, latency, and cost rather than inferring them from gateway features.

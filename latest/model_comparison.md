# WASEL model comparison — 2026-10-28

GPT-6 Luna deserves a primary-intake trial. We have no evidence that Gemini is better than Luna for intake, conversation or geography. We do have a working Gemini baseline and narrow Luna reviewer evidence. Neither establishes broad quality. Recommendation: 9/10 for a controlled intake comparison; insufficient evidence for replacing every role immediately. These scores are engineering judgments.

## Scope and evidence

Read-only audit at workspace starting commit 3417fe3 and application 31ac53f. Fetched both intended private origins. Geographic evidence is on application branch `origin/codex/stage1-live-verification` at 6f2d275 and workspace counterpart at 6488c77. No branch was merged. Sources include the geographic screening/configuration/evaluation reports, sanitized model/provider metadata from existing local diagnostic files, current host code, intake decision notes and usage-only SQLite records. No merchant transcript was copied or inference call made. Geographic development remains paused.

Five distinct inference models were actually called in the available project records. Two more were proposed as replacement backups. Models used by development assistants are outside this runtime inventory: the project does not provide a complete historical inventory of their selected models, subscriptions or billing. Owner-supplied Gemini-generated geographic candidate texts have no exact generating-model identifier, and are not geographic truth or an additional verified runtime model.

## Called models and current route prices

USD per million text tokens, ordinary input / output, checked against exact public OpenRouter endpoint tags on 2026-10-28. These are current advertised rates, not reconstructed historical invoices. Exclude caching, long-context tiers, special service tiers, evidence services and possible account fees. Do not apply metadata's discount field a second time to the quoted prompt/completion rates. Actual reported charges control the usage ledger.

| Model and exact route | Input / output | Where used | Evidence and reason to retain instead of Luna |
| --- | ---: | --- | --- |
| GPT-6 Luna, `openai/gpt-6-luna` / `azure` | $0.10 / $0.50 | Current technical-failure backup for semantic review | Passed the three unchanged/incorrect-price/negated-fragility reviewer controls; connected backup confirmation passed with a scripted primary-review outage. It has not been tested as primary extractor, repairer, reply model or geographic reasoner. Current backup selection is provisional. |
| Gemini 3.7 Flash, `google/gemini-3.7-flash` / `google-vertex/global` | $0.75 / $3.75 | Geographic reasoning baseline; current intake proposal, optional repair, merchant reply and primary semantic review | Working connected intake workflow and more geographic history. Latest geographic screening scored 6/6, versus Flash Lite 5/6 and Qwen 0/6. Luna was absent from that screening. Continuity is a temporary reason to retain it; superiority over Luna is unproved. 7.5 times Luna's input and output unit prices. |
| Gemini 3.1 Flash Lite, `google/gemini-3.1-flash-lite` / `google-vertex/global` | $0.25 / $1.50 | Historical geographic probes/screening; not selected | Latest screening 5/6, with one missing-required-source flag. Later reference audit found overly strict source requirements, so this is not proof of a wrong destination. No established advantage over Luna. Input 2.5 times, output 3 times Luna. |
| Qwen3 Next 80B A3B Instruct, `qwen/qwen3-next-80b-a3b-instruct` / `deepinfra/fp8` | $0.09 / $1.10 | Historical geographic probes/screening; excluded | Latest screening 0/6 with unusable outputs under the tested contract. Slightly cheaper input than Luna, but output costs 2.2 times as much. No reason to restore it on current evidence. This is a failed project configuration, not a universal verdict on Qwen. |
| Cohere Command A+, `cohere/command-a-plus` / `cohere` | $0.30 / $1.50 | Three attempted semantic-backup reviews; superseded | Originally proposed for separate serving-provider availability, advertised ZDR/schema compatibility and price eligibility. All three attempts exhausted the 2,400-output-token cap, including attempts with reasoning disabled and shorter answers requested. No complete audit accepted. Luna subsequently worked within that cap. No current reason to prefer Cohere; both rates are 3 times Luna. |

Prices: [Luna/Azure](https://openrouter.ai/api/v1/models/openai/gpt-6-luna/endpoints), [Gemini 3.7](https://openrouter.ai/api/v1/models/google/gemini-3.7-flash/endpoints), [Flash Lite](https://openrouter.ai/api/v1/models/google/gemini-3.1-flash-lite/endpoints), [Qwen](https://openrouter.ai/api/v1/models/qwen/qwen3-next-80b-a3b-instruct/endpoints), [Cohere](https://openrouter.ai/api/v1/models/cohere/command-a-plus/endpoints).

The selected Gemini final geographic evaluation completed 105 runs: frozen scoring counted 65/69 resolvable and 32/36 ambiguity/failure runs correct. Four source flags had reference-design problems; supported shared-branch retention and one failure classification remained issues. Acceptance was not established. This is more evidence than we have for Luna geography, but it does not prove Gemini beats Luna. Do not start geographic comparison while the pause remains active.

## Discussed alternatives, never called

| Candidate route | Current input / output per million | Original reason considered | Why prefer it over Luna now? |
| --- | ---: | --- | --- |
| Claude Haiku 5.5 / `google-vertex/global` | $0.10 / $0.50 below 100K prompt tokens; $0.50 / $2.50 above | Advertised structured outputs and ZDR listing; inexpensive | No measured WASEL advantage. Base price equals Luna, and this route shares the primary Gemini serving provider. Bedrock was also discussed; its checked metadata did not advertise structured_outputs, so schema compatibility was unverified. |
| DeepSeek V4.1 Flash / `fireworks/us` | $0.45 / $1.80 | Different serving provider from Google, advertised ZDR/schema fit within price caps | No measured WASEL advantage. Luna/Azure now provides provider diversity at lower prices. Input 4.5 times, output 3.6 times Luna. |

Sources: [Haiku endpoint metadata](https://openrouter.ai/api/v1/models/anthropic/claude-haiku-5.5/endpoints), [DeepSeek endpoint metadata](https://openrouter.ai/api/v1/models/deepseek/deepseek-v4.1-flash/endpoints). Metadata-only shortlist scanning is not model testing. Earlier scores for candidates assessed endpoint fit, not demonstrated review accuracy. Cohere's later failed tests supersede its original recommendation.

## Observed reviewer cost

Same three preserved control scenarios, latest completed Gemini control passes versus Luna passes:

| Model | Reported total | Prompt / completion tokens | Outcome |
| --- | ---: | ---: | --- |
| Gemini 3.7 | $0.031892250 | 15,558 / 5,393 | All three controls passed |
| GPT-6 Luna | $0.002777275 | 13,232 / 2,247 | All three controls passed |

Usage ledger rows 32/34/36 and 43–45. Luna cost about 11.5 times less in this small batch. Request schemas, tokenization, reasoning behavior and provider billing differed; this is not an isolated causal benchmark or general quality ranking. Gemini's advertised reasoning is mandatory; the backup reviewer disables Luna's optional reasoning. A completion count can include reasoning tokens. Reported costs may include caching accounting and need not equal a simple input/output multiplication. No broad accuracy or reliable latency comparison exists.

The current ledger also contains subsequent interactive calls. Aggregate totals cannot compare models fairly because Gemini handles many more calls and different roles. Historical checkpoint costs are preserved rather than overwritten by current live usage.

## Recommendation by role

1. **Intake extraction, intent and corrections:** test Luna against the working Gemini baseline on owner-authored cases. Nothing currently establishes that this role needs the more expensive model. Compare missing details, conflicting corrections, negation, amounts, address questioning and approval mixed with changes. Do not invent replacement merchant conversations.
2. **Merchant replies:** test Luna for natural Arabic/English/Arabizi replies, faithful clarifications and accurate summaries. This role may be economical to switch, but fluent prose alone is not enough. Keep policy and permitted tools unchanged.
3. **Semantic review:** strongest immediate Luna candidate because it already passed the narrow controls. Propose comparing Luna as primary reviewer with Gemini as technical backup. This configuration change is not accepted or implemented by this report. If Luna later fills both intake and review, separate calls still audit the context, but the same model may repeat its own mistakes; different models do not guarantee independence either.
4. **Geographic reasoning:** retain the paused baseline. Revisit Luna only after the owner resumes geographic work with suitable references and a separately checked allowance. Existing company data gaps remain regardless of model.
5. **Technical backup:** retain an eligible alternative serving provider. If Luna becomes primary, another Luna call on the same Azure route does not protect against Azure/model failure. Gemini on Google is a possible tested alternative; OpenRouter remains a shared dependency. Backup direction can differ by role.

A role swap needs real role-specific tests, exact-route/data-policy verification, output/schema and tool-call compatibility, latency measurements and budget checks. [Official Luna documentation](https://developers.openai.com/api/docs/models/gpt-6-luna) supports structured output and functions, but says Chat Completions function calls require reasoning_effort=none. Our current audit path has no tools and disables optional reasoning; using Luna for proposals therefore needs explicit tool/reasoning verification, not only a model-name change.

No runtime configuration, budget, instructions, permissions or accepted business behavior changed. The US$2 intake allowance is unchanged; the paused geographic allowance is not available for intake. No evidence says a higher price means better WASEL performance. The decision criterion should be measured acceptable behavior and total workflow cost, including repair/failure calls and merchant effort.

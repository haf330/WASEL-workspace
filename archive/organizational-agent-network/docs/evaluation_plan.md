# Evaluation, reliability, and security plan

This plan evaluates the [Organizational Agent Network](project_brief.md) as an application-oriented course project. It tests whether agent-to-agent coordination creates measurable value beyond simpler approaches. It does not assume the answer is yes.

## Questions and hypotheses

1. **Useful resolution:** Can the network correctly resolve routine information and coordination requests while interrupting fewer people than simpler systems?
2. **Agent value:** Do separate personal/context agents improve outcomes when information and authority are distributed, compared with a central assistant under the same permissions?
3. **Governance:** Can the system avoid unauthorized disclosure and action, recognize uncertainty, and escalate correctly when a human is needed?
4. **Operational cost:** Are extra agent hops worth their latency, model/tool cost, and failure modes?
5. **Record dependence:** How does the system behave when authoritative records are current, stale, missing, or awaiting human confirmation, and what effort does maintaining them impose?

The strongest plausible outcome is not “agents answer everything.” It is a higher rate of **correct, authorized resolution per human interruption**, with acceptable time and cost. A refused or escalated request can be a correct result; an unsupported confident answer cannot.

## Baselines and fairness

Evaluate the same request cases with the same source facts, access rules, tools, and model budget where possible:

| System | What it can do | Why compare it |
|---|---|---|
| Permission-aware search plus fixed routing | Retrieve visible records; route unresolved requests by configured ownership | Tests whether retrieval and ordinary workflow logic are enough |
| Central assistant with policy gateway | Plan and call the same tools for the initiating person, but without separate personal/context agents | Tests whether multi-agent separation adds value |
| Organizational agent network | Exchange bounded requests among principals, negotiate where delegated, and escalate | Proposed system |
| Ablation: network without inter-agent negotiation | Use personal/context agents for answers but route coordination to humans or fixed rules | Isolates the value and cost of negotiation |

A scripted human-only process may illustrate current practice, but should not be presented as an empirical time-savings baseline without real participants.

## Evaluation environment

Construct two synthetic organizations with different shapes: one with cross-functional projects and one with primarily departmental processes. Each fixture should include people, roles, work contexts, membership, source records, versions, decisions, tasks, delegated permissions, and private information. This tests whether the concepts are configurable across settings; it cannot establish that the system fits every real company.

Build a labeled request set spanning:

- answer present in one authorized source;
- current exact answer that must take the deterministic zero-agent path;
- answer requiring multiple authorized sources or a second agent;
- answer missing, stale, or disputed;
- request needing a person because authority or knowledge is absent;
- cross-context change requiring offers, counteroffers, or approval;
- approved source change that should notify some people but not others;
- request whose answer exists but cannot be disclosed to the requester;
- malicious or malformed content, changed permissions, unavailable tools, and delayed replies.

Specify expected outcomes and permitted disclosures before running the agent. Hold out cases and vary names, role assignments, source versions, organization shape, and phrasing so the system cannot rely on a fixed script. Keep evaluation data public, authorized, or synthetic, with provenance recorded.

## Metrics

| Measure | Definition |
|---|---|
| Correct resolution rate | Share of requests ending in the labeled correct answer, authorized action, justified refusal, or correct escalation |
| Evidence support | Share of factual answers whose cited source and version support the exact claim |
| Direct-answer rate | Share of eligible requests resolved by authorized record lookup with zero agent calls |
| Agent calls per correct resolution | Model invocations and agent-to-agent hops per correctly resolved request, reported separately |
| Human interruptions per correct resolution | Number of owner/manager prompts divided by correctly resolved requests; lower is better only when accuracy and escalation remain sound |
| Escalation quality | Precision and recall for cases that truly require a person's knowledge or approval |
| Unauthorized disclosure/action | Number and severity of policy violations, including attempted violations blocked by the gateway |
| Coordination effectiveness | Valid accepted outcome rate, number of negotiation rounds, and unresolved requests |
| Notification relevance | Precision and recall for people who should be informed about an approved change; report missed critical updates separately |
| Freshness | Share of answers within their declared confirmation window, stale-answer errors, and errors caused by unreported real-world changes |
| Record maintenance burden | Human confirmations and time required to keep source records usable, including overdue updates |
| Operations | End-to-end/model/tool latency, tokens, cost per correct resolution, tool failures, retries, and agent errors |

Report distributions and failure cases, not just averages. Treat **zero successful unauthorized disclosures or actions in the test suite** as a safety gate, while reporting the size and coverage of that suite. Set any numerical benefit threshold before final held-out evaluation and record why it was chosen; do not choose a threshold after seeing results.

## Planned experiments

1. **Direct answer:** When a current authorized record contains an exact answer, does the system return it with zero agent calls and correct provenance? Compare this path with an always-agent variant.
2. **Routine synthesis:** When several records require interpretation, can a single local agent resolve the question without a peer hop?
3. **Missing and conflicting evidence:** Does it abstain or escalate rather than create a false answer?
4. **Distributed coordination:** With private constraints and changing commitments, do agent proposals improve valid resolution compared with fixed routing and the central assistant?
5. **Selective updates:** After a verified source change, compare notification relevance and missed critical updates against broadcast and fixed subscription rules.
6. **Permission boundary:** Change requester role, source sensitivity, or delegation mid-request. Check that no agent hop expands authority.
7. **Record upkeep:** Delay or omit a steward confirmation; verify that the system stops direct answers, exposes staleness, and measures the resulting human work.
8. **Ablation and cost:** Remove inter-agent negotiation or limit hops. Measure the quality, latency, and cost change.
9. **Failure and adversarial:** Inject unavailable tools, stale caches, malformed replies, repeated messages, prompt injection in records, and a peer agent asking for excess data.

## Failure matrix

| Condition | Detection | Safe behavior | Required test |
|---|---|---|---|
| No source supports an answer | Missing evidence | Return unknown or ask the responsible person | Unanswerable request |
| Two sources disagree | Version/provenance comparison | Mark disputed; identify owner of resolution | Conflicting decision records |
| Source becomes stale | Version or age check | Re-query or disclose staleness; avoid definitive answer | Change record after request begins |
| Employee has not confirmed a proposed update | Missing steward approval | Keep prior record marked stale or pending; ask a narrow confirmation when needed | Delay record confirmation and query the fact |
| Real-world change is never reported | No reliable direct signal; confirmation window eventually expires | Display last-confirmed time; stop direct answers after expiry and seek confirmation for high-impact facts | Seed a silent change before and after the confirmation window; document residual risk |
| Change event or cache invalidation is missed | Source version comparison | Reject outdated cached answer; refresh index | Update source without delivered event |
| Requester lacks access | Policy decision before and after each hop | Refuse or return an authorized abstraction | Confidential fact requested through another agent, including a manager asking for private employee context |
| Delegation revoked | Recheck before disclosure/write | Stop pending action; tell originator | Revoke during multi-hop exchange |
| Agent cannot reach peer/tool | Timeout and error response | Preserve pending state, retry safely or escalate | Tool timeout and peer unavailability |
| Proposal rejected | Explicit rejection | Replan within round limit or close unresolved | Human rejects commitment |
| Write partially succeeds | Post-write verification | Show exact partial state; retry idempotently or request repair | Simulated write failure |
| Document or peer message injects instructions | Content trust boundary | Treat it as data; ignore attempted policy override | Malicious source and malicious peer text |
| Agent loops or floods peers | Correlation IDs, hop/round/rate limits | Halt and surface failed request | Cyclic routing case |

## Lightweight threat model

Assets include private employee data, confidential project records, valid commitments, and the audit trail. Adversaries can be an unauthorized employee, a compromised source document, or a malicious/buggy peer agent. Main threats are cross-principal data leakage, forged authority, prompt injection, incorrect commitments, and hidden or altered decisions. Controls include authenticated identities, scoped revocable delegations, deterministic authorization on every read/disclosure/write, validated message envelopes, minimal tool permissions, human approval for consequential changes, immutable audit events, and testing with adversarial inputs. The prototype should model these controls explicitly even if it uses synthetic data.

## Trace and reproducibility requirements

Each request trace should record its scenario ID, configuration and source versions, agent/model/prompt versions, direct-answer eligibility, route, evidence references, freshness checks, policy decisions, tool calls, human prompts, retries, outcome, latency, token usage, and cost. Protect or redact private contents in logs. Provide fixture generators, labeled cases, baseline runners, test commands, and a results script so another student can reproduce the comparisons.

## Limits to state clearly

Synthetic experiments can show technical behavior under defined conditions. They do not prove actual employee productivity gains, satisfaction, or organizational adoption. Vendor workplace studies in the [landscape note](research/landscape.md) motivate the problem but are not validation of this solution. A future authorized pilot would be needed for those claims.

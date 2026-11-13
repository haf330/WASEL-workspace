# Published agent instruction designs

Research date: 2026-11-13. This is source research, not a tested WASEL change.

## Main finding

The inspected systems do not support a choice between a bare playbook and a rule for every scenario. They show a useful middle: explain the task, define valid outcomes and authority, give a general way to use evidence, and keep tool rules and domain facts clear.

That is a design inference. Published prompts show what a system asks its model to do. They do not establish that those instructions make its model reason reliably. None of the inspected implementation files supplies a controlled test of prompt length against reasoning quality.

## OpenHands: explicit task method, separate from repository knowledge

The actual default prompt text gives a coding objective and says to “prioritize quality over speed.” Its problem-solving section requires exploration before solutions, comparison of approaches, tests where appropriate, focused changes, and verification including edge cases. Its troubleshooting section changes the method after repeated failure: consider several possible causes, assess them, and address the strongest ones. A major obstacle calls for a revised plan and user confirmation. These are operational instructions about how to handle evidence and failure, beyond a list of coding procedures. They are not a command to print an unrestricted internal thought process. [Actual static prompt sections](https://raw.githubusercontent.com/OpenHands/software-agent-sdk/main/openhands-sdk/openhands/sdk/context/prompts/sections/static.py)

Prompt composition matters. The default preset includes role, efficiency, problem solving, troubleshooting, tool guidance, and other sections. It then adds dynamic repository context, memory, available skills, and other context. A configured persona replaces some default sections. Thus, reviewing one prompt fragment is insufficient to establish what the model receives. [Prompt presets and composition](https://raw.githubusercontent.com/OpenHands/software-agent-sdk/main/openhands-sdk/openhands/sdk/context/prompts/presets.py)

The distinct planning preset asks for a researched implementation plan. It treats material uncertainty as a reason to investigate or ask. Clarification is warranted when ambiguity changes the outcome, inspection cannot resolve it, or the user must choose a significant tradeoff. This illustrates a useful question rule: investigate first, then ask for a decision that remains necessary. It is a planning mode, not the default execution prompt. [Actual planning prompt](https://raw.githubusercontent.com/OpenHands/software-agent-sdk/main/openhands-sdk/openhands/sdk/context/prompts/sections/planning.py)

WASEL inference: state a general evidence-to-action method and a reason to revise the current explanation. Do not copy coding stages or the fixed number of alternative causes. A person correcting a delivery claim should change the working account of the case. It should not merely fill another field in the original account.

## DeepAgents: the application owns the objective

Current `graph.py` explicitly deprecates its former base prompt from version 0.7. The old prompt remains for compatibility. It included understanding, action, verification against the request, avoiding repeated failed approaches, and avoiding questions already answered. Those are historical instructions, not the current default.

The current authored prompt is assembled from caller instructions, a profile base, and a profile suffix. The base is empty unless supplied by the active profile. Without caller or profile text, this authored part is empty. Memory, skills, and other middleware can still add context and instructions; tool descriptions also remain. Therefore, an empty authored base does not mean the agent receives no guidance. [Current construction and deprecated prompt](https://raw.githubusercontent.com/langchain-ai/deepagents/main/libs/deepagents/deepagents/graph.py)

Official documentation also says structured task planning became optional in version 0.7. Its `write_todos` tool can track pending, active, and completed work. It is presented as useful for some long tasks, models, and progress interfaces. It is not a required reasoning mechanism. [Official overview source, Task planning](https://raw.githubusercontent.com/langchain-ai/docs/main/src/oss/deepagents/overview.mdx)

WASEL inference: a framework cannot supply the coordination objective for us. We must define the job in the application. Adding a plan field or checklist alone would not establish that the model understands the live problem. We should also inspect the assembled instructions and tool descriptions for conflicting goals.

## tau2-bench retail: detailed domain policy, but a benchmark

This is a customer-service benchmark, not evidence about a deployed support service.

Its normal agent wrapper gives a short objective: help the user according to the supplied policy. A turn can contain a user message or a tool call, not both. The agent receives policy text and conversation history. A separate ground-truth agent class receives expected resolution actions; this must not be confused with the normal agent configuration. [Actual agent wrappers](https://raw.githubusercontent.com/sierra-research/tau2-bench/main/src/tau2/agent/llm_agent.py)

The retail policy is specific. It defines supported actions, authentication, explicit approval before database changes, state prerequisites, and when human transfer is allowed. It prohibits invented information or procedures. It also explains domain distinctions, such as product ID versus item ID. Some actions can happen only once, so the agent must gather all relevant items first. These instructions explain meaning, authority, and dependencies. They do more than enumerate refusal reasons or provide message templates. [Actual retail policy](https://raw.githubusercontent.com/sierra-research/tau2-bench/main/data/tau2/domains/retail/policy.md)

WASEL inference: define the meaning of progress and who can authorize a change. A coordination agent should know when it is gathering facts, asking the responsible person for a proposal, or reporting an authorized decision. These are proposed task distinctions, not new company rules. Retail authentication, approval, and transfer rules must not be imported into WASEL.

## Anthropic Research: teach a method used by skilled people

Anthropic's account of its deployed Research system reports that vague delegation caused duplicated work and missed scope. It added objectives, output requirements, source/tool guidance, and boundaries. It also taught investigation heuristics: inspect results, identify gaps, and change the search approach as evidence arrives. The team explicitly favors these general strategies over rigid rules. This is a production engineering account, not a controlled demonstration that any one prompt change caused the reported system performance. Its multi-agent design and speed targets are not recommendations for WASEL. [Research system engineering account](https://www.anthropic.com/research/multi-agent-research-system)

Its context-engineering guidance warns against both brittle conditional scripts and vague high-level goals. It recommends the minimum sufficient context, which need not be short, and diverse representative examples rather than a catalogue of edge cases. [Context engineering guidance](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

WASEL inference: explain how a coordinator decides whether a missing fact matters. A bare instruction to investigate well leaves too much unstated. A fixed sequence also fails when a new answer changes the problem.

## Intercom Fin: deployed support guidance and scoped procedures

Fin's public documentation separates targeted response guidance from structured procedures for multi-step work. It warns that putting an entire conditional workflow in global guidance can cause partial, skipped, or reordered steps. It also warns that global guidance can fire during a procedure and conflict with its intended sequence. These are customer-facing configuration documents, not a disclosure of Fin's full internal prompt or an independent reliability study. [Guidance versus Procedures](https://www.intercom.com/help/en/articles/14623785-when-to-use-fin-guidance-vs-procedures)

Its guidance advice starts from the desired outcome, asks for concrete instructions, gives a positive alternative to prohibited behavior, and warns about conflicting instructions. [Fin guidance best practices](https://www.intercom.com/help/en/articles/10560969-fin-guidance-best-practices)

WASEL inference: explain the permitted alternative to negotiation: establish each person's claim and ask the responsible person what handling they propose. Do not invent authorization. Keep real action prerequisites explicit, but do not turn all investigation into compulsory stages. Inspect the combined instructions because separating files does not remove contradictions.

## OpenAI: specific success criteria, not generic requests to think harder

Official reasoning guidance recommends direct instructions, explicit constraints and success criteria. It discourages generic requests to expose step-by-step reasoning. Consistent examples can help when needed. This concerns OpenAI reasoning models; it is not evidence that the same wording will improve WASEL's current model. [Reasoning best practices](https://developers.openai.com/api/docs/guides/reasoning-best-practices)

The support-routines cookbook illustrates an objective plus a task method and tools. Its probing step explicitly reuses a reason already supplied by the user. This is a toy example, including invented remedies, not a policy to import into WASEL or proof of deployed reliability. [Routine implementation example](https://developers.openai.com/cookbook/examples/orchestrating_agents)

WASEL inference: define useful investigation and valid stopping, rather than adding a generic instruction to reason more. Keep concise decision notes for inspection. A longer explanation does not certify that the selected action follows from it.

## What this supports for WASEL

My judgment is **8/10** for stronger instructions about the coordination job. It is **3/10** for a growing list of scenario-specific repairs. The first approach can explain why an action helps. The second can reward matching a familiar phrase while missing a changed situation.

Use a compact task model alongside the playbook:

- Define a successful case outcome and the limits of the agent's authority.
- Distinguish reported claims, supported facts, unresolved differences, and assumptions.
- Choose a question because its answer changes a pending decision or action.
- Reconsider the current explanation when new information changes its basis.
- Define completion using the outcome and available evidence, rather than completed questions.

These are research proposals. They do not establish that more instructions will fix the observed plays. Improvement needs evaluation on different cases, including cases where the new rules should cause no change. Check useful actions, repeated questions, unsupported assumptions, premature closure, and improper decisions. A plausible explanation in the trace is useful diagnostic evidence; it is not proof of correct reasoning.

### Proposed instruction structure

1. **Job and authority:** understand the delivery obstacle, find what could make a permitted next step workable, and give the manager the facts and decision needed. Do not optimize for speed or few messages.
2. **Judgment:** use existing answers; distinguish claims from established facts; connect new information to its consequences; ask only when the missing answer matters to a decision; revise explanations when their basis changes.
3. **Playbook and company rules:** supply possible causes, relevant evidence and actual permissions. Treat investigation suggestions as aids, not a requirement to exhaust every item. Real permission boundaries remain binding.
4. **Small, varied examples:** illustrate the judgment across different obstacles and cases where another question adds no value. Include a case where clarification is necessary. Avoid teaching that a particular phrase always selects an action.
5. **Current evidence and tools:** preserve speakers, corrections, versions and actual action results. Instructions cannot repair inaccurate state supplied by code.

Illustrative judgment wording for discussion, not an installed prompt:

> Use each new answer to update what prevented delivery and what remains possible. Before asking, identify the decision that the missing fact could change. Reuse answers already given. When accounts differ, investigate the difference if it affects handling; preserve both accounts and their uncertainty when it cannot be resolved. Report when the next useful step needs the manager's authority or the remaining reachable information would not change the useful next step.

This is stronger task specification, not a promise that all disputes must be settled. It does not require agreement between people before reporting. The no-speed direction is accepted; all other wording remains proposed.

## Pending work retained

The [five fix groups](fix_proposal_after_audit_2026-11-13.md) remain the working backlog: coherent task/roles/playbook; accurate evidence and memory; truthful progress and effects; useful next-step selection; sound measurement. No group is implemented or approved as a bundle by this research. Returning to `72f34e5` is complete. Removing speed as a quality objective is accepted, but its prompt cleanup remains pending. The research refines the first and fourth groups; it does not replace the mechanical repairs or justify adding a new reviewer, model, or compulsory workflow.

## Source limits

These links point to moving `main` branches, inspected on the research date. They are not commit-pinned reproductions. OpenHands and DeepAgents are general agent implementations, chiefly useful here for instruction design. Their coding success does not establish delivery-coordination success. The tau2 policy provides an inspectable task specification, not company policy for WASEL. No WASEL model experiment, live play, bench run, or runtime/prompt change was performed for this research.

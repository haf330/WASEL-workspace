# Coordination agent: code rules sorted into keep and drop — 2026-11-25 (haf330)

Owner request (2026-11-24): "Yes, sort them". This is a read-only review of app `219c259`. No
code was changed, and the owner decides what to remove.

**The test:** a rule is **kept** if it protects a real person, an order, company data or a
real-world action, or if it stops a runaway loop. A rule is **dropped** (turned into guidance in
the prompt, or a warning instead of a refusal) if it scripts something the model can judge.
Many of the dropped rules came from a single replay (R-numbers) or from one fix (M-numbers).

Code lives in `WASEL/src/wasel_core/coordination/` (`investigation/agent.py`, `investigation/base.py`,
`investigation/actions.py`, `investigation/points.py`, `tools.py`).

## Keep (14)

| # | Rule | Where | Why keep |
|---|------|-------|----------|
| K1 | A message may not name another order | `tools.py` `check_outgoing` | Privacy across orders |
| K2 | The manager's private message is never copied to others; staff never get manager messages | `tools.py` `check_outgoing`, `roles.json` | Privacy and authority |
| K3 | WASEL cannot contact the customer, change records or promise changes (no tool exists for these) | `roles.json`, tool list | Real-world action limits |
| K4 | Nothing goes out if the order changed during the wake | `tools.py` `_require_unchanged` | Stops acting on an old plan |
| K5 | No duplicate sends | base module | Protects people from spam |
| K6 | With several holders, the agent must say which one it means | `tools.py` `_require_clear_holder` | Right person |
| K7 | No contact → refuse, say so, flag the case | `agent.py` `_ask` | Truthful and clear about what to do instead |
| K8 | Cited message numbers, evidence and agreement quotes must really exist (exact words) | `agent.py` `_quiet_wait`, `tools.py` `_check_refs`, `_inbound` | No invented evidence |
| K9 | Close only on a newer company step that shows it happened | `close_case` | Closing is a real action |
| K10 | Only the report's Branch Manager decides; the decision quotes their exact words | `tools.py` decision tools | Authority |
| K11 | A required delay report cannot be skipped by watching or closing | `agent.py` `report_required` | Manager stays in the loop |
| K12 | Tools per stage (after the report: tell, wait, hand off only); cancellations cannot quiet-wait (M28) | `actions.py` `STAGE_TOOLS`, `offered` | Product decisions, not wording |
| K13 | Safety stops: 8 steps per wake, 3 refusals in a row → staff, 8 questions per case → staff | `base.py`, `agent.py`, `points.py` | Loop and cost guards |
| K14 | Message mechanics: code adds the order number and fixed parts, translation only translates, unknown language needs Arabic too, no stray letters, report has every part (content or "unknown") | `agent.py`, `base.py`, `tools.py` `_compose` | Output format and meaning (R114) |

## Drop or loosen (10)

| # | Rule | Where | Instead |
|---|------|-------|---------|
| D1 | One question per point and person; ask again only with "new:" information; one re-ask after a vague answer (M167, M187) | `agent.py` `_ask_with_points` (`point_asked_before`) | Prompt guidance: "don't repeat a question they answered". The case cap (K13) stays |
| D2 | 3 questions per person before the report; 2 per person in a manager task | `points.py` `ROUNDS_PER_PERSON`, `TASK_ROUNDS_PER_PERSON` | Remove; the case cap covers runaway asking |
| D3 | Every question must name a point id or `new: <fact>` | `agent.py` (`point_missing`, `point_unknown`) | Let the memory writer link questions to points |
| D4 | A settled point cannot be asked about again | `agent.py` (`point_settled`) | A note in the case file, not a refusal (it caused an `agent_stalled` flag in `self-wrong-entrance` T3) |
| D5 | Try-again call once per case unless someone else gave a new settled fact (M166, M168, M169) | `agent.py` `_may_request_again`, `actions.py` `offered` | Prompt guidance |
| D6 | A question has at most 160 characters | `actions.py` `MAX_QUESTION_CHARS` | Prompt says "ask one thing"; keep only a high technical cap |
| D7 | "Already read" refusals for repeated reads (R177) | `agent.py` `_read_check` | Return the saved result with "unchanged since"; the step cap stops loops |
| D8 | Rejected cancellation: staff asked only last, only with a named `custody_gap`, and no message before they are asked (M94) | `agent.py` `_cancellation_staff_problems`, `staff_not_asked` | Keep only K2; ordering is judgment for the prompt |
| D9 | Report suggestion is sent back if it names WASEL plus someone already asked (word match) | `agent.py` `_suggestion_problem` | Report-writer prompt guidance |
| D10 | In the notes design: "cite the driver's reply in a said note before reporting" | `agent.py` `_act` | Remove (notes design only) |

## Owner's call (4)

| # | Rule | Where | The question |
|---|------|-------|--------------|
| O1 | One open question per person until they reply | `agent.py` (`reply_pending`) | Protects people from many messages at once, but blocks a quick follow-up. Recommend keep |
| O2 | Use the staff contact before the manager | `agent.py` (`use_staff_contact`) | Company routing rule or our own guess? Keep only if it is the company's rule |
| O3 | A second model call checks that a delay watch rests on a real commitment (M183) | `agent.py` `_commitment_refused` | A model checking a model. Recommend a warning, not a refusal; the M179 follow-up is the safety net |
| O4 | No second report during a manager task (M149) | `agent.py` `_act`, `actions.py` | Works around how code reads the manager's later decision. Keep until that reading is fixed |

## Cleanup, not a rule the model feels

The report is still sent through the old `update_theory` and `propose_to_manager` tools in
`tools.py`, with empty thinking fields. The old forced "check your conclusion once" step is
already switched off for this agent. This older path can be simplified later.

## Suggested order

1. D1–D4 together: the question-limit rules of the points design. These are the most rules,
   and the most refusals the agent has to work around.
2. D6, D7, D9: small and low risk.
3. D5, D8 after the owner rules on O1–O3.

Check each step with single scorecard runs, not the full bench.

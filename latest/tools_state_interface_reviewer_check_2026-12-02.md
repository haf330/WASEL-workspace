# Tools, state, and interface reviewer check · 2 December 2026

**Judgment: Criterion 6 now meets Anchor 5 (`5 / 5`), with explicit offline-transport and UI-timeline limits recorded.** Reviewed WASEL app `79cdc91` (submitted case agent `src/wasel_core/coordination/case_agent/` remains frozen as at `3ddaefb`, untouched).

## Why the earlier Criterion 6 rating needed challenge

The rubric map (`latest/course_rubric_2026-11-30.md`) previously estimated Criterion 6 at `4` and listed *"Show the user-visible result of one stale-state test at the hosted playground"* as the missing piece for `5`. As a reviewer, that gap statement had two flaws:

1. **The hosted playground is the wrong target for repeatable fault proof.** It runs on `SimulatedCompany` without outage or malformed-response injection controls, and a manual click in one session is neither repeatable nor `$0` CI-verifiable.
2. **The existing evidence fell short on Anchors 1, 3, and 5.** Before `79cdc91`:
   - `WASEL/docs/report.md` §6 was 16 lines with no concrete tool-call JSON or user-visible interface excerpt (Anchor 1).
   - `WASEL/docs/contracts.md` covered intake, geography, and submission but omitted the case agent, while `WASEL/docs/coordination.md` still labeled the case-agent rework *"in progress / not used yet"* (Anchor 3).
   - The two cited tests (`test_text_only_and_unreadable_arguments` in `tests/unit/test_case_agent_model.py` and `test_mid_wake_company_read_failure_does_not_act_on_stale_history_and_recovers` in `tests/integration/test_case_agent_boundaries.py`) stopped below real HTTP/HTML/channel interfaces—neither verified what WhatsApp recipients, operations staff (`/operations`, `/operations/cases/{id}`), or graders (`/test-chat/state`) actually see (Anchor 5).

## What changed and what fresh real-interface tests established

- **`WASEL/docs/tools-state-interface.md` + `WASEL/docs/report.md` §6:** Documents a verbatim tool-call sequence from the verified tuning trace (`case-agent-success-refund-claim-refused`: `read_order`, `read_earlier_cases`, `send_message`, `record_fact`, reader rejection `[already_answered]`, grounded merchant message, and `pace_unanswered` refusal), user-visible outputs across WhatsApp, Operations, and the Grader Playground, complete schemas/constraints/refusals for all 15 tools, validation/error contracts across all 5 component boundaries, and the 5 state/memory scopes.
- **`WASEL/tests/integration/test_tools_state_interface.py` (`7 passed`, `$0` offline):** Drives real FastAPI routes (`create_app`), `Service`, `CaseAgentCoordinator` + `CaseAgentLoop`, `LiveCaseModel` + `LiveMessageReader` (`httpx.MockTransport`), `SimulatedCompany`, `ContractCompany` + `PretendTalabetak`, `LocalChannel`, and `WhatsAppTestChannel`:
  1. `test_malformed_tool_arguments_recover_and_show_clean_user_and_staff_views` — unparseable JSON arguments on `read_order` and `send_message` return `"Arguments do not fit ..."` without side effects; step 2 sends 1 clean message visible on `/channel/sent`, `/operations/cases/{id}`, and `/test-chat/state`.
  2. `test_malformed_reader_response_holds_message_and_recovers_via_staff_interface` — non-JSON reader replies across all 3 provider routes hold outgoing sends and surface `"Wake failed"` on `/operations`, `/operations/state`, case page, and `/test-chat/state`; staff `case_clear_flag` + `case_check_now` via `POST /operations/cases/{id}/act` recovers and sends once.
  3. `test_mid_wake_company_outage_blocks_stale_send_and_surfaces_in_ui_then_recovers` — mid-wake `TEMPORARILY_UNAVAILABLE` history read holds proposed sends, flags `"Company unreachable"` across operations and playground views, and resumes the same `wake_id` once back (`company_back` traced, flag cleared).
  4. `test_malformed_company_api_http_response_fails_safe_and_flags_operations_ui` — HTTP 200 history payload missing `delay_count`/`request_cancel_count` fails closed in `ContractCompany` (`INVALID_COMPANY_DATA`), sends 0 messages, flags `"Company unreachable"`, and recovers cleanly on valid JSON.
  5. `test_stale_staff_actions_return_recoverable_errors_without_corrupting_state` — stale-tab `case_resend_report` after a new driver reply (`303` -> `"out of date"`), stale-tab `case_take_over` after close (`303` -> `"the case is closed"`), idempotent `action_id` replay (`"(already recorded)"`), and stale CSRF token (`403 "Reload the page."`).
  6. `test_malformed_channel_webhook_and_playground_requests_return_clear_errors` — missing secret (`401`), extra field / blank text (`422`), signed invalid Meta webhook JSON (`400 "Unreadable body."`), unknown shop (`404`), foreign sender (`403`), and unknown control/order (`422`), with zero sends or cases created.
  7. `test_first_step_cap_flags_agent_stalled_at_coordinator_interface` — exhausting `MAX_STEPS = 12` produces 0 sends and flags `"Agent stalled"` on the first capped wake across `/operations`, `/operations/state`, and the case page.

## Findings and verified limits

1. **Coordinator first `step_cap` -> `agent_stalled` (`docs/failure-matrix.md` row 10 fixed):** Standalone `CaseWake` (`wake.py:420`) flags staff after two consecutive `step_cap` wakes, whereas `CaseAgentLoop` (`plug.py:28`) maps `step_cap` to `"stalled"` so `CaseCoordinator` (`agent.py:1560`) flags `"Agent stalled"` on the **first** capped wake. Documented in `docs/failure-matrix.md` and `docs/tools-state-interface.md`, and verified by test 7.
2. **Post-recovery timeline & handover visibility (`case_views.py`):** `_timeline` shows active `case.flagged_at` and legacy investigator events (`open_step`, `open_asked`, etc.), not case-agent recovery/refusal events (`company_back`, `deadline_blocked`, `case_tool_refused`, `reader_rejected`), so recovered outage history stays in SQLite `coordination_trace` and spans rather than the case HTML timeline; `_handover.open_questions` also reads `open_asked`. Left untouched to respect the frozen runtime and concurrent `case_pages.py` work; documented as a known UI limit. **Update 2026-12-03:** the timeline shows these events since app `0e23859`; `_handover.open_questions` is unchanged.
3. **In-process `TestChat._typed`:** Human-typed playground lines live in process memory and clear on restart, while WASEL messages persist in `LocalChannel` SQLite.
4. **Offline transport boundary:** OpenRouter and `ContractCompany` boundaries were verified through `httpx.MockTransport` and simulated orders, not a live Talabetak endpoint or live WhatsApp outage.
5. **Historical wording in `WASEL/docs/coordination.md`:** Old rework headings still read *"in progress / not used yet"*; `WASEL/docs/tools-state-interface.md` is the authoritative Criterion 6 reference linked from `docs/report.md` §6.

## How to challenge / reproduce (`$0`, offline)

From `WASEL/`:

```sh
uv sync --locked
uv run pytest -q tests/integration/test_tools_state_interface.py
uv run pytest -q tests/integration/test_case_agent_boundaries.py tests/unit/test_case_agent_model.py tests/unit/test_case_agent_gates.py
```

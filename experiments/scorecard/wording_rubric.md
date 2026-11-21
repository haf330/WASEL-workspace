# Scorecard wording grader — rubric and model check (2026-11-21)

Status: **Approved (owner, 2026-11-21: "Yes to both. Build the grader and run the 5-message test.")**
for both (1) the four pass/fail marks below and (2) `anthropic/claude-sonnet-5.5` pinned to
`google-vertex/global` (ZDR on, no fallback) via OpenRouter.

This replaces the earlier 1–5 wording note in `latest/scorecard_design_2026-11-20.md` §3 with four
pass/fail marks per message, each with a short one-sentence reason. **Wording grades do not decide
story pass/fail**; `checks.py` stays the sole gating check until the grader is calibrated against
the owner's ratings and the owner approves any change.

## 1. Scope: what gets graded

Every outgoing WASEL message in a finished coordination run — questions, follow-ups, overdue
checks, reminders, decision updates/requests, and short or full reports to the Branch Manager.

- Grade the **whole message as the recipient sees it**, minus only the test-only
  `SIMULATED - no real delivery` line. Since rubric v2, lines the code adds (order line, details
  check, report endings, full-report headings) count only toward `right_language`; the list is in
  `grader_prompt.md`.
- The grader sees the message together with its **context**: recipient role, message kind, expected
  language, company record snapshot, prior conversation with timing, and (for reports) the story's
  approved `must_say` and `must_not_say` points.

## 2. The four pass/fail marks

**Rubric v2 (owner, 2026-11-21: "the grader should have a clear rubric that is hard to deviate
from"; "Yes, rewrite it").** The four marks are unchanged, but each is now a closed checklist of
numbered faults with exact tests, scoped by message type, in **`grader_prompt.md`** — the file
the grader sends to the model, and the one place to read or change the rules. A mark fails only
when a listed fault clearly applies (when unsure, pass). Since v2.1 the model writes its reason
first and then names one fault code (`S1`–`S9`, `C1`–`C7`, `L1`–`L5`, `N1`–`N6`) or `none`; the
mark passes exactly when it is `none` (the schema allows only that mark's codes). Its examples are
not taken from the 30 calibration messages.

Why v1 was replaced (calibration run, `runs/2026-11-21-grader-calibration.md`): open words
("concise, natural", "vague", "key facts") let the grader fail M14 for lacking "please"; report
rules were applied to a two-line reminder (M30); fixed code lines were marked as filler (M19,
M22); faults were listed "for example", so the list was open; the prompt opened with "strict";
and its examples were the calibration messages themselves. v1's text is in Git history
(`grader.py` before this change).

### Overlap with `checks.py`

A few items (`rule_plain_letters`, `rule_no_internal_ids`, `rule_no_system_labels`,
`rule_manager_as_you`) are already caught deterministically by `checks.py`. Keeping them in the
rubric's definitions ensures human ratings and grader marks stay intuitive on standalone messages
(including historical runs where `checks.py` did not run), while `checks.py` remains the exact,
free gate in `runner.py`.

---

## 3. Grader model — live OpenRouter price and terms check (2026-11-21)

Checked live against OpenRouter's public catalog (`/api/v1/models`, `/api/v1/models/<id>/endpoints`,
`/api/v1/endpoints/zdr`) and OpenRouter / Google Cloud / Anthropic documentation on **2026-11-21**.
No paid calls were made.

### Candidate comparison (Anthropic family — separate from Luna/OpenAI)

| Model slug | Recommended OpenRouter route | Listed price (input / output per 1M tokens) | Cache read / 5m write | Listed on OpenRouter `/endpoints/zdr`? | Advertises `structured_outputs`? | Notes |
| --- | --- | ---: | ---: | --- | --- | --- |
| **`anthropic/claude-sonnet-5.5`** *(recommended)* | `google-vertex/global` (`response_provider = "Google"`) | **$2.00 / $10.00** | $0.10 / $2.50 | **Yes** | **Yes** | Latest Sonnet (`2026-09-28`), cheaper than Sonnet 4.6, different family from Luna, fits `OpenRouterModel` ZDR + strict JSON schema. |
| `anthropic/claude-sonnet-4.6` | `google-vertex/global` | $3.00 / $15.00 | $0.30 / $3.75 | Yes | Yes | Older and 50% more expensive than Sonnet 5.5; no reason to pick over 5.5. |
| `anthropic/claude-haiku-5.5` | `google-vertex/global` | $0.10 / $0.50 (<100k) | $0.01 / $0.125 | Yes | Yes | 20× cheaper; worth testing only as a later cost-saving comparison after Sonnet 5.5 is calibrated. |

### Why `google-vertex/global` (and not `anthropic` direct or `amazon-bedrock`)

Checked live on `/api/v1/models/anthropic/claude-sonnet-5.5/endpoints` and `/api/v1/endpoints/zdr`:

- **`google-vertex/global`** (`response_provider = "Google"`): listed in OpenRouter's ZDR list
  **and** advertises `structured_outputs`, `response_format`, `max_tokens`, and `reasoning_effort`.
  Matches WASEL's existing `OpenRouterModel` contract (`allow_fallbacks: false`,
  `require_parameters: true`, `zdr: true`, `data_collection: "deny"`), and matches how WASEL's
  earlier Claude configs (`coordination-opus.toml`, `coordination-reviewer-haiku.toml`) routed
  Claude through OpenRouter.
- **`anthropic` direct** and **`azure/global`**: advertise `structured_outputs`, but are **not**
  listed in OpenRouter's `/api/v1/endpoints/zdr` endpoint today; `OpenRouterModel` refuses non-ZDR
  routes unless `zero_data_retention = false` is explicitly set.
- **`amazon-bedrock`**: listed in OpenRouter's ZDR list, but its endpoint metadata does **not**
  advertise `structured_outputs` (only `response_format`), so strict JSON Schema enforcement is
  unverified there.

### Fees and data-handling terms

- **OpenRouter pricing:** 0% markup on listed provider token prices; OpenRouter charges a **5.5%**
  platform fee (minimum $0.80) on standard credit purchases (8% on Business plan; BYOK has a free
  monthly allowance then 5%).
- **OpenRouter privacy:** prompt/response logging is off by default (opt-in); passing `zdr: true`
  and `data_collection: "deny"` restricts routing to ZDR-classified endpoints and opts out of data
  collection. **Exception:** OpenRouter screens all traffic in-flight for CSAM (flagged items may
  be retained for review/legal reporting, never for training). OpenRouter also treats transient
  in-memory prompt caching as compatible with ZDR.
- **Google Cloud Vertex AI (hosting Claude):** Google Cloud guarantees API prompts/responses are
  **never used to train** Google or third-party models. Automated abuse/safety classifiers may
  temporarily log traffic flagged for Acceptable Use Policy violations (safety-retention caveat).
- **Anthropic commercial terms:** Anthropic does not train on commercial API inputs/outputs.
- **Dataset boundary:** All scorecard and calibration runs use **synthetic/invented data only**
  (`dataset = "synthetic"`). Grading real Talabetak messages later still requires verified
  Talabetak data-handling permission and an explicit check of our OpenRouter account's privacy
  guardrails (same T001/retention boundary as the rest of WASEL).

### Estimated grading cost (`anthropic/claude-sonnet-5.5`)

Assuming ~1,500 input tokens (rubric + context + message) and ~250–500 output tokens (JSON with 4
marks, 4 short reasons, optional low reasoning): **~$0.0055 to $0.0085 per graded message**
(about 0.6–0.9 cents; longer full reports up to ~$0.011).

| Run | Messages graded | Estimated cost (Sonnet 5.5) |
| --- | ---: | ---: |
| Step 4 paid smoke try | 5 | **~$0.03 – $0.05** |
| 30-message calibration pass (1×) | 30 | **~$0.18 – $0.27** |
| 30-message calibration pass (2× self-consistency) | 60 | **~$0.36 – $0.54** |
| One quick-set run (8 stories, ~35 messages) | ~35 | **~$0.20 – $0.30** |
| One full 23-story × 3 tries run (~300 messages) | ~300 | **~$1.80 – $2.70** |

Keeping the wording grader as a **separate opt-in step** that reads a finished run keeps routine
runs cheap while allowing deep wording checks whenever needed.

---

## 4. Grader tool

- `experiments/scorecard/grader.py` — standalone CLI that reads a finished scorecard run folder
  (`results.json` + story files, and per-try SQLite transcripts when present), a finished
  coordination-play run folder, or `calibration_messages.md` / JSON message lists; grades each
  outgoing message with the approved rubric using `wasel_runtime.geography.openrouter.OpenRouterModel`;
  and writes `wording_grades.json` + `wording_report.md` (with per-mark pass rates, per-message
  reasons, and total USD cost). Does **not** edit `runner.py`, `checks.py`, or `WASEL/`.
- `experiments/scorecard/grader.toml` — explicit OpenRouter endpoint config for
  `anthropic/claude-sonnet-5.5` on `google-vertex/global` (`dataset = "synthetic"`,
  `zero_data_retention = true`, `provider_terms_checked = true`,
  `pricing_checked_at = "2026-11-21T00:00:00Z"`).
- `experiments/scorecard/test_grader.py` — offline pytest suite using a fake model/transport
  (finished scorecard runs, finished play runs, calibration parsing, schema validation, pass/fail
  aggregation, cost tracking, non-gating guarantee, error handling).

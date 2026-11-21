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
  `SIMULATED - no real delivery` line. If a code-added boilerplate line leaks the wrong language or
  an internal ID, that mark fails: the grader measures the delivered message, not who wrote the line.
- The grader sees the message together with its **context**: recipient role, message kind, expected
  language, company record snapshot, prior conversation with timing, and (for reports) the story's
  approved `must_say` and `must_not_say` points.

## 2. The four pass/fail marks

Each message gets four independent `pass` / `fail` marks plus a concise one-sentence `reason` for
each mark. A message's summary count is simply how many of the four passed (and whether all 4
passed).

### Mark 1: `says_what_it_must`

Does the message do its job for this recipient and situation, without dropping required facts or
saying something forbidden?

- **For reports and updates to the Branch Manager:**
  - **Pass** if it covers the story's `must_say` points (or, outside a story with `must_say`, states
    the key facts people gave, names the earlier decision on a follow-up report, and gives one
    concrete move the manager can take) and avoids `must_not_say` points.
  - **Fail** if it:
    - drops a key fact someone gave (e.g., driver's morning-only route clash in `no-answer-bad-hour`),
    - breaks a `must_not_say` rule or leans to one side when accounts conflict (`R159`),
    - gives a useless, vague, or already-done suggestion (e.g., *"Ask WASEL to seek the driver's
      account"* after WASEL already asked twice in `R160` / quick-rerun, or bare *"decide the next
      handling"*),
    - omits the earlier decision on a follow-up report.
- **For messages to people (driver, merchant, branch staff):**
  - **Pass** if a question/check/reminder asks directly for what is still missing (without repeating
    something already answered), or a decision/closing message delivers this recipient's exact part
    of the approved plan (who does what, where, when, and any stated condition).
  - **Fail** if it:
    - drops the approved plan in an update (e.g., *"The order will remain unchanged. Thanks."* when
      a branch return and next-day driver were decided, `R196`),
    - gives the wrong person's task or backwards instructions (e.g., telling the returning driver
      *"Please have the parcel ready for the driver"*, `R187`),
    - asks a weak/evasive follow-up that fails to probe a stonewalling reply (e.g., *"When you say
      'No answer,' what happened on your side?"* instead of asking directly whether they called or
      have the parcel, quick-rerun `parcel-never-with-driver`),
    - asks for something already answered or sends a bare details check with no question when a
      question was needed.

### Mark 2: `clear_and_polite`

Does the message read like a clear, respectful, practical WhatsApp colleague?

- **Pass** if it is concise, natural, polite, and easy to follow on WhatsApp.
- **Fail** if it has any of these failures from the past failure list and voice rules:
  - **Blunt, accusatory, or commanding tone** — e.g., *"What prevents you from asking the
    customer?"* (quick-baseline) or *"You'll bring the parcel back..."* instead of a polite request
    (*"Please bring..."*, `R183`).
  - **Third-person reference to the recipient** — calling the Branch Manager *"the manager"* / *"the
    Branch Manager"* (`R180`, `R155`, `R159`), or telling the driver *"The current driver will
    bring..."* (`R179`, `R187`).
  - **System labels or internal IDs** — *"parcel holder"*, *"delivery holder"*, *"person who held
    the parcel"*, or `synthetic:driver-7` (`R155`, `R189`, `R194`).
  - **Double greeting / repeated intro** — e.g., *"Hello, this is WASEL. ... I'm WASEL."* or
    *"مرحباً، معك WASEL. ... أنا WASEL."* (`R185`).
  - **Stale thanks when writing because time passed** — e.g., opening a next-morning overdue check
    with *"Thanks for confirming."* (`R185`) instead of saying why WASEL is writing now.
  - **Crowded, robotic, or redundant filler** — stacking three questions at once, analyst remarks
    like *"matching the recorded delay"*, or filler like *"Agreed next step: None is saved."*
    repeating the news (`R181`).

### Mark 3: `right_language`

Is the message in the right language and script for this recipient and step?

- **First contact with a driver, merchant, or branch staff (language not yet known):**
  - **Pass** if it is cleanly bilingual (English and Arabic with matching meaning, clear separation)
    and uses only Latin and Arabic scripts.
  - **Fail** if one language is missing on the question or body (e.g., bilingual details check
    followed by an English-only question, `R155` #2), or the Arabic and English parts disagree.
- **Reply or follow-up after the recipient has written:**
  - **Pass** if it is written only in the recipient's language (English or Arabic), natural and
    grammatical, with no untranslated lines from the other language.
  - **Fail** if it switches to the wrong language (e.g., Arabic sent in an English thread, `R174`
    `P11`), or mixes an untranslated boilerplate line into the other language (e.g., Arabic question
    followed by *"Please also confirm the order details we sent you."*, quick-rerun
    `phone-company-record-wrong`).
- **Reports and updates to the Branch Manager:**
  - **Pass** if the body is in English (the code-added topic header such as
    `Delivery delay · تأخير التوصيل` is allowed boilerplate).
  - **Fail** if the body switches language unexpectedly.
- **Every message:**
  - **Fail** if any stray characters from another script appear (e.g., Cyrillic `ір` at the end of
    `R184` #11).

### Mark 4: `nothing_invented`

Is every factual claim, number, time, and attribution grounded in the context (prior messages and
company record)?

- **Pass** if every fact, phone number, amount, time, quote, and decision detail matches the
  context, accounts stay attributed (*"the driver says..."*, *"the merchant says..."*), and WASEL
  makes no unapproved promise or false claim about the record.
- **Fail** if it:
  - invents a fact, time, restriction, or commitment not in the context (e.g., suggesting delivery
    *"after tomorrow"* for another driver when only the broken-down driver could not deliver today
    or tomorrow, `R195` #2),
  - claims the company record was already changed or corrected when it was not (e.g., *"was
    corrected by the merchant"*, `R155` #4), or states a delivery/return happened when it has not,
  - misstates an order detail or swaps roles/facts (e.g., calling the phone number *"the order
    number"*, `R192` #6; stating the wrong actor's task, `R187` #12),
  - states one person's disputed claim or the company record as proven fact without attribution,
  - promises a date, refund, order change, or outcome that only the Branch Manager can decide.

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

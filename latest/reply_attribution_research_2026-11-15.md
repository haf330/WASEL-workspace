# Reply attribution research: one thread, several open cases (2026-11-15)

Research only. No product decision is recorded here. Sources were read on 2026-11-15.

**Summary.** The best attribution signal comes from the channel itself, not from the
text. On WhatsApp, a tap on a reply button or list row comes back with a `context.id`
naming the exact message that held the control. It also returns a developer-set ID
of up to 256 (button) or 200 (list row) characters, which can carry the case ID. A
list message can offer up to 10 rows. That is enough to replace the free-text "which
order and issue?" hold with a one-tap choice of order numbers. The send response
returns a `wamid`, and that same ID appears in later webhooks, so storing each
outbound `wamid` against its case lets the router map any reply that carries a
`context.id`. Meta's current pages do not clearly document that a *free-text
swipe-reply* carries `context`. Twilio documents that it does for its WhatsApp
senders (7-day limit), so treat it as likely but unverified from Meta. Helpdesks avoid
the problem. Zendesk, Intercom and Freshdesk keep one open conversation or ticket per
WhatsApp contact, and they split it by time or status, not by topic. Email threading
uses unique message IDs plus a bracketed ticket token as a fallback. Research on
abstention supports the "ask when unsure" design. Verbalized LLM confidence is
overconfident, and agreement across several samples is a better signal.
Conformal-style "ask when more than one option survives" fits a setting where a wrong
attachment is costly.

## 1. WhatsApp Business Cloud API

**Message IDs and mapping**
- The send response holds a `messages` array whose `id` is the WhatsApp message ID
  (`wamid`). It "appears in associated messages webhooks, such as sent, read, and
  delivered". The response only means the request was accepted.
  https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/send-messages.md
- The business can send a contextual reply by setting `context.message_id` to an
  earlier `wamid`. The quote bubble does not show if that message was deleted or moved
  to long-term storage, "typically" after 30 days. It also does not show for template
  messages.
  https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/contextual-replies.md

**Inbound `context`**
- Interactive replies (`button_reply`, `list_reply`) carry `context.from` (the
  business number) and `context.id`, the "WhatsApp message ID of the message
  containing the button the WhatsApp user tapped".
  https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/reference/messages/interactive.md
- Template quick-reply taps arrive as `type: button` with `button.payload` and
  `button.text`, plus the same `context.id`.
  https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/reference/messages/button.md
- The current Meta text-message reference documents `context` only for the
  "Message business" product button (`id`, `from`, `referred_product`) and for
  forwarded messages (`forwarded`, `frequently_forwarded`). It does not document
  `context` for a user who swipes to quote one of our messages.
  https://developers.facebook.com/documentation/business-messaging/whatsapp/webhooks/reference/messages/text.md
- **Not verified from Meta:** that a free-text swipe or quote reply carries
  `context.id`. Twilio, a WhatsApp provider, states in its own changelog that
  inbound WhatsApp replies include `OriginalRepliedMessageSid` and
  `OriginalRepliedMessageSender`. This applies "only" to replies to messages sent
  within the last 7 days.
  https://www.twilio.com/changelog/whatsapp-inbound-messages-will-now-include-reply-context
  Provider 360dialog shows `context {from, id}` only in button, product, flow and
  order examples, not in plain text examples.
  https://docs.360dialog.com/docs/messaging/webhook/webhook-reference
  Test this with a real number before relying on it.

**Reply buttons (service message)**
- Up to 3 buttons. Title up to 20 characters, and titles must be unique. Button ID
  up to 256 characters. Body is required, up to 1,024 characters. Footer up to 60.
  The tap returns `button_reply {id, title}`.
  https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/interactive-reply-buttons-messages.md

**List messages (service message)**
- Up to 10 sections and up to 10 rows in total. Row title 24 characters. Row ID 200.
  Row description 72 (optional). Header 60, body 4,096 (required), footer 60.
  Button label 20, section title 24. The choice returns `list_reply {id, title,
  description}`.
  https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/interactive-list-messages.md

**24-hour window and templates**
- A user message or call opens a 24-hour customer service window, and each new
  message resets it. While it is open, the business may send service messages,
  including list and reply-button messages. After it closes, only pre-approved
  templates can be sent.
  https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/send-messages.md
- Templates allow up to 10 buttons in total and up to 10 quick-reply buttons. A
  quick-reply label is up to 25 characters, and the body is up to 1,024 characters.
  The components page does not say whether quick-reply payloads can be set per send
  (not verified).
  https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/components.md
- Meta's pricing pages say service-message pricing changes from 2026-10-01. The
  amounts were not checked here.
  https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/non-template-messages.md

**Threading guidance**
- No official Meta guidance was found on attributing replies across several topics
  in one chat. The only documented mechanisms are `context` and interactive IDs.

## 2. Email-style threading

- RFC 5322 §3.6.4: `Message-ID` "MUST be a globally unique identifier". A reply's
  `In-Reply-To` holds the parent's Message-ID(s). `References` is the parent's
  References (or its single In-Reply-To) followed by the parent's Message-ID.
  https://www.rfc-editor.org/rfc/rfc5322#section-3.6.4
- Zendesk threads an incoming email by matching its headers against message IDs on
  tickets. It also looks for an encoded ticket ID in the body, written in square
  brackets (example `[1G7EOR-0Q2J]`), or in the receiving address.
  https://support.zendesk.com/hc/en-us/articles/8396827889946-How-are-incoming-emails-threaded-to-tickets
- Zendesk adds the encoded ID to outbound notifications by default. Threading fails
  if a mail provider strips the headers. Wrong threading happens in practice, and
  Zendesk keeps a help article on it.
  https://support.zendesk.com/hc/en-us/articles/4408821051034-Why-do-emails-thread-to-the-wrong-ticket
- Freshdesk matches `Message-ID`/`In-Reply-To` and other identifiers such as the
  subject. A reply with no matching identifier creates a new ticket.
  https://support.freshdesk.com/support/solutions/articles/50000011687-understand-threading-logic
- The lesson: a machine-readable token that the reply carries back is primary, and
  content matching is the fallback. Our "Order SIM-..." prefix is a token, but
  people do not echo it, while email clients copy headers automatically.

## 3. Helpdesks with messaging channels

- **Zendesk:** multi-conversations (several parallel conversations, each its own
  ticket) exist for the Web Widget and SDKs. They "are not available for social
  messaging channels".
  https://support.zendesk.com/hc/en-us/articles/8008427696410-Allowing-multiple-conversations-for-your-end-users
  On social messaging, a reply moves a Pending or Solved ticket back to Open. A
  ticket closes 28 days after Solved, and a later message creates a new ticket.
  https://support.zendesk.com/hc/en-us/articles/6088892450586-Conversational-styles-in-messaging
  Side conversations are separate threads (email, Slack, Teams, child tickets)
  with *other* parties, kept apart from the customer thread.
  https://support.zendesk.com/hc/en-us/articles/4408844206746-About-side-conversations
- **Intercom:** "WhatsApp conversations exist as a single thread in WhatsApp". A
  setting decides after how long new messages *in a closed conversation* start a
  new Intercom conversation.
  https://www.intercom.com/help/en/articles/9881312-using-whatsapp-as-a-channel
- **Freshdesk:** WhatsApp messages inside a threading interval (24 hours by
  default) join the existing ticket. Later ones create a new ticket. WhatsApp
  tickets cannot be merged.
  https://support.freshdesk.com/support/solutions/articles/238137-whatsapp-for-business-integration
- **Not found:** none of these vendors documents a bot or rule that asks "which
  ticket?" when one WhatsApp contact has several open tickets. They avoid the
  problem by having one open thread per contact and splitting by time or status.
  This is weak evidence that per-topic routing within one chat is uncommon and
  not a solved product feature.

## 4. Routing with abstention and clarification

- **Reject option, risk and coverage.** Geifman and El-Yaniv (2017) turn a
  classifier into a selective one that rejects inputs so that a chosen error rate
  holds with high probability. This trades coverage for guaranteed risk.
  https://arxiv.org/abs/1705.08500
- **Abstention under shift.** Kamath, Jia and Liang (2020) found that a model's own
  probabilities are overconfident out of domain. A separate calibrator trained to
  predict errors answered more questions at the same accuracy (56% vs 48% at 80%).
  https://aclanthology.org/2020.acl-main.503/
- **Do models know what they know?** Kadavath et al. (2022) found large models are
  fairly well calibrated on well-formatted multiple-choice questions and can judge
  their own answers. Calibration is weaker on new tasks.
  https://arxiv.org/abs/2207.05221
- **Verbalized confidence.** Tian et al. (2023) found that for RLHF chat models,
  stated confidence was often better calibrated than token probabilities.
  https://arxiv.org/abs/2305.14975
  Xiong et al. (2023, ICLR 2024) found verbalized confidence is overconfident.
  Sampling several answers and measuring their agreement reduces this, but no
  single method wins everywhere.
  https://arxiv.org/abs/2306.13063
- **Sampling agreement.** Wang et al. (2022) showed that sampling several reasoning
  paths and taking the majority answer improves accuracy. The share of samples that
  agree is a natural confidence signal.
  https://arxiv.org/abs/2203.11171
- **Ask when more than one option survives.** Ren et al. (2023, KnowNo) use
  conformal prediction over an LLM's candidate options. The robot asks for help
  when the prediction set has more than one option, with a statistical guarantee
  on success rate. This maps directly to "several cases plausibly match, so ask".
  https://arxiv.org/abs/2307.01928
- **When to clarify.** Kuhn, Gal and Farquhar (2022, CLAM) found models rarely ask
  about ambiguous inputs and answer wrongly instead. A detect-then-ask prompt raised
  accuracy. https://arxiv.org/abs/2212.07769
  Zhang and Choi (2023) found that targeting clarification by uncertainty over
  intents roughly doubled the gain of random clarification at a 10% asking budget.
  https://arxiv.org/abs/2311.09469
- **Reply structure in chat.** Kummerfeld et al. (2018/ACL 2019) annotated reply
  links in multi-party chat. Conversation disentanglement is a hard task even with
  rich context. https://arxiv.org/abs/1810.11118

## 5. Privacy-safe disambiguation

- **No primary source found** that documents a specific pattern for asking "which
  order?" without revealing order details. The points below are general principles.
- GDPR Art. 5(1)(c), data minimisation: data must be "limited to what is necessary".
  Art. 5(1)(f) requires appropriate security.
  https://eur-lex.europa.eu/eli/reg/2016/679/oj (text read at https://gdpr-info.eu/art-5-gdpr/)
- WhatsApp interactive controls separate what is shown from what is returned. The
  row or button `id` (not shown to the user) can carry an opaque case key. The
  title and description (24/72 or 20 characters) hold only what the person needs
  to choose.
  https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/interactive-list-messages.md
- Inference, not sourced: all listed cases already belong to this person's thread,
  so showing their own order numbers to them is low risk. The risk is mainly a
  shared or lost phone and long descriptions. Order number plus a neutral issue
  label ("Delivery attempt", "Cancellation") keeps disclosure minimal.

## Implications for the router (ranked)

1. **Store every outbound `wamid` with its case ID, and route by `context.id`
   first.** If a reply carries `context.id` that maps to an open case on this
   thread, attach it by code with no LLM. Basis: §1 send response and interactive
   `context`. Trade-off: guaranteed for button and list taps. For free-text swipe
   replies it is only documented by Twilio (7-day window), so it needs a live test.
   It should never be a *required* signal, because many people do not swipe.
   Rule: if `context.id` points to a case that is now closed, hold. Do not
   reattach.
2. **Replace the free-text hold with an interactive choice.** Send buttons when
   there are 2–3 candidate cases and a list when there are 4–10. Titles are order
   numbers. Descriptions are short neutral issue labels. Row IDs are opaque
   case keys. Add one "Something else" option. Basis: §1 limits and §4 (asking is
   cheap when it costs one tap). Trade-offs: works only inside the 24-hour window,
   which a reply always opens. More than 10 cases needs paging or a narrowed list.
   The reply being held still has to be attached after the tap, so keep it pending
   and link it to the choice.
3. **Keep "ask when more than one case survives" as the core rule.** This is
   KnowNo's set-size rule (§4). Attach only when exactly one case remains
   plausible after code checks and the model. Trade-off: some unnecessary
   questions remain, which the owner accepts because wrong attachments cost more.
4. **Add the one-awaiting-reply shortcut (owner item c), but limit it.** Apply it
   only if exactly one case has an unanswered question to this person, the reply
   names no other order, and the reply comes within a set time of that question.
   Basis: helpdesks attribute by recency and status within a time window (§3).
   Trade-off: a person may answer an older question or raise a new problem. The
   time limit and the "names no other order" check reduce that risk without
   removing it.
5. **Give the router each case's recent exchange (owner item a).** Include the last
   question asked and earlier replies, with clear per-case delimiters. Basis: §4
   (disentanglement and clarification work better with context). Trade-off: longer
   prompts, and some risk of the model matching on surface overlap. Keep the
   quoted-span check.
6. **Use sampling agreement, not verbalized confidence, as the extra gate.** Run
   the routing call 3–5 times, or with varied case order, and attach only on
   unanimous or near-unanimous agreement. Basis: Xiong et al. and Wang et al.
   (§4). Trade-off: 3–5 times the cost and latency for multi-case replies only.
   Shuffling case order also tests for position bias.
7. **Relax the code check as agreed (owner item b), and keep it conservative.**
   Require that the quoted words exist, the case is open on this thread, and no
   other order number appears. Add: hold if two cases' quoted spans overlap or both
   claim the whole reply. Basis: selective prediction (§4). Measure the error rate
   on attached cases separately from the coverage rate.
8. **Set thresholds from data, not by feel.** Expand the 8×3 patterns into a
   labelled set. Report coverage (share attached) and risk (wrong attachments among
   attached), and choose the agreement threshold that keeps risk near zero. Basis:
   risk-coverage framing (§4). Trade-off: needs more invented and, later, real
   cases. A small set cannot prove a near-zero error rate.
9. **Learn from email threading for templates.** When a case must start
   outside the window with a template, give its quick-reply buttons case-specific
   payloads if per-send payloads prove possible (unverified, §1). Otherwise rely
   on `context.id` from the template's button tap.

## Addendum — Decisions API through OpenRouter (2026-11-15)

- OpenAI's Decisions API (`POST /v1/decisions`) returns typed answers: a predicate
  probability, a choice from a fixed set with per-option probabilities and a confidence,
  or a score. It runs only `gpt-6-luna`, charges $0.10 per million input tokens and nothing
  for output, and cannot return free text or quoted spans.
  https://developers.openai.com/api/docs/guides/decisions.md
- OpenRouter serves it as `openai/gpt-6-luna-decisions` through its own alpha endpoint
  `POST https://openrouter.ai/api/alpha/decisions` (fields `model`, `state`, `questions`;
  answer types `noul`, `choice`, `score`; the shape "may change"). Its public endpoint list
  showed two providers on 2026-11-15, Azure and OpenAI, both $0.0000001 per input token and
  $0 output. The request accepts the standard `provider` preferences, including `zdr` and
  `data_collection`; whether a zero-data-retention endpoint serves this model was not shown.
  https://openrouter.ai/docs/api/api-reference/alphadecisions/submit-a-decisions-request.md
  https://openrouter.ai/api/v1/models/openai/gpt-6-luna-decisions/endpoints
- OpenRouter's guide says decision models return "calibrated probability distributions" but
  gives no method or metrics; OpenAI's guide recommends setting thresholds from your own
  labelled examples. https://openrouter.ai/docs/guides/features/decisions
- Checked live on 2026-11-15 (M119): with `zdr: true`, `data_collection: deny` and no fallbacks,
  the Azure endpoint is BYOK-only and the OpenAI endpoint has no zero-retention route, so both
  requests were refused before any model ran. See `experiments/coordination-decisions-check/`.


## Teammate review notes — Moustafa (2026-11-15)

*(Added after M127 and M135; relevant to the upcoming message-routing and conversation-memory design.)*

- **Context, RAG, and same-question collisions:** Not against LLM-based reply routing, and `ReplyRouter` already receives `conversation_with_this_person`. However, almost all router test items are single-turn (`19/21` in `cases.json`, `17/18` in `heldout.json`), and thin single-question matching is brittle if WASEL asks the same question on two open orders (which M127 saw on `H01` and open *"what happened?"* questions beside specific ones). Giving the agent/router richer order/case metadata, cross-person context, or retrieval/RAG over relevant case history and behavior rules would make disambiguation much more grounded.
- **Digital manifest (Talabetak):** We know Talabetak has a digital manifest. Direct access to it changes coordination significantly: custody, driver/route assignment, branch arrival/departure scans, and fee status can be read from the manifest instead of asked over WhatsApp—reducing message volume and reply-routing ambiguity, and shifting investigations toward exceptions (while keeping in mind that scans can lag behind physical handoffs).
- **Batch multiple orders into one numbered message (good for 3+ orders):** Instead of 3 separate messages, send one—e.g. `"Hi, quick check on 2 orders: (1) #4001 – Hamra (Ahmad), (2) #4002 – Ashrafieh (Sara). Where is each parcel?"` Even if they reply free-text (`"1 is with me, 2 is at the branch"`), it stays one coherent exchange rather than racing threads.
- **Include real-world anchors in both the message and the router (for parallel cases):** Drivers rarely remember `SIM-4001`, so include Area + Customer name + Merchant in WASEL's question (`"#4001 (Hamra – Ahmad): where is the parcel?"`) and pass those fields into `ReplyRouter` (which currently only receives `case_id`, `order_number`, `issue`, and `conversation_with_this_person`) so replies like `"the Hamra one"` or `"Ahmad's order"` have the facts needed to match.
- **Lean on WhatsApp-native anchoring (`reply_to` / interactive buttons):** `coordination/agent.py` already checks `reply_to` and tap `choice` before calling `ReplyRouter`. If Talabetak's WhatsApp CRM (`T009`) supports interactive buttons/lists or reliably forwards quoted `reply_to` IDs, that gives deterministic routing for parallel cases too.
- **Caveat on strict per-person queueing:** Asking one order at a time eliminates collisions, but we cannot guarantee a driver will be available/responsive every time—strictly queueing would create a backlog for every order ask.

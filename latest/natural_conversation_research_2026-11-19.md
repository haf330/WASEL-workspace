# Natural, two-way conversation — research and proposals (2026-11-19)

Owner (haf330): messages across WASEL feel robotic; the agent should feel human and also be a
useful chatbot. People in coordination should be able to ask for updates and suggestions and
have a normal conversation, not only answer the agent's questions. Research only; nothing is
decided or built. Sources were read on 2026-11-19; vendor pages are practice, not evidence.

## What others do

**Conversation design basics (Google).** Google's conversation design guide
(<https://developers.google.com/assistant/conversation-design/learn-about-conversation>) rests
on the cooperative principle: people treat a bot like a person, so it must follow human
conversation norms. Its four rules: say only what you can back up; give what is needed to move
forward, no padding or repeating; keep each turn about the current need; use plain everyday
words. It also says: one question per turn, track context so follow-ups like "what about the
other one?" work, vary wording on messages people see often, keep error recovery short, and
avoid technical words ("Invalid", "Transaction complete").

**Writing an agent's voice (Intercom Fin, a leading support agent).** Intercom's guidance
(<https://www.intercom.com/help/en/articles/10560969-fin-guidance-best-practices-and-examples>,
tone settings at <https://www.intercom.com/help/en/articles/13177409-customize-fin-ai-agent-tone-of-voice-and-answer-length>):
describe the tone concretely, not "be friendly"; give sample wording for hard moments such as
frustration; write rules as if briefing a new team member, one purpose each, with when/then
conditions; give a positive alternative instead of only "don't"; set answer length separately;
fix exact wording only where it must be verbatim; let tone change with the situation (more
empathy in a complaint). Intercom says generic or robotic answers give a poor experience.

**Keeping business rules in control while the conversation is free (Rasa CALM).** Rasa's
LLM framework (<https://rasa.com/docs/rasa-pro/concepts/conversation-repair>,
<https://www.rasa.com/docs/reference/primitives/patterns>) keeps the business steps as fixed
flows; the language model only understands the person and talks. Standard "repair" patterns
cover what real people do: change topic mid-task and come back (digression), small talk,
clarification, corrections, "I can't help with that", and handing over to a human. The model
cannot change the flows themselves.

**Agents that talk and act (Anthropic).** "Building effective agents"
(<https://www.anthropic.com/engineering/building-effective-agents>): customer support suits
agents because it mixes conversation with actions and data look-ups (order history, records);
route different kinds of messages to handlers tuned for each; design tools carefully; keep
human checkpoints. OpenAI's agent guide
(<https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf>)
describes the same pieces: tools for reading data, guardrails, and handoff to people.

**WhatsApp business practice (Meta and vendors).** Meta presents its own business AI as a chat
that feels like a real person, with a human able to step in, and with a voice set to the
business's tone; it warns against over-messaging. Vendors advise 3–4 concrete voice traits and
leaving complex issues to people. Free-form replies are allowed within 24 hours of the
person's last message; outside it, approved templates (WhatsApp rules already in our CC8).

**Does warmth help? (research).** Experiments find empathic, warm agents are rated warmer,
more competent and more satisfying (for example a three-study consumer paper, n = 643; survey
<https://arxiv.org/pdf/1904.02743>). One caveat matters for us: very casual styles can feel out
of place in goal-focused work, so warm but brief fits operations better than chatty.

**Arabic, Lebanese and Arabizi.** No Lebanese customer-service study was found. A 2025 paper
(<https://arxiv.org/html/2502.20973v1>) tests five models on Arabizi, including Lebanese, and
finds quality varies; an Algerian-dialect agent (DziriBOT, <https://arxiv.org/html/2602.02270>)
faces the same mixing of scripts and languages. Vendor practice: reply in the script and
dialect the person used. We must test this ourselves.

## What WASEL does today (from the code)

- **Code writes the frame of most messages:** a header on every coordination message (order
  number, often twice, customer name, case type, sometimes in two languages), the details check,
  "Will you do this? Please reply.", notices, buttons and many order-chat and pickup replies.
- **English and Arabic side by side** until a person's language is known.
- **The decider's questions go out as written**, in an investigator's register; no shared voice.
- **Inside an open case**, the agent can `tell` someone the answer to what they asked, within
  what that person may hear. There is no explicit handling of updates, suggestions, small talk,
  or returning to its own question after answering.
- **Outside a case**, a reply to a closed case is saved and wakes nothing (silence). Drivers and
  managers cannot ask WASEL anything without an open case; merchants get the menu (order or
  pickup) and cannot ask about an existing order.

## Proposals

1. **One voice guide for every agent (low risk).** Written the way Intercom advises: 3–4 traits
   (for example: warm, brief, practical, respectful), concrete sample wording for common moments
   (thanks, apology for a wait, bad news, a frustrated person), names instead of codes, the
   person's own language, dialect and script. Shared by order chat, pickup and coordination.
2. **Rewrite the code-written messages (low risk).** Order details once per conversation, then
   "Rana's order" in plain words; drop the bilingual pair once the language is known; softer
   notices and buttons; varied wording for messages people see often. Exact facts (numbers,
   amounts) stay code-checked.
3. **Two-way inside a case (medium).** Treat a person's question as a normal turn: answer it
   from the case facts they may hear (status, what happens next, a suggestion within their
   role), acknowledge, then come back to WASEL's own question if one is open (Rasa's digression
   pattern). Small talk gets a short friendly reply. Anything WASEL cannot answer goes to a
   person (staff or the Branch Manager) instead of silence.
4. **"Ask WASEL" outside a case (larger, needs decisions).** A merchant asks "where is my order
   for Rana?", a driver asks "what's next on this order?", a manager asks "what's open in my
   branch?". Answered from company reads (status, history) with per-role limits; this is a new
   capability and depends on the company connection (T009) for real data.
5. **Measure it (needed first).** About 20 real messages from our runs, rated by the owner on a
   short rubric (natural, clear, right length, respectful, correct), plus an automatic check
   with the same rubric, so changes can be compared. Later, feedback from Talabetak staff.
6. **Later, if 1–2 are not enough:** a separate writing step that turns the decider's content
   into the message, with code checks that facts survive.

## Decisions for the owner

- Who may ask what (merchants about any of their orders? drivers? managers about the branch?).
- Whether WASEL may make suggestions to merchants and drivers, or only to the Branch Manager.
- How WASEL introduces itself and whether it says it is an assistant (also in the rules form).
- Dialect: Lebanese Arabic and Arabizi by default when the person writes that way?
- Real examples: a few anonymized Talabetak WhatsApp chats would ground the voice guide.

Recommended order: 5, then 1 and 2 together, then 3; 4 after the decisions above and once real
company data is reachable.

## Owner decisions, 2026-11-19

- **NC1 Scope now: inside coordination only.** People in a case may ask about it, for example
  its progress, and get an answer. Answers stay careful: only what that person may hear, no
  other person's details or internal steps (the existing "what they may hear" limit).
- **NC2 "Ask WASEL" outside a case is deferred** (proposal 4): it adds cost and the owner will
  discuss it with Talabetak first.
- **NC3 It introduces itself as WASEL.**
- **NC4 Replies only in English or Arabic**, while understanding whatever people write
  (dialects, Arabizi, mixed). This revises current behaviour where order chat and pickup also
  reply in Arabizi; the change applies when the voice work is built.
  *Revised 2026-11-23 for order chat (owner, Moustafa's session, OC4):* Arabizi may get English
  or Arabic, but one language per order; Arabic script still gets Arabic.
- **NC5 No real Talabetak chat examples for now**; the voice guide is written from our own runs.
- NC6–NC11 (suggestions within our rules, label once, one order confirmation, automated records
  unchanged, structured first messages, names): see `naturalness_baseline_2026-11-19.md`.

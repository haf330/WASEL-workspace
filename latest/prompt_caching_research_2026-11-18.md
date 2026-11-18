# Prompt caching — sources, tests and what we built (2026-11-18)

Owner request: build caching for coordination first, backed by sources or what others do.

## What the sources say

**OpenAI's prompt caching guide** (primary source for our model, GPT-6 Luna)
<https://developers.openai.com/api/docs/guides/prompt-caching>, read 2026-11-18:
- Reuse needs the whole start of the request to match exactly, from the first token.
- The provider only saves and looks up at certain **boundaries**. By default (implicit mode)
  there is one save point: the end of the latest message. Lookups check that point, up to 20
  earlier message endings and any explicit markers. Extending a message past a saved boundary
  usually prevents reuse of it.
- Explicit markers (`prompt_cache_breakpoint`) add save points, up to four per request.
- Minimum 1,024 tokens. Default lifetime 30 minutes; 12 hours only on the Responses API.
- Prices on GPT-5.6 and later: saving costs 1.25 times the input price (instead of, not in
  addition to, the normal price); reuse costs 0.1 times.
- Advice: stable instructions first, changing parts (times, user data) last; append new
  messages instead of rewriting history; keep schemas stable; add a marker after stable
  content when the default save point lands on changing content.

**OpenRouter's caching page** (our gateway) <https://openrouter.ai/docs/features/prompt-caching>:
- OpenAI caching is automatic. A text block with Anthropic-style
  `cache_control: {"type": "ephemeral"}` is converted to an OpenAI `prompt_cache_breakpoint`.
- Usage reports `cached_tokens` (reused) and `cache_write_tokens` (newly saved).
- It does not say whether Azure honours per-block markers; we tested that (below).

**What others do.** Manus ("Context Engineering for AI Agents", manus.im blog) calls the cache
hit rate the most important production measure for an agent. It says one changed token breaks
reuse from that point, warns against a timestamp at the start of the prompt, keeps the context
append-only with stable JSON key order, and places markers where a provider needs them.

## Our tests (Azure, through OpenRouter)

1. Four calls, same instructions (USD 0.002): sending the same message again reused all of it;
   adding text to the end of a message reused only the instructions; adding a separate new
   message reused everything before it. This matches the guide's save points.
2. Split case, with and without markers (six calls, under USD 0.002): without markers only the
   instructions were reused; with a marker on the last case message, 96% was reused and the
   call cost about a third as much.
3. Paid S4 with the change (app SV63): coordination reused 77% of prompt tokens (44% before);
   input cost about halved (about USD 0.0040 instead of 0.0077). The total stayed about the
   same (USD 0.0132 vs 0.0141) because this run's output was 40% larger, which varies by run.
   The case passed and ended in an agreed next step.

## What we built (coordination only)

The decide and report calls send the case file as several messages: background (rules card,
playbook, role limits, record, case, opening messages, people), then each case message as its
own part, then the current state, with one marker on the last part before the state. The
model sees the same keys and values; one sentence in the background says the parts form one
case file. The model adapter records `cache_write_tokens`; the runner report shows reused and
written tokens and real cost per kind of work.

## Limits and open points

- Real cases are slower than tests: a driver may answer after the 30-minute lifetime, so
  reuse across wakes will be lower than in S4; reuse within a wake (two decide calls in a
  row) stays. The instructions stay warm while traffic is steady.
- The order chat is unchanged (smaller prompts, separate decision). The same method applies.
- Decision check (owner "Yes, run them"): the three question sets, 3 samples each, after the
  change: cancellation R169 36 of 36 acceptable (before 35 of 36), delay R170 22 acceptable and
  2 other (an extra company read; before 24 of 24), over-asking R171 15 of 15 (before 13 of 15).
  No unacceptable answer. Reuse 80–86%; USD 0.057 for 75 calls.

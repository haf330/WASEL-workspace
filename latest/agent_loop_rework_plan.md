# Coordination agent loop rework — plan

Status: **approved by the owner**, 2026-11-28 ("Approve, push it"; haf330's session). No app
code is changed by this plan itself; step 1 is the next work. It rests on
[the loop research](research/agent_loop_design_research_2026-11-28.md), the
[September findings](research/talabetak_order_export_findings_2026-11-28.md) and the current
investigator (`WASEL/src/wasel_core/coordination/investigation/`, points design, M156 onward).
All decisions below were settled with the owner in chat on 2026-11-28 unless marked open.

## Why

Today each wake runs about 12 separate model calls (decide, write message, write memory,
translate, write report, read decision, read commitment, and others). The message writer sees
only a brief, not the conversation. The prompts hold about 54,000 characters and about 190
never/always/must rules. Faults seen in recent plays follow from this: the merchant was never
asked the key fact; an invented "the branch won't arrange another attempt"; the order-details
check sent to the manager; about 10 messages to the manager in one story; no reminder after
silence; needless "do you agree" questions.

Goal (owner): an agent that is intelligent, coherent, realistic and actually useful. Single
agent or not is chosen by that test, not by preference.

## The design

### 1. Loop
- Nothing runs between events. Code wakes a case on a company step, a message, a timer or the
  manager's reply. Events close together are grouped into one wake.
- A **wake** runs until the agent has nothing more to do. Inside it, the agent takes **steps**;
  each step is one model call that may use one or more tools.
- One case agent covers every stage: finding the cause, reporting, reading the manager's
  decision, following up. Deciding and writing happen in the same step.
- Working out which order a reply belongs to stays separate, before the wake (today's router).
- **New events mid-wake** (owner's idea): code adds them before the agent's next step. A message
  drafted before the news is paused: send, change or drop. What was already sent is shown as
  sent. At most about 3 events join one wake; then it ends and a fresh wake starts.

### 2. Memory (four layers, all kept by code)
1. **Full record**, forever, never shown whole: every message, company step, action, model call
   and refusal. Mostly exists today (messages, trace).
2. **Case file**, open to close, built by code from the record and rebuildable:
   company steps with local time and "how long ago"; people with role, language and state
   (waiting on us / we wait on them, silent for how long / done); facts with who said them, the
   message and the time, replaced facts kept but hidden; the question log (asked what, when,
   what reply it expects, answered or not); what WASEL told each person; plans numbered and
   marked proposed, approved, changed or out of date; promises and watches; the agent's own
   short note, rewritten at each wake and shown with its time.
3. **Wake memory**, dropped after the wake: reasoning and lookups. What matters must be saved
   as a fact or in the note.
4. **Long-term**, across cases, **facts only, never behaviour lessons**: each person (language,
   role, usual reply speed, past cases and outcomes), each order (closing card written by code:
   cause, plan, decision, outcome), each branch (manager, who answers).

**What the agent sees each step**, top to bottom: fixed instructions (cached); the guide for
this reason and this stage; "Now is T, Beirut; woken because X"; what changed since it last
acted; the case file view; each person's conversation word for word (only long cases shorten
older messages, keeping any a current fact cites); two or three long-term lines per person.
Target about 20,000 tokens a step; above about 40,000 the oldest messages shorten.

### 3. Instructions
Seven parts: purpose; about 11 goals, each with its reason; the people (who knows what, who
can do what, who talks to whom: customers only with the driver and the merchant, drivers call
customers on the way with the parcel, undelivered parcels go back to the branch at day end);
hard limits, each with a one-line reason (code enforces them anyway); a guide per reason; how
to write (short WhatsApp, everyday words, their language, answer what they just said first);
3 to 5 worked examples of reasoning, written fresh, never copied from plays.

First goal list (to be drafted in full for owner review, one by one): find the real cause from
those who know; deliver on this trip if possible, else find an agreed next attempt; ask only
what changes the next step; make each message fit the moment; say only what someone said or
the record shows; respect roles; save the manager's time; follow through on silence and
promises; keep everyone consistent; don't burden people (no needless confirmations); close on
the company record, hand to staff when stuck.

**Numbers**: September's figures stay in code only. Code turns them into plain labels ("no new
attempt for 3 days, later than usual for a postpone"). Guides describe what tends to happen in
words, without percentages, never to be repeated to people. (Owner: numbers drift once WASEL
acts, and the model may anchor on them.)

**Shrinking the ~190 rules**: each rule is sorted into one bin and shown to the owner in a
table: becomes a code gate; made unnecessary by the case file; becomes "tool not offered now";
folds into a goal; or dropped (patch for one play) with a reason. After that, quality comes
from replaying stories and fixing the first failure's cause, not from adding rules, under a
length limit for the instructions.

**Skills**: code loads the guide for the case's reason and for the current stage. The agent may
open the few extras itself when something comes up (address or map pin, parcel at another
branch).

### 4. Tools (the model's built-in tool calling, replacing one big structured answer)
- **Look up** (always allowed): company record now, earlier cases, a person's whole
  conversation, open a skill.
- **Remember**: record a fact (quote checked by code), replace a fact, write the note.
- **Talk**: one *send message* tool with person, text and purpose (ask, answer, inform, remind,
  instruct) and the reply it expects; report a plan to the manager (creates a plan number);
  update the manager (must say why it changes the decision).
- **Decisions and time**: record the manager's decision (quotes the manager, names the plan;
  refused if that plan is out of date); watch a promise (quotes the person); wake me at a time
  or on a reply.
- **Finish**: hand to staff with a reason; close (only when the company record shows the
  outcome).
- Up to about 3 messages per wake. A refusal returns its reason; 3 refusals in a row hand the
  case to staff (as today).

**Code gates** include: no message to a customer; branch actions (a new attempt the branch
arranges, another driver, an address change, a return or a cancellation) only on an approved,
current plan, while small steps on this trip (call the customer again, use a floor or entrance
detail, a confirmed pin for the same address) and changes inside an approved plan's scope
(M221) need no approval; an *instruct* message names either "this trip" or the plan number,
and the second reader checks the label fits (the branch-action list follows the draft role
limits; real delegation limits are still T009); no repeat of an answered question; message-pace limits (below); close only on a company
step; no message sent twice.

### 5. Checks
1. Gates on each tool.
2. Every message names the facts it rests on; code checks they exist.
3. A **second reader** (Luna, low effort) before every message, seeing only the draft, its
   facts and the person's last few messages, not the agent's reasoning. Yes/no: anything
   unsupported, fits what they just said, asks something answered, promises something nobody
   agreed. A problem goes back to the agent with the quote. Two rejections of the same
   message hand the case to staff with the draft. Trim where it never catches anything.
4. Alarms in code for stuck or looping cases.

### 6. Limits (starting values, adjusted after testing)
- **No question caps.** The old 3 rounds per person and 8 per case are removed (owner: harsh,
  and they block new information and manager decisions). Repeats are blocked by the question
  log.
- **Per person**: at most 2 unanswered messages in a row (question plus one reminder); the
  count resets on their reply, a new company step or a manager decision. About 5 messages a
  day; past that the message is held and staff flagged, except instructions from an approved
  plan.
- **Manager**: one report, then updates only if they change the decision, about 2 before a
  decision.
- **Case**: about 20 messages raises a staff alarm, not a stop. A cost alarm at about USD 0.30. Built 2026-11-29 (app `7ad65c6`).
- **Wake**: about 8 steps, 3 messages, 3 added events, 10 minutes. **Call**: 2 minutes (to
  check at high effort).
- **Replies are judged against what was asked**, by the agent in context: "ok" to a yes/no
  question or an instruction is a full answer; to an open question it is not. A vague or
  off-topic reply keeps the question open, gets one clearer re-ask, then the fact is "not
  available from this person"; the agent tries someone else who could know, and if only that
  person can unblock the case the manager hears it in the report. Messages that need no reply
  are not waited on. Never pressure, and never tell others someone was unhelpful.

### 7. Models and failures
- Case agent: GPT-6 Luna at **high** effort (owner). Second reader and reply router: Luna low.
  Backup chain stays (OpenAI, Azure, Claude Haiku 5.5) and the backup may do everything once it
  passes the same stories.
- Kept: provider retries and fallback, 15-minute wake retry and `wake_failed` after 3, the
  unreadable-record rule (M218), send at most once.
- New: a wake that fails halfway carries on from what it already did; a broken tool call gets
  its error back; at the step limit the wake ends and saves (twice in a row flags staff); a
  failed second reader holds the message; a failed or unclear send is shown to the agent and
  flags staff; no tool chosen is asked once, then the wake ends with a later wake set.
- Cost guess, unmeasured: about USD 0.08–0.15 per case at high effort (0.015 today), because
  wakes hours apart lose the provider's cache. Measured in the first plays.

## What stays
Event polling and the coordinator, reply routing, records and traces, the simulator, the played
people and stories, the playbook content (as reason guides), the quiet delay watch being built in
the parallel triage session.

## Steps
Each step ends with offline tests passing; live plays only where the step needs them, each
paid run with its cost stated first, single runs read one by one.

1. **Sort the rules and draft the goals.** Done 2026-11-28, owner approved:
   [agent_loop_rules_and_goals.md](agent_loop_rules_and_goals.md). The 190-rule table and the full goal list, reviewed
   by the owner. Done = owner approves both.
2. **Case file and time labels.** Built beside today's points memory, from the same records.
   Done = offline tests rebuild the file from recorded cases. Done 2026-11-28: `coordination/case_file.py`,
   `time_labels.py`, 15 offline tests.
3. **Tools and gates.** Send-message, plans, decisions, watches, pace limits, resumable wakes,
   mid-wake events. Done = offline tests with a scripted model cover each gate and failure. First part done 2026-11-29: tool list,
   gates and time tool (`coordination/case_agent/`). Second part done 2026-11-29: `act.py`,
   `wake.py`, `people.py`, 9 offline wake tests with a scripted model.
4. **Instructions and skills.** Charter, reason and stage guides, examples. Done = owner reads
   them. Written 2026-11-29 (`case_agent/instructions/`, `skills/`); awaiting the owner's
   reading.
5. **The case agent.** Built-in tool calling, after checking both providers support it.
   Done = offline tests and one live smoke play.
   Done = offline tests and one live smoke play.
   Adapter and offline tests done 2026-11-29 (`wasel_runtime/case_agent_model.py`); live
   smoke play run 2026-11-29 (`experiments/case-agent-smoke/`, about USD 0.01): tool calling
   works end to end; it found `read_order` lacked the order details (fixed) and that the agent
   did not ask when the driver called. Step 5 done.
   Before step 7's play-and-fix: how others avoid overfitting to stories
   (`agent_tuning_practice.md`, 2026-11-29), awaiting the owner.
6. **Source check and second reader.** Done = offline tests plus one live play.
   Built 2026-11-29 with the owner's extra role (checks for followed malicious instructions and
   safety findings, each traced as `safety_flag`); offline tests pass. The live play waits for
   OpenRouter credit.
7. **Play and fix.** Single plays of chosen stories, read with the owner, fix causes. Then the
   same stories on old and new agents, a one-time comparison with a stronger model, and a
   backup-model check. Done = the new agent is better on the same stories and the owner agrees.
8. **Switch and rework the judge.** Make the new agent the default, then the per-failure
   judges (including showing judge timelines in Beirut time, not UTC). Beirut time done 2026-11-29 (app `3cb0964`).

## Settled last, and still open
- Settled (owner, 2026-11-28): build alongside today's agent behind a setting and switch only
  when it wins on the same stories, so the 5 December presentation can run on today's agent if
  needed.
- Settled (owner, 2026-11-28): the seven hard limits in code are no customer contact; branch
  actions only on an approved current plan (small fixes on this trip are free); no repeat of
  an answered question; the message-pace limits; close only on a company step; never send
  twice; every message names facts that exist.
- Wording of holding messages while a plan awaits approval: to be found by testing.
- Coordination: start code only after the parallel triage session commits its edits to
  `coordination/agent.py`, `investigation/agent.py` and `memory/coordination.py`.

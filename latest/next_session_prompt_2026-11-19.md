# Next session prompt — continue the coordination and conversation discussions (2026-11-19)

Copy everything below the line into a new session opened at the workspace root.

---

You are continuing work on WASEL with the owner (haf330). Speak simply: result first, short,
plain words, one question with a recommendation when a decision is needed.

**Read first, in this order:** `AGENTS.md`; `latest/team_workflow.md`; the top of
`latest/team_handoff.md` (current state, then the entries dated 2026-11-18 and 2026-11-19);
`latest/coordination_parked_2026-11-15.md` (the open coordination list, updated 2026-11-19);
`latest/natural_conversation_research_2026-11-19.md` and
`latest/naturalness_baseline_2026-11-19.md` (owner decisions NC1–NC13, ratings, what was built);
the newest entries of `latest/stage4_coordination_discussion.md` (M139, M140). Pull both
repositories first (`git pull --ff-only` here and in `WASEL/`); Moustafa is working in parallel.

**Where things stand (application `main` `ca84965` or later):**
- Messages: topic and case labels on the first message only; structured bilingual first
  messages; one order confirmation; English/Arabic replies only; one shared coordination voice
  (`investigation/prompts/voice.md`) with small suggestions within the rules; a short manager
  report with the full one on "details". Checked live (S1, S3, S4, plays R172–R176).
- Coordination: M140 asks the merchant once what the customer said before reporting a vague
  cancellation. Question sets: cancellation 36/36 (R174), delay 22 + 2 other (R170),
  over-asking 15/15 (R171).
- Prompt caching for coordination is built and measured (`prompt_caching_research_2026-11-18.md`).
- Load: live load test plan and results in `live_load_test_plan_2026-11-18.md`; Moustafa is
  fixing the coordination worker cap (replies ran on the turn workers).

**Open, for discussion with the owner (recommended order):**
1. The "which order?" rate when one person has several open cases: about 1 in 4 today (goal 1 in
   10), never wrong. Needs the owner's acceptable rate before any change.
2. Three behaviours only checked offline: the 24-hour decision-not-seen notice, the update after
   a decision is set back (M131), and the disputed-values report wording (M134, R155 replay).
3. Smarter scripted people for tests (keyword answers repeat themselves; facts must fit the test
   clock).
4. Small items: two "extra company read" answers in the delay set; a merchant's first question
   opening with "Thanks for clarifying".
Dropped by the owner on 2026-11-19: following up vague manager decisions. Deferred: "Ask WASEL"
outside a case (owner will discuss with Talabetak); real company events and WhatsApp (T009).

**How to work (owner rules):** record and commit an intention in `latest/workspace_intentions.md`
before substantive work; settle unresolved choices with the owner before changing product
behaviour; keep agent fixes general (the principle, not the case just played); run each paid
scenario once and quote every agent message word for word before commenting; never run the
15-story bench unless asked; real model calls only with the owner's go-ahead for that run.
Commit in the owner's name only, with no co-author or AI attribution lines. Commit and push the
application and the workspace separately; update the handoff, the affected living documents and
the dashboard when status changes.

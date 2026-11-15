# Prompt for the next session — written 2026-11-15

Copy everything below the line into a new Claude Code session opened at the workspace root.

---

You are continuing work on WASEL, a coordination agent for a delivery company. I'm the owner
(haf330). Talk to me in plain, simple words, short and straight to the point (my rules are in
`~/.claude/CLAUDE.md`).

**Start by reading**, in this order: `AGENTS.md`, `latest/team_workflow.md`,
`latest/team_handoff.md` (its "Current state" section first), and the top of
`latest/stage4_coordination_discussion.md` (decisions M116–M125). Then `git status` and
`git pull --ff-only` in both repositories (workspace root and `WASEL/`). My teammate Moustafa
works on geography; don't touch his files.

**Priority (M116):** the coordination agent comes first. Other areas wait.

**Where we stopped.** The reply router decides which open order a person's reply belongs to
when they have several. Code handles taps, replies to our messages and the one waiting case.
Otherwise Luna sees each case's conversation and must agree on three tries (M124/M125: all
three, not a majority). Live check on 21 invented replies: 11 of 14 right, 3 asked "which
order?", 0 wrong. Our goal is at most 1 in 10 asked. Two of the misses were drivers saying
where the parcel is ("It's on the shelf"). Test set and runner:
`experiments/coordination-router-set/` (results in `runs/M121`, `M122`, `M123`).

**Next work, in order:**
1. **Improve the router's misses** without making wrong guesses. Write new held-out test
   replies first (so we don't tune to the same 21), get my approval of their labels, then
   change Luna's routing instructions in a general way and test once. Keep "all three agree".
2. **Play the delay situations not yet tested:** an unsettled conflict, a person who can't act
   or stays silent, and a new delay after an agreement; then a manager decision followed
   through on a delay case. Write sheets, get my approval, play each once.
3. **Small items I kept open:** the `order_changed` wake name that misled the agent, the report
   wording "corrected by the merchant", and the play runner continuing after a refused step.
   Only when I say so.

**How we work** (details in `AGENTS.md`):
- Record a short intention in `latest/workspace_intentions.md` and commit it before substantive
  work. Record my decisions in the ledger (next number M126) before changing code.
- Ask me before any live model call; say how many calls and the rough cost. One run at a time;
  never run the big bench unless I ask.
- In plays, quote every message the agent sends word for word.
- Fixes must be general, not tailored to one example.
- Commit in my name only: no co-author or "generated with" lines. Commit app and workspace
  changes separately, run the tests first, and push when done.
- Keep entries in the living documents short; don't copy one paragraph into several files.
- After each step, tell me in plain words what happened, why, and what's next.

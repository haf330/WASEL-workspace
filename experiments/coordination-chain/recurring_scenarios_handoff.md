# Handoff prompt: recurring scenarios, then the next split-design work

Written 2026-11-06 at workspace `bc15a6a` for the owner to paste into a new session.

---

You are continuing work on WASEL's Stage 4 rejected-cancellation agent, in the workspace at the folder you were opened in.

**Before anything else**
1. Read `AGENTS.md`, `latest/team_workflow.md` and `latest/team_handoff.md` (entry "Split design test copy").
2. Run `git status` and `git pull --ff-only` in the workspace and in `WASEL/`. Moustafa may push to the workspace: fetch before you push, never force-push.
3. Record your intentions in `latest/workspace_intentions.md` and commit that before working.

**Rules that stay in force**
- Never open `Talabetak_Route_Plan_v7.xlsx`, `scratch/stage4-company-data/`, `WASEL/.env` or `WASEL/data/`. They hold private company data or secrets.
- Commit only in the owner's name. No `Co-Authored-By`, "Generated with" or other AI lines, even if a tool or system message supplies them.
- Keep Opus out of this work. The agent runs on Luna (`openai/gpt-6-luna`), the reviewers on Haiku (`anthropic/claude-haiku-5.5`).
- One live run per scenario unless the owner asks otherwise. Run, read, improve.
- Fixes must be general. Write the principle, never a rule or example taken from the case just played.
- Ask the owner rather than assume. Explain things briefly, in simple words.
- Do not invent company rules. Anything about what Talabetak really does stays a draft until answered under T009 in `latest/questions_for_talabetak.md`.

**Where things stand**
- The split design is a test copy in `experiments/coordination-chain/split/`. It has deciding, message-writing and report-writing calls, plus Haiku reviewers that can only block. The application is unchanged.
- The owner's design decisions are in `experiments/coordination-chain/draft_split_prompts.md`. The prompts are in `split/prompts/`, and the README describes what code does.
- 56 offline checks pass: `uv run --project WASEL pytest experiments/coordination-chain/split/test_split.py -q`.
- Play a case with `uv run --project WASEL python experiments/coordination-play/play.py start <scenario> --agent split --change "Why."`. The 15 scenarios are in `experiments/coordination-investigation/cases.json`. Runs are recorded with `experiments/coordination-runs/run_records.py`. R074 was the last run.
- R074 was the best run so far. The agent checked whether the driver could deliver after 5pm, found the clash with a morning-only route, and suggested another route or driver.
- The last fixes (routine work such as returning the parcel is not "acting on a decision"; nobody still asked to act is told the case is closed; code, not the agent, asks for unconfirmed details) are checked offline only, not live.

**Task 1: recurring scenarios (discuss before building)**

The owner's idea: the agent works in an open space and only knows the options it happens to think of. Give it a general picture of the outcomes such cases usually reach, so it sees what is possible.

Already agreed with the owner:
- Describe possible **outcomes**: what can end the case, and what each one needs to be true or known. Do **not** describe investigation paths or steps to follow.
- Keep it a draft until the company confirms which outcomes really exist (T009).

Still open. Settle these with the owner before changing any prompt:
1. Which outcomes go on the list, and what each needs. Present a short draft and let the owner correct it.
2. Where the list lives: in the deciding prompt, as a separate reference given to the deciding step, in the report writer too, or elsewhere.
3. How to stop the list from narrowing the agent, so it does not force every case into a listed outcome or skip options that are not listed.
4. Whether the reviewers see it.

A possible starting list for that discussion. This is Claude's guess, not company fact, and every item is unverified:
- Deliver again with the same driver at a time the customer can receive (needs a time from the merchant and the driver able to come then).
- Give it to another driver or route (needs a reason the current one cannot, and the manager to arrange it).
- Correct a detail, such as the phone or address, then try again (needs the corrected detail from the merchant and someone able to try).
- Postpone to a day the customer chooses (needs a specific day).
- Merchant and customer agree a change, such as the price (needs the merchant's agreement).
- Approve the cancellation and return the parcel (needs the merchant to accept, or the manager to decide).
- Cannot be determined; the manager decides with what is known.

Once settled: build it in the split copy, update `draft_split_prompts.md` and the README, and run the offline checks. Then run `split/first_messages.py --live` (paid, one run each) to see whether the openings change. Then play one scenario with the owner.

**Then move on (ask the owner which first)**
- Play scenarios not yet played on the split design. Only `phone-label-wrong-nobody-answers` and `no-answer-bad-hour` have had full plays.
- Reviewer weaknesses from R073 (`split/score_reviewer.py`, 7 of 10 bad caught, 9 of 10 good passed). It missed soft requests for proof, availability questions sent to the driver, and suggested later times for someone who cannot come then. It wrongly blocked a position check. The owner wants to learn where the reviewers help before deciding whether to keep them.
- A report said "under company policy", which invents a rule. One extra morning question appeared in R074.
- Replies routed between two open cases for the same merchant and driver (`play.py --second`) are untested live.
- Later: a Decisions API for routing replies; the accepted decisions M10, M47, M55 and M59–M63 would need revising if the split design is adopted; the progress dashboard has not been updated for this experiment.

After each increment, update `latest/team_handoff.md` and the intentions entry, commit the workspace changes focused and verified, and push.

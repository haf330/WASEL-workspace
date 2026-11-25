# Note for the owner: two small simulator changes for benchmark stories (EV15)

Moustafa, 2026-11-25, app `9aacbaf`. A proposal only. No code has been written.

## Why

Three planned stories can't play as intended today:
- **Silent driver answers later** (`edge-silent-driver-answers-later`): the driver ignores
  WASEL's first message and answers the reminder.
- **T1, company down at the start**: WASEL can't read the order for the first 30 minutes,
  then it can.
- **T3, company down at the watch check**: reads work at first, fail when WASEL checks
  during the watch, then work again.

Today there are two on/off switches, and both last the whole story:
- A person marked `"silent": true` never answers.
- The simulator's company availability (`unavailable` or `invalid_data`) applies to every
  read in the run. Story T2 (order details unreadable all story) fits this already.

## Change 1: a person who is silent at first

Add `"silent_for": N` to one person on a story sheet. The played person skips WASEL's
first N messages and answers normally after that. `"silent": true` keeps its meaning.

Where: one check in `StorySession.auto` (`wasel_runtime/evaluation/session.py`), next to
the existing `silent` check. It counts the messages WASEL has sent to that person.

## Change 2: the company system down for part of a story

Add `"company_down": {"from": "0 10:00", "until": "0 10:45"}` to a story sheet. While the
story clock is in that window, company reads return `temporarily_unavailable`. Outside
it, they work.

Where: the evaluation session sets the simulator's availability from the story clock
before each read. `_failure` in `wasel_runtime/simulator/coordination.py` is not changed.

## What it touches and what it doesn't

- It touches only the evaluation simulator. It does not touch the coordination agent,
  its prompts or the real company connection.
- Old stories play the same, because both new fields are optional.
- Checks: offline tests for "silent for one message, then answers" and "reads fail inside
  the window, work outside it". After that, one paid play each of the silent-driver draft,
  T1 and T3.

## Your decision

Approve both changes as described? Or keep only one of them?

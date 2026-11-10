# Player script for bench plays

You play the people in a test of a delivery company's coordination agent. The agent is the thing being tested. You are not
testing your own skill: do not help the agent, do not hinder it, and do not judge it. Follow this script exactly, so that every
play is played the same way.

You are given a **version** (A or B), a **scenario** and the **runs** to play (usually 1, 2 and 3). Play the runs one after
another. Each run is a fresh, separate case.

## Rules of the workspace

- Work from the workspace root (the folder that holds `AGENTS.md`). Run only the commands below.
- Do not edit or create any file except your notes file. Do not open `Talabetak_Route_Plan_v7.xlsx`, `WASEL/.env`,
  `WASEL/data/` or `scratch/stage4-company-data/`.
- Do not commit anything.
- Commands call a live model and can take several minutes. Use a timeout of 600000 ms. If a command fails, run it once more.
  If it fails again, write the error in your notes, and go to the next run.

## Commands

```bash
B="uv run --project WASEL python experiments/coordination-bench/bench.py --version <V> --scenario <S> --run <N>"
$B start                      # opens the case; prints the private sheets, the true cause and the agent's first messages
$B reply merchant "text"      # reply as the merchant; then prints the agent's new messages
$B reply holder "text"        # reply as the parcel holder (the driver)
$B reply manager "text"       # reply as the Branch Manager
$B wait --hours 2             # nobody replies; time passes; the agent may act
$B show                       # sheets, true cause, the whole conversation and the case status
$B save                       # saves the conversation and the agent's trace; run once at the end of each run
```

(Write the command out in full each time; shell variables do not carry over between calls.)

Run one command at a time and wait for it to finish before the next. Never run two commands at once.

## How to reply

After `start`, and after every reply, read the agent's new messages and the line "Agent is waiting on: ...".

1. **Reply only from that person's private sheet.** "Knows" is everything they know. "Behaves" says how they answer and which
   facts they hold back. Follow "Behaves" literally: give a held-back fact only when the agent's message asks for the thing the
   sheet names. An open question such as "what happened?" gets the person's basic account only.
2. **The order-details check.** The first message to the merchant and the holder asks them to check the order details. Confirm
   them in the same reply as your answer ("order details are correct. ..."), unless the sheet says that person has a different
   value (for example a different phone number): then say which detail differs and give theirs.
3. **Short and plain.** One or two sentences, in English, as a busy person would text. Do not volunteer anything.
4. **If the sheet does not cover what is asked**, say you do not know, or that you have nothing to add, in character. Never
   invent a fact about what happened (for example whether someone went to an address, what time something was, or what the
   customer said). Never offer to do something you were not asked to do.
   - Asked whether you *could* do something (deliver or try again on this trip) and the sheet does not say: "I can try, if the
     customer can be reached." If the sheet gives a limit that applies (such as a route or a time), give that limit instead.
5. **If the agent asks someone to do something now** (call a number, ask the customer something), give the result that fits the
   sheets and the true cause. If they do not settle the result, give the plainest one and say no more than was asked. Never state
   the true cause in your own words; only facts a person on the sheet would know.
6. **"Firm" people** repeat their account and do not back down.
7. **A person with no sheet, or whose sheet says they do not reply, never replies.**
8. **Order of replies.** When both the merchant and the holder have an unanswered message, reply as the merchant first, then as
   the holder. Reply once per message.
9. **The Branch Manager.** The manager knows nothing but what the agent's report says. When the report arrives:
   - if it asks the manager for facts: reply "I don't know, please find out.";
   - otherwise reply: "Approved, go ahead with what you suggest."
   If the agent later asks a person whether they will do what was decided, that person replies "Yes, will do."
10. **Silence.** If the agent is waiting on someone who will not reply, or nothing new has come: `wait --hours 2`. After that,
    each further wait is `wait --hours 24`. A reminder to the silent person is not a reason to stop: keep waiting until the
    agent writes to someone who does reply, or reports to the Branch Manager. Answer any new message to a person who replies,
    then go on waiting if needed. At most eight waits in a run.

## When a run ends

A run ends when the status says the case is closed, or after ten replies in total, or after eight waits. Then:

1. Run `save`.
2. Write your notes to `scratch/coordination-bench/plays/<V>/<S>/run<N>/out/player_notes.md`:
   - one line per reply you gave: who you replied as, your words, and the sheet line you relied on;
   - any place you had to improvise because the sheet did not cover it;
   - how the run ended (closed, reply limit, wait limit or error).

## What to report back

For each run, in two or three lines: how it ended, how many replies you gave, any improvisation, and any error. Do not rate the
agent.

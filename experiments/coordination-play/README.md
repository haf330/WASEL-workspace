# Owner plays the people (M66)

The automated tests are in doubt, so the owner plays the merchant, parcel holder and Branch Manager by hand against the
rejected-cancellation agent. Scenarios come from `experiments/coordination-investigation/cases.json`. All data is invented.

Needs application branch `stage4-agent-redesign`. Runs `live_coordinator` with `agent_kind="reviewed"`: agent on
`WASEL/examples/coordination-decision.toml` (Luna), reviewer on `WASEL/examples/coordination-reviewer-haiku.toml` (M65).
`start`, `reply` and `wait` can make paid calls. A wake can take minutes. `start --agent chain` plays the rough loop in `experiments/coordination-chain/` instead. `start --agent split` plays the split test copy, on Luna only with no reviewer (owner, 2026-11-06).

The owner replies in chat and the coding agent runs these commands. From the workspace root:

```bash
uv run --project WASEL python experiments/coordination-play/play.py list
```

```bash
uv run --project WASEL python experiments/coordination-play/play.py start phone-label-wrong-nobody-answers --change "What changed since the last run, and why."
```

| Command | What it does |
|---|---|
| `show` | Scenario, order details and each person's private sheet |
| `messages` | The agent's new messages per person; `--all` for the whole conversation |
| `reply merchant\|holder\|manager "text"` | Reply as that person, and wake the agent |
| `wait --hours 2` | Nobody replies, and the clock moves |
| `status` | Case state, clock, next deadlines and cost |
| `trace` | The agent's and reviewer's reasoning; `--json` for all of it |
| `answer` | The scenario's true cause |
| `finish --result "What it showed."` | Close the run record, with the conversation in it |

**What stays hidden.** The trace and true cause appear only on request, so they do not bias the replies. Show them at the end,
or when the owner asks. A failed wake is always reported, because the owner would otherwise wait for nothing.

**Clock.** It moves only with `wait`, plus the seconds a wake takes. `wait` fires deadlines one at a time and stops as soon as the
agent sends something, so a person can answer that message.

**Saved state.** One folder per play under ignored `scratch/coordination-play/`; `current` names the running one. Starting another
scenario leaves the old folder in place, but the commands then follow the new one.

**Run record.** `start` opens an `R###` entry in `experiments/coordination-runs/` (M53), with "in progress" as its explanation until
`finish` replaces it. Commit that entry when starting, so the number is reserved.

Limits: the owner sees every sheet, so they know more than any real person would. One play is one run, so it shows behaviour and is
not a score. Nothing here checks the owner's replies against the sheets.

Offline checks use a scripted model, with no key or paid calls:

```bash
uv run --project WASEL pytest experiments/coordination-play/test_play.py -q
```

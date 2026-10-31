# Intake conversation playground

## Explicit parcel classification — 2026-10-31

Exact weight is optional in both profiles. Preserve valid supplied kilograms; repair
invalid supplied values. `parcel_service` holds normal, bulky_heavy or explicit unknown,
with source evidence. Where needed ask “Is the parcel bulky or heavy?” / “هل الطرد كبير
الحجم أو ثقيل؟”. Never derive category from 1X, fragility, price, merchant identity or
kilograms; never invent kilograms. Sole assignments cover both categories; unknown
dual-service areas retain locality but no eligible service/route, for existing
nonblocking operations review. Intake-only mode still performs geography after approval.
Category changes require current checks and a new exact summary/confirmation. The
simulator receives category and nullable weight verbatim. Review-only stays the default;
trusted current approval still starts automatic synthetic submission when enabled.

Use a fresh process for these code changes and preserve old sessions. Old weight-only
records/callers remain readable, but the former 10 kg selector is ignored and fresh
dual-service contexts remain unresolved until classified. Size codes, production
criteria and API representation remain unverified company questions. Changed prompts/
tools have **pending real-model acceptance**; no paid/model/Google calls ran for this
increment. Offline tests establish transitions/guards, not multilingual accuracy.

## Current synthetic submission mode — 2026-10-30

Review-only is still the default. To connect merchant confirmation to the local
synthetic company, run from the workspace root in PowerShell:

```powershell
$env:PYTHONUTF8 = "1"
.\WASEL\.venv\Scripts\python.exe experiments/intake-playground/server.py --live --synthetic-submission --port 8780
```

Open http://127.0.0.1:8780/. Use the existing application environment and credentials;
`--live` retains existing paid language calls and budgets when **you** send messages.
This increment was verified without paid model/Google calls. Add your existing
`--routing-settings WASEL/examples/routing-intake.toml` only when you intend to use
the separately configured geographic calls. No routing settings are needed for
supplied geographic checks. To inspect the UI without model calls, omit `--live`;
there is no scripted conversational fallback in the normal startup command.

The banner says **SYNTHETIC SUBMISSION · local simulator only**. Enter invented
details, explicitly finish entry, review the exact full summary, and confirm it
naturally. Current trusted confirmation triggers creation automatically; no submit
button or extra merchant command is needed. Chat shows the actual code-owned outcome:
an official `SIM-…` company number on acceptance, company reasons on rejection,
honest definitive noncreation failure, or verification-needed unknown/unfinished
state. Observed numbers remain visible if saving is unconfirmed, with an explicit
warning. Code does not ask the model to write another submission claim.

The outcome panel separates company evidence from recording-message send status.
A failed/uncertain recording send does not negate company acceptance. After submission
starts, editing and rechecking are disabled and the server gate also refuses them.
Use **New conversation** for another order. **Show current state** manually reads
the same in-memory session and its available submission evidence; it makes no company
call or resend. Use it after a browser response/display failure. There is no automatic
retry, polling, reconciliation or restart replay. A server restart/refresh does not
resume this conversation. Old server processes and their sessions are preserved;
choose a free port instead of restarting an old preview.

The existing SQLite lifecycle creates a fresh isolated application schema-v5 database
per server process under ignored `scratch/intake-playground/submissions/<random>/`,
shared by review and submission stores. The company simulator has its own database
there. Complete checked reviews/confirmation/creation evidence persist; incomplete
intake and transcripts do not. Existing review-only mode remains transient. Explicit
Export conversation includes visible outcome evidence; generated exports stay private
and ignored. The simulator and recording messaging adapter are in process: **no real
company or WhatsApp recipient can be contacted by submission**.

## Platform
web, local loopback only.

## Stack
Workspace-only experiment using the application's existing Python/Pydantic/httpx environment and buildless HTML/CSS/JavaScript. Keys stay on the Python server. No hosting. Application intake/check/review code is now reused by this local host.

## User and task
The WASEL owner wants to type invented merchant messages and try multiple combinations through the agreed intake loop, rather than write a dataset beforehand. Inspect natural replies, extracted details, outstanding issues, tool proposals and canonical readiness, automatic supplied checking, the full summary and correlated local confirmation. Export chosen conversations explicitly for later review; restart with a new conversation.

## Confirmed constraints
One proposal tool, automatic code readiness, no separate intent/readiness tool. Existing OpenRouter Gemini 3.7 Flash / Google Vertex global endpoint authorized under a separate US$2 ceiling with ZDR/no fallback. Real conversation state stays in memory. Only explicit browser downloads retain transcript data. Persistent budget metadata contains no transcript. No live WhatsApp, geographic provider/resolver calls or company creation. Natural merchant approval is interpreted through the same proposal operation and bound to the current exact summary by application code. Supplied simulated geographic/company results are labelled. The owner supplies all merchant test messages by typing; do not seed synthetic conversations. Broader real-LLM accuracy acceptance remains incomplete.

## Surface
Operate: a familiar chat interface with an adjacent live order/issue inspector and an expandable tool log. This is a narrow functional harness, not a new WASEL brand or product design. Prefer clear local controls, readable bilingual text and explicit current state over visual invention.

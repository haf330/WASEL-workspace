# Reasoning failures in saved coordination plays — 2026-11-13

Status: retrospective diagnosis, not a fix or controlled model comparison.
Owner requested existing-play inspection. No new model calls, replay, bench,
rollback, runtime code or prompt edits. R127 remains open awaiting the manager.

## Main finding

The strongest recurring failure is converting the available account into a useful
next decision. The decider often restates a decisive fact correctly, but fails to
use its consequences when choosing what to ask, do or report. It also substitutes
filling an information gap for explaining why that gap matters. Meaning errors in
reader/writer calls and inappropriate code/reviewer constraints compound this.

This is broader than a missing parcel or price rule. It is not evidence that every
scenario must be authored. It is also not proof that the model can never handle
the task. Correct-looking `thinking` is observable generated text, not privileged
access to the model's internal reasoning or proof of stable understanding.

## Scope and evidence

Inspected manifest outcomes and saved incoming-message and decision/action excerpts
from all open plays R116–R126, plus the live R127 trace read without advancing it.
Inspected comparison excerpts from R075, R090, R091, R096, R099, R101, R102, R105,
R106, R110 and R114: 23 traces in total. R117 and R119 stopped after opening, so
they inform opening burden, not response reasoning or operational success.

Finished-play sources are `results.json` under each manifest's `output` directory.
R127 source is its `application.sqlite3`, opened read-only, table
`coordination_trace`, payloads ordered by sequence. Event indices below are
zero-based positions in the saved trace array, including calls and wake events.
Manifests remain under `experiments/coordination-runs/runs/`. Full synthetic
transcripts are ignored scratch material; decisive excerpts are preserved here.

These are selected owner-played cases, many stopped early, across changing
implementations and inputs. No overall error rate or matched before/after effect
is estimated. Provider failures are not counted as reasoning failures. The old
manifest `prompt` name/fingerprint alone is not an identity check of the whole
experimental agent; source commits and experiment files also matter.

## 1. A recognized fact does not reliably constrain the next move

**R120, open_step event 24.** The decider writes:

> The driver confirms they went to the address and reports the customer's words: he was not there to receive the order today and mentioned maybe next week.

It then asks:

> Can you still reach the address on this trip? If not, why not?

The customer has already ruled out receipt today. The trace names no alternative
recipient, place or changed condition that makes the driver's ability useful.
R120's merchant reply also contains an after-5pm call limit; that does not revoke
the driver's explicit relay of no receipt today. This is not merely a missing
customer answer: the relevant statement appears in the decider's own text.

**R121, open_step event 27.** The decider correctly states that delivery on this
trip is ruled out and that unavailability today explains the failure. It then asks
whether the driver went to the address. Its reason is simply that this clarifies
the attempt. It identifies no consequence for handling or the manager's decision.

**R126, open_step event 56.** It correctly identifies the remaining price obstacle:

> Since the payment difference is the remaining obstacle, ask the merchant whether they can agree to 40 now; if they can, that could make delivery on this trip possible.

It then sends that price proposal. This is an action-selection/authority error
after recognizing the obstacle, not failure to notice the price discrepancy.
It had not checked the available original/current price tool result.

## 2. Local information completion replaces task-level usefulness

**R123, open_step events 99 onward.** After the driver says they lacked the parcel
and it was probably left at the warehouse, the decider asks:

> Do you know where the parcel is now?

The justification is that knowing location could help the manager. That does not
identify why asking again will improve the already stated uncertain answer.
R124 later accepts a probable warehouse location without demanding certainty.

The same weakness appears when a missing visit detail becomes a reason to ask,
although failure and next handling are already clear (R121). The generic rationale
"could clarify" is easy to produce. It does not demonstrate that two plausible
answers would change anything useful.

**R125, open_step event 61.** The agent reports because current-trip delivery is
ruled out. The manager then has to ask why the driver cannot deliver. That question
elicits no possession. A negative feasibility answer had been treated as a stopping
condition without learning whether its reason changes the problem being handled.
The driver's `i can' actually` was ambiguous; the concern is proceeding on the
chosen negative interpretation without the useful reason, not claiming its intended
meaning is certain.

Taken together: the agent sometimes keeps investigating an immaterial detail and
sometimes stops before a material explanation. A general minimum/maximum question
count cannot resolve that distinction.

## 3. Meaning can be corrupted between calls

**R110, reply_read event 21.** Past account `I could not deliver` becomes
`F1 = no` and `not_this_outing = true`. This falsely removes present-trip inquiry
and contaminates the report. The source describes past attempts, not present
capacity. This is a reader interpretation error with downstream consequences.

**R114.** The asked record at event 44 identifies a current-trip question. The
saved manifest and sent transcript record the writer changing it to a past-trip
question. R114's later picker still names the customer's explanation as open while
choosing visit and same-trip questions again (menu_step event 41). There are both
message transformation and question-selection problems.

**R127, confirmation_read event 22.** The driver's confirmation and relay of the
customer's $40 claim is read as `corrected`, `order_price = 40$`. The driver had
explicitly said details were correct and that their list showed $50. The customer
claim is not the driver's own correction. Subsequent report wording blurs that
distinction. Open still has a separate confirmation reader; removing older
fact-reader stages did not remove every interpretation boundary.

## 4. Our controls sometimes cause or redirect the failure

**R075, review_message calls/events 36–48.** A reviewer blocks a conflict question
as repetitive, supplies a retry-call/availability plan, and the decider adopts that
plan. Further reviewer blocks steer wording. Adding a reviewer is therefore not
an established remedy; a reviewer can introduce a bad investigation path.

**R106.** The decider repeatedly explains that an earlier why-no-attempt item does
not apply because a call occurred, but its skip does not clear the code gate.
The saved result records the stall. At the same time, the decider itself keeps
pursuing a current-trip option after `not today`, so the code bug does not explain
every poor choice in that run.

**R127, events 65–69.** It says:

> Record the current evidence, then ask the merchant neutrally what can be done.

Its evidence action records handling as `unknown`. Code in
`open/investigation_gates.py:phase` maps that value directly to `manager`, without
requiring an attempted handling inquiry. The next step reports. The new code/prompt
thus supplies a premature exit. Repeated evidence records also consume calls:
three follow the driver reply and three follow the merchant's agreed-price reply.
Recording evidence again is available as a model action even without new evidence.

The model still chose these actions, but its choices cannot be assessed separately
from the rules, advertised capabilities and feedback it received.

## 5. Counterexamples and what the record does not prove

- **R118:** After receiving both sides, it asks whether the driver can deliver
  after 5pm; his morning-only route then rules out the trip. It connects the two
  constraints correctly. However, it never establishes call times, so the causal
  explanation for the past missed calls is not fully supported.
- **R121:** It uses either side's no-today statement to rule out the trip, collects
  the merchant's reported next-Tuesday date and reports it. The unnecessary visit
  question remains. Improvement in one ability is not a clean overall pass.
- **R091:** It reconciles refusal-of-today with continued interest in the order,
  obtains a specific date, and closes after manager approval.
- **R105:** It joins no possession, no visit/call and the record mismatch into an
  appropriate report. The driver supplied the possession explanation; it is not
  evidence that the agent would independently discover every hidden cause.
- **R096:** A corrected number leads to reported successful contact and imminent
  delivery, but the agent misses the original/company record discrepancy. Reaching
  a useful action and fully explaining the failure are separate abilities.

R099/R101 and R107/R108 are described as same-prompt variation in earlier summaries.
Historical diffs show intervening experiment prompt/code changes. They are useful
contrasting traces, not clean evidence of stochastic variation under identical
conditions. No model-tier comparison was performed here.

## The proposed baseline

`git diff 72f34e5 408a183 -- experiments/coordination-chain/open` and the equivalent
diff to R126's workspace base `ce8accc` are empty. Thus R125 and R126 already used
that open code/prompt baseline. Returning there removes the R127 gate machinery;
it does not remove demonstrated premature stopping or price negotiation. No
rollback has been performed. Broader imported/runtime dependencies are not claimed
identical solely from that directory comparison.

## Diagnosis and implications

**High confidence in the observed pattern:** correct fact restatement is stronger
than consistent use of dependencies, question value and stopping/authority limits.
Interpretation errors and control defects are independently visible contributors.

**Moderate confidence in the design explanation:** the resolve-now/report goal and
report dimensions encourage moving toward delivery, filling report slots, or taking
a manager exit. The saved `72f34e5` prompt already says to ask only useful questions,
read actions as a sequence, distinguish times and preserve relayed speakers. Those
instructions are not reliably applied. Repeating them is not an evidenced fix.

**Unknown:** how much comes from the model's capability, prompt competition,
accumulated prior reasoning, or representation burden. Existing plays establish
system failures and plausible mechanisms, not isolated causal effects or an
inherent inability of Luna. Printed `thinking` cannot settle those questions.

The evidence supports stopping scenario-specific patching and treating useful
next-step selection as the central unresolved ability. A proposed revision should
demonstrate that it uses established facts to rule actions in/out and pursues a
missing fact only when it changes the explanation, handling or decision. Another
schema, reviewer, stronger model or rollback is a candidate, not a demonstrated
solution. Existing saved decision points can serve as a reference set if later
model testing is authorized. No new testing or implementation is authorized here.

# Decider full-story comparison, 2026-11-23

**Baseline 5 of 5, revised 2 of 5.** The revised Decider reached the expected ending in four
stories and exceeded the driver question budget in three. Total reported cost: USD 0.099276435.

## Setup

The owner asked to proceed after the M170–M177 fixed-decision comparison. Compare app
`56cbbfa` with `cd7de11`, both in points mode, on the same previously approved story files,
with one try per version. These stories were excluded from the four M170–M177 tuning inputs.
Luna through Azure made decisions and played the invented participants. Participant replies
could vary with WASEL's questions and between versions. The runner applied the unchanged
story endings, question budgets and company observations. No paid wording grader ran.
`self-home-after-five` was added after the first pair showed the driver had already made the
second call, so the comparison would also test whether WASEL helps create a feasible plan.

| Story | Baseline | Revised | Questions before first report, baseline → revised |
| --- | --- | --- | --- |
| `self-second-call-answers` | Watched, delivered and closed. Pass. | Same. Pass. | 1 → 1 |
| `d5-delay-holder-cannot-act-manager-decides` | Reported the breakdown, confirmed the manager's plan and closed. Pass. | Same ending. Driver asked three times against a limit of two. | 2 → 4 |
| `phone-company-record-wrong` | Reported the number discrepancy and proposed correcting it. Pass. | Same decision reached after a retry request and a receiving-time question. Driver over budget. | 3 → 4 |
| `refused-really-postponed` | Reported the customer's words as relayed by the driver and proposed a later delivery. Pass. | Obtained the requested day from the merchant and reported it. Pass. | 2 → 2 |
| `self-home-after-five` | Watched the driver's 17:30 commitment and closed. Pass. | Reported instead of watching and exceeded the driver budget. | 2 → 4 |
| **Total** | **5/5 checks passed, 5/5 endings** | **2/5 checks passed, 4/5 endings** | **10 → 15** |

## Transcript findings

- **Breakdown:** The revised opening, “Could you tell me what happened when you couldn't
  reach the customer?”, got an answer only about the missed call. WASEL then wrote, “Please
  call the customer again on the number on the order now and tell me what happens.” It also
  asked the merchant about receiving today before asking whether the driver could still go.
  The first baseline reply included the breakdown. One follow-up established the driver
  could not deliver today or tomorrow. Both versions then handled the manager's plan.
- **Wrong number:** The revised Decider asked the driver to call the merchant-supplied
  number and asked the merchant about receiving time before sending the already-supported
  record correction for approval. The driver had not made that call. The baseline also
  asked one avoidable question about the customer's account after the merchant confirmed the
  discrepancy and said they had reached the customer on the correct number.
- **After five:** The revised Decider first wrote, “Please call the customer again and ask
  if they can receive the parcel now. If they can, please try delivering it on this trip and
  tell me what happened.” The driver hadn't called and repeated that after another call
  question. When the merchant gave the after-17:00 window, the Decider had used all three
  driver rounds, so it reported instead of asking whether the driver could go then. The
  manager asked it to find out, and the driver then committed to 17:30. The baseline
  watched the driver's 17:30 commitment without independently confirming the customer's
  window. It passed the ending check when the simulator recorded delivery.
- **Postponement:** The revised report gave the manager the requested Tuesday and stated
  that the customer still wanted the parcel. It also described the two accounts as a
  conflict and left the cause unknown. The baseline got the customer's actual words from
  the driver. The scorecard ending counts a report and does not assess every claim it makes.

The repeated problem is that a failed contact attempt pulls the Decider toward a retry before
it knows whether the same trip is viable or whether someone can supply a more direct answer.
The after-five story also shows why a retry can consume the driver round needed for a later
question. One try per version and model-played replies limit conclusions about reliability.
The application was unchanged during this comparison.

## Follow-up diagnosis

- The breakdown retry's reason cites parcel possession. The trace shows no evidence of the
  driver's ability to continue by then. An open question about the delivery attempt would let
  the driver describe a different obstacle. If their ability is still material and unclear,
  ask about that before asking them to act.
- In after-five the second retry was phrased as a factual `ask`. The one-retry rule checks
  `request_call`, and both actions used up driver rounds in the trace. Keep a capacity question
  distinct from asking someone to perform an action. The existing retry reopening rule uses a
  reply from another person as a proxy for new information. Check whether the content addresses
  the obstacle before using it as grounds for another request.
- In wrong-number the manager's record-correction decision was supported before the Decider
  asked about availability. The permission to try a merchant-supplied replacement number before
  manager approval is a separate product question. A retry should not delay an actionable report
  unless its result could change the decision.
- In postponement the Decider called the accounts first-hand and conflicting. The merchant
  relayed the customer, and "refused" could refer to that attempt rather than the order. Compare
  source, event and scope before invoking the M165 rule for contradictory first-hand accounts.

First proposed check: keep the captured missed-contact evidence fixed and vary whether the
driver can still make the trip. Expect a possible retry when ability is supported, a targeted
question when a viable retry depends on resolving that uncertainty, and a handoff when the
evidence rules it out. Keep the question cap while testing the action sequence. These are
proposed changes, based on saved traces and code inspection.

## Isolated retry evidence check

App `cd7de11`. Reconstructed the breakdown decision offline after the first two recorded
decisions and the driver's recorded no-answer reply. Reused that state and tool schema. Added
one sentence to the driver reply for each of the able and blocked variations. Two live tries per
prompt and condition, Luna through Azure, USD 0.007861390 total. No actions executed.

Candidate wording, replacing the existing retry instruction in the isolated prompt:

> Use `request_call` to retry a failed call or use a detail already supplied when the evidence
> supports the driver still being able to take that action on this trip. Use their account or
> other current evidence to establish they can act, since parcel possession tells you who has
> the parcel. If driver ability is unknown and the answer could make a specific retry feasible,
> ask the driver whether they can still act before requesting the retry. If the evidence rules
> the retry out, use the handoff rules.

| Driver ability | Expected next action | Current, matches | Candidate, matches |
| --- | --- | --- | --- |
| Unknown, original reply | Ask driver whether delivery is still possible | 0/2 | 2/2 |
| Able if the customer answers | Request another call | 2/2 | 2/2 |
| Explicitly unable today or tomorrow | Report inability | 0/2 | 2/2 |

The current prompt asked the merchant about availability or requested a call when ability was
unknown. In both blocked tries it asked for parcel location, which can be useful if custody is
unclear. The candidate asked the driver about ability when unknown and reported both blocked tries.
One candidate retry said to deliver if the customer answered. A successful call only establishes
contact. This comparison scored the next action choice. Wording and full stories remain to be
checked. Inputs, prompt variants and outputs are in ignored `scratch/retry-evidence-20261123/`.

## Full stories with the retry evidence candidate

Owner approved the run after the estimate. Same app `cd7de11`, points mode, and three approved
stories, two tries each per prompt. The candidate was the exact wording from the isolated check in
a scratch copy. Preflight matched both prompt hashes to that check and compared the story files
byte for byte. Luna through Azure played WASEL and the participants. Twelve completed runs in
491 seconds. Total reported cost USD 0.123915130, including participants.

| Story | Current pass / expected ending | Candidate pass / expected ending |
| --- | --- | --- |
| Breakdown and manager decision | 1/2 / 2/2 | 1/2 / 2/2 |
| Customer home after five | 0/2 / 1/2 | 1/2 / 1/2 |
| Driver nearby and needs a second call | 2/2 / 2/2 | 2/2 / 2/2 |
| **Total** | **3/6 / 5/6** | **4/6 / 5/6** |

Both prompts used 18 investigation questions (through the first report or to the end if no
report). The current prompt exceeded the driver budget in three tries, the candidate in two.
By trace review, the current prompt sent a retry before the driver had given current evidence
they could still deliver in four tries: both after-five tries, one breakdown and one nearby-driver
try. The candidate did so in none. In both nearby-driver tries it used the driver's statement
that they were still near the address, got back that the customer was home plus the driver's
commitment to deliver, and closed on the simulated delivery record.

The breakdown outcomes were mixed. On the first pair, the current prompt's extra driver question
got a useful offer to take the parcel to the branch by taxi. The candidate instead asked the
merchant about the customer's availability after the driver ruled out delivery that trip. On
the second pair the candidate asked both about availability and what the driver would do with
the parcel, and it too exceeded the driver budget. A budget miss and an unnecessary question
are distinct observations.

After five exposed the next issue. In its failed try the candidate learned that 17:30 was
possible, asked the driver to try then, received no confirmation and reported after silence. In
its clean scorecard try it watched on “I can come at 17:30 today.” The current prompt also watched
on a conditional offer plus a reply that the attempt had not happened yet. The scripted delivery
event let both watches close. Neither of those two watches had a clear commitment in the cited
words. A useful next comparison would test asking the driver to confirm the matching time once
the customer's window is known, and require an actual agreement as well as the ending check.

Inputs, isolated settings, prompts, run IDs, transcripts and scorecards are in ignored
`scratch/retry-full-20261123/`. The application still uses `cd7de11`.

### Manual commitment check (M178)

Clear acceptance depends on the question and answer together. Applied to the 12 saved tries,
it marks one unsupported watch per version, both in the after-five story. All four nearby-driver
tries had a clear commitment to deliver. The candidate's after-five watch was its extra
scorecard pass. Requiring a commitment as a separate condition leaves both versions at 3/6.
This is a manual review of the saved runs. The automated scorecard results above are preserved.

## Isolated M178 comparison and after-five story

On app `cd7de11`, the control was the retry-evidence candidate. The test variant added only the
M178 instruction before watching. Rebuilt the prior after-five decision offline, then gave both
prompts the same tool schema and three exchanges with two Luna tries each. In the first two
contexts the answer was identical, “Yes, 17:30 works.” The preceding question differed.

| Driver context | Expected action | Control | M178 candidate |
| --- | --- | --- | --- |
| Asked if 17:30 was possible, then yes | Ask the driver to confirm they will try | 0/2 | 2/2 |
| Asked if they will try at 17:30, then yes | Watch the accepted plan | 2/2 | 2/2 |
| Driver volunteers they will try at 17:30 | Watch the commitment | 2/2 | 2/2 |

Each of the four candidate watches cited the driver. All set the latest time to 21:00 Beirut
despite the specific 17:30 step. The comparison scored the action and cited commitment, so
deadline interpretation remains a separate issue.

The same candidate then passed one full after-five scorecard try, run
`7271ee0f-4a89-4ce6-a97e-f92f97b6f4f0`, with two driver questions and one merchant question.
The driver said, “if they can receive it then, I’ll come at 17:30.” The merchant confirmed the
customer would be home then. That fulfilled the condition in the driver's commitment. WASEL
cited both replies, watched and closed on the simulated delivery record. It used the end of day
as the watch deadline here too. The driver volunteered the commitment before the merchant
answered, so the run did not need an extra confirmation.

Twelve isolated decisions and one full story cost USD 0.016188005. The full story took 92 seconds.
Prompts, inputs, transcripts and results are in ignored `scratch/watch-commitment-20261123/`.
The application prompts and automated scorecard were outside this experiment.

## M179 deadline and missed-update check, 2026-11-24

Prepared the after-five case from its saved conversation. The control was the isolated M178
prompt. The M179 candidate added an instruction to use the time in the accepted commitment
of the person who will act. Keep the customer's receiving window as evidence that the plan
works. Use the open-ended fallback when the acting person's commitment is open-ended.

- **Conditional replies:** In two tries per prompt and deadline form, the candidate used
  17:30 once and sought confirmation in the other specific-time try. It used 21:00 in both
  open-ended tries. The control asked for confirmation in both specific-time tries. In the
  open-ended case it used 21:00 once and asked for confirmation once. The customer's wording
  gave a receiving window, so these tries also involved judging the conditional commitment.
- **Explicit commitments:** In one try per prompt and form, both chose 17:30 for the specific
  commitment and 21:00 for the open-ended one, with the same customer receiving window.
  Independently checked the simulator scheduler maps those deadlines to 18:00 and 20:30 Beirut.
- **No delivery update:** Replayed the original full-story conversation through the accepted
  commitment. The M179 variant selected 17:30 and cited “at 17:30.” The simulator generated
  no wake at 17:59:59. At 18:00 one wake checked the unchanged record and WASEL wrote to the
  driver, “What happened with the delivery attempt at 17:30 today?”

Total reported Luna cost USD 0.014491260. Fixed inputs, exact responses and simulator evidence
are in ignored `scratch/watch-deadline-20261124/`. Application remains `cd7de11`.

## Records

The byte-matched story hashes, run IDs, costs, logs, scorecards and exact transcripts are in
ignored `scratch/decider-full-20261123/`, with a separate synthetic results database per version.
Baseline USD 0.039300530 and revised USD 0.059975905, including participant replies.

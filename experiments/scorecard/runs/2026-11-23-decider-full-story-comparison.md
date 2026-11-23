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

## Records

The byte-matched story hashes, run IDs, costs, logs, scorecards and exact transcripts are in
ignored `scratch/decider-full-20261123/`, with a separate synthetic results database per version.
Baseline USD 0.039300530 and revised USD 0.059975905, including participant replies.

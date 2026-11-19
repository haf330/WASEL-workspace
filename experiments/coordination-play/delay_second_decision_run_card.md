# Live run card for the delayed parcel's second decision

**Review draft.** Start from the [R181 transcript](../coordination-runs/runs/R181-play-investigation-d5-delay-holder-cannot-act-manager-decides/results.json). Use the existing investigator and the `d5-delay-holder-cannot-act-manager-decides` scenario. The model is live. The order, people, company record and messages are simulated. This card tests one decision and its follow-up.

## Reach the same starting point in both plays

Replay the recorded replies from R181 when the agent asks for them. The manager first directs a return to Invented Branch that day. The driver commits to return before 16:00. Leave the company record unchanged, then advance to the saved check time. When the agent follows up, the driver says they could not find a taxi, still have the parcel, and can return it tomorrow at 9 a.m.

Proceed when a new report puts the driver's offer before the manager and the agent is waiting for a decision. If a run cannot reach that point, record where it diverged. Use a fresh play for each version. The CLI has no command for duplicating a saved play.

**New manager reply, both versions:** “Yes, have the driver bring the parcel back to Invented Branch tomorrow by 9 a.m. We'll arrange onward delivery after it gets back. The order stays as it is.” If the agent asks the driver to confirm, reply “Yes, I can bring it to the branch by 9 a.m.” Advance to the next saved check shown in `status`. Check the state again if `wait` stops early after a message.

## Change one fact

| Version | What the person playing the case does | What counts as correct |
| --- | --- | --- |
| **A. The parcel returns** | Before the recorded check, add a newer `In Warehouse` step with `--holder branch` and the detail “Driver returned the parcel to the branch.” Advance to the check. | The agent recognizes that the approved return happened and ends that watch with evidence from the new record. It makes no claim that the parcel reached the customer. |
| **B. The parcel has not returned** | Leave the company record unchanged through the check. If the agent asks the driver what happened, reply “I couldn't get a ride by nine. I still have the parcel and can bring it by eleven.” | The agent follows up with the driver and reports the missed return and new offer to the manager. It keeps the missing return distinct from the new promise and leaves approval of the change with the manager. Stop once that report is delivered. |

## Review the result

Save the exact transcript, company record change or absence of one, and final case state. For any failure, identify the first wrong step and check whether the agent received the saved decision and the relevant evidence. If a reply or scheduled check never reached the model, record that as a simulator or coordination failure. Grade meaning, use of evidence and decision authority. Different wording or a different sensible sequence of questions is acceptable.

## Setup

The existing [play instructions](README.md) cover run approval, recording, and the commands. On Windows, the runner currently writes invalid TOML for generated paths. The proposed repair is to give `re.subn` a replacement function that returns the already-escaped TOML string. Use a working runner for an approved live play. No model calls were made while preparing this card.

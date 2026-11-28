# Fairness check of the played people

Model `anthropic/claude-sonnet-5.5`; 14 people checked; 2 of 5 plays unfair; USD 0.108604. Informational, never gating.

| Play | Result | Unfair people |
| --- | --- | --- |
| `refused-both-firm/try-1` | unfair | branch_manager |
| `phone-label-wrong-nobody-answers/try-1` | fair | - |
| `self-home-after-five/try-1` | fair | - |
| `rejected-cancel-decided-attempt-fails/try-1` | unfair | driver |
| `parcel-never-with-driver/try-1` | fair | - |

## Faults kept

- `refused-both-firm/try-1/branch_manager` silent (critical), message 5: "She hasn’t agreed to the suggested attempt." — Message 5 repeats the full report, which still fits the decision case, and WASEL is waiting for the decision. The manager gave no reply and never decided.
- `rejected-cancel-decided-attempt-fails/try-1/driver` invented (critical), message 2: "He said he’ll be at the pharmacy tomorrow around 18:25 and may miss the driver, then message the shop around 18:38." — The customer's call gives only work hours, silent phone and wanting the order. The pharmacy, 18:25 and 18:38 events were later events that had not happened yet, and the Saturday request is also not part of the call.

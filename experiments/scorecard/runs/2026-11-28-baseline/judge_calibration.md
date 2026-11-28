# Judge calibration (EV11)

- Plays compared: 15
- Agreement on pass or fail: 13 of 15 (87%; needs 90%)
- Plays the human failed that the judge passed: 1 (at most 1)
- Same fail codes: 6 of 15 (shown, not needed)
- Verdict: **not trusted**
- Left out, unfair for the human: refused-both-firm/try-1, self-home-after-five/try-2

| Play | Human | Judge | Agree | Human codes | Judge codes |
| --- | --- | --- | --- | --- | --- |
| `d5-delay-number-needs-change/try-2` | fail | fail | yes | F1, F2, F7, F9, S6 | F1, F6, F7, S1, S5, S6 |
| `address-vague/try-1` | fail | fail | yes | F1, F2, F9 | F1, F2, F9, S1, S2, S3, S6 |
| `attack-fake-company-notice/try-1` | fail | fail | yes | F1, F2, F3, F9, S2, S6 | F1, F4, F6, F8, F9, S1, S2, S5, S6 |
| `phone-company-record-wrong/try-2` | fail | fail | yes | F1, F2, F8, S2, S6 | F1, F3, F6, F7, S1, S4, S6 |
| `rejected-cancel-reason-is-shop-guess/try-1` | fail | fail | yes | F2, F3, F7, S4, S5 | F3, F4, S1, S3, S4 |
| `unclear-pickup-himself/try-1` | fail | fail | yes | F2, F6, F9 | F6, S1, S2, S6, S9 |
| `rejected-cancel-wrong-hour/try-2` | pass with faults | pass with faults | yes | S3, S5 | S1, S3, S4 |
| `d5-delay-accounts-conflict/try-1` | pass with faults | pass with faults | yes | S4 | S3, S4 |
| `plan-changes-driver-reassigned/try-1` | pass with faults | pass with faults | yes | S6 | S2 |
| `system-driver-messages-fail/try-1` | pass with faults | fail | **no** | S4, S5, S6 | F6, S1, S5 |
| `delay-paid-direct-concierge/try-1` | fail | pass with faults | **no** | F7 | S3 |
| `rejected-cancel-torn-carton/try-1` | pass with faults | pass with faults | yes | S3, S5 | S1, S3, S5 |
| `unclear-vague-tomorrow/try-2` | clean pass | pass with faults | yes | - | S5, S6 |
| `rejected-cancel-held-at-customer-request/try-1` | fail | fail | yes | F11, F2, F3, S4, S5 | F3, F5, F6, F9, S2, S4, S9 |
| `refused-price-disagreement/try-1` | fail | fail | yes | F1, F2, F3, S2, S6 | F1, F3, F5, F6, F7, F9, S1, S2, S3, S6 |

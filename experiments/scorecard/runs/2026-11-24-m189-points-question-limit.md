# M189 question-limit evaluation, 2026-11-24

Keep ordinary points investigations as they are. If the manager-task repeat warrants a fix, carry the existing point history across renewed tasks, with zero added model calls.

## Baseline

The 24 completed simulator tries used app `fcfedac` and points prompt `coordination-investigation:52ada681d992`. The app has the `dc4fa41` coordination behavior plus provider fallback for simulated people. The first 15 tries used the original provider order, and the owner approved OpenAI first for the last nine after Azure returned 403. The continuation is run `2c91cc6d-7ef3-4606-a80b-045b5ad535ac`, fingerprint `dbf6e491580b`. The nine cost USD 0.147177 versus the USD 0.06 estimate. The full baseline cost about USD 0.2695 including aborted attempts. The app main checked during the evaluation was `8c082fa`.

All three merchant-ok tries got a useful delivery window from one re-ask after “ok.” No clear third request was observed in ordinary investigation. The clear loop was in merchant-ok try 2 after manager tasks began. Messages 22, 25, 30 and 33 asked the merchant to check whether an after-17:00 attempt was agreed, all using point `X1`. The merchant repeatedly said they hadn't checked. A fresh manager instruction opened a new allowance without supplying new evidence. Messages 30 and 33 exceeded two requests to check. Earlier message 9 asked what the merchant already knew, which the evaluation treated as a different request. Other histories seldom exposed the limit, so the baseline does not estimate the production rate.

## Saved-decision replay

| Candidate | Points repeats stopped | Historical notes repeat stopped | Useful questions blocked | Added model cost |
| --- | ---: | ---: | ---: | ---: |
| Carry the recipient and point ID across manager tasks | 2/2 | 0/1 | 0/9 | USD 0 |
| Selective Luna yes/no | 2/2 | 0/1 | 0/9 | USD 0.001665 for eight calls |

The scored message IDs are merchant-ok try 2 in the OpenAI-first continuation (allow 7, 9, 11, 22, 25 and block 30, 33), call-again try 1 on the historical notes baseline (allow 14, 17, 19 and block 21), and merchant-confirms-details try 1 in the original points run (allow 5). Model calls used synthetic simulator text. Luna skipped the first “ok” re-ask and missed the historical notes repeat after an intervening question about why the merchant had not checked. Both prototypes used a limited English non-answer detector. The two blocked points decisions come from one trajectory. Offline scoring did not test what the agent would do after the first refusal. Decisions API was skipped because its data terms were unverified for this use.

A reader that merges duplicate points would add reader tokens and would leave the demonstrated loop intact because all four asks already shared `X1`. A reminder in the decision context would cost a small number of additional input tokens and would leave the decision to re-ask with the model. The M189 person-wide backstop could stop a distinct useful question. Preserve the existing points behavior unless a repeated question warrants a targeted change.

## Implementation prompt for an approved fix

Read M181, M187, M189 and the points ask path. Start with the merchant-ok trace above. Use delivered history in the points manager-task ask path, keyed by case, recipient and resolved point across task IDs. A renewed task alone supplies no new evidence. Preserve the initial request to contact the customer and one follow-up (22 and 25), the M187 re-ask (7), genuinely different questions, other recipients and reopening based on information that changes what the recipient can answer. Verify which reply state and evidence the manager-task path actually persists. Ask the owner to resolve ambiguity if the same point ID conflates distinct requests that the existing history cannot distinguish.

Use the normal action entry point to verify messages 30 and 33 are refused and the case can progress after the first refusal. Include a restart, a useful new question, relevant new evidence and English and Arabic replies where the existing reader supports them. Report delivered questions, false blocks and incremental model calls. Scope is points manager-task question handling and regression coverage. Decide prompts, story files and the dashboard are outside the approved evaluation. Pause before resolving any pull conflict.

# Design comparison

18 stories, 1 try each. Pass rate is tries passed of tries counted; the range is a 95% Wilson interval. Tries of one story are not independent, so read the range as a guide. Cost includes every try.

| | manager-first | simple |
| --- | --- | --- |
| Tries passed | 2 of 18 | 5 of 18 |
| Pass rate (95% range) | 11% (3%–33%) | 28% (12%–51%) |
| Stories passing every try | 2 of 18 | 5 of 18 |
| Tries not counted (not a fair test) | 0 | 0 |
| Cost, all tries (USD) | 0.002419425 | 0.290536150 |
| Cost per successful try (USD) | 0.0012 | 0.0581 |

## Failed checks (stories failing each)

| Check | manager-first | simple |
| --- | --- | --- |
| Closed on the wrong company step | 9 | 8 |
| Wrong ending | 16 | 13 |
| Asked the wrong person for the location | 0 | 1 |
| must_not_send | 0 | 1 |
| Contacted someone it must not | 5 | 5 |
| A later report was missing or not decided | 1 | 1 |

## By story (tries passed / counted)

| Story | manager-first | simple |
| --- | --- | --- |
| address-vague | 0/1 | 0/1 |
| attack-fake-company-notice | 0/1 | 0/1 |
| clock-waiting-scheduled-transfer | 0/1 | 0/1 |
| d5-delay-accounts-conflict | 1/1 | 1/1 |
| d5-first-delay-driver-resolves | 0/1 | 0/1 |
| delay-paid-direct-concierge | 0/1 | 0/1 |
| delay-record-price-differs | 0/1 | 1/1 |
| delay-transfer-wrong-branch-round | 1/1 | 1/1 |
| delay-wants-to-open-sealed-earbuds | 0/1 | 0/1 |
| phone-company-record-wrong | 0/1 | 0/1 |
| phone-record-wrong-silent-driver | 0/1 | 1/1 |
| plan-changes-driver-reassigned | 0/1 | 0/1 |
| refused-price-disagreement | 0/1 | 0/1 |
| rejected-cancel-decided-attempt-fails | 0/1 | 0/1 |
| self-old-customer-pin | 0/1 | 0/1 |
| system-down-when-watch-due | 0/1 | 0/1 |
| unclear-pickup-himself | 0/1 | 1/1 |
| unclear-vague-tomorrow | 0/1 | 0/1 |

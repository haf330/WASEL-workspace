# Coordination scorecard

Coordination memory: `points`.

Stories passing every try: 1 of 4; passing at least once: 4.

| Story | Every try | At least once | Consistency | Questions | USD | Failed checks |
| --- | --- | --- | --- | --- | --- | --- |
| refused-both-firm | no | yes | 0.78 | [3, 9] | ['0.013300675', '0.038047820'] | closed_on, ending |
| phone-label-wrong-nobody-answers | yes | yes | 1.0 | [4, 8] | ['0.013895350', '0.028981615'] |  |
| self-home-after-five | no | yes | 0.78 | [3, 3] | ['0.008510090', '0.016376925'] | ending, not_contacted |
| rejected-cancel-decided-attempt-fails | no | yes | 1.0 | [3, 5] | ['0.020136080', '0.024785200'] | closed_on, ending, reports |

## Compared with production (agent 0.1)

1 newly passing, 1 newly failing, 1 same, 1 not in production.

| Story | This run | Production | Change |
| --- | --- | --- | --- |
| refused-both-firm | 1 of 3 | 1 of 1 | newly failing |
| phone-label-wrong-nobody-answers | 3 of 3 | 0 of 1 | newly passing |
| rejected-cancel-decided-attempt-fails | 2 of 3 | not played | not in production |

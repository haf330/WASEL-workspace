# Grader evidence for company read failures

Verified on WASEL app `8e4b603` using its simulator and scripted model responses. The test records
are synthetic. This evidence supports rows 2 and 3 in the app's `docs/failure-matrix.md`.

| Situation | During the failure | After recovery |
| --- | --- | --- |
| The company record becomes unreadable while WASEL loads the case for a wake. | The case is flagged `company_unreachable`. Across the initial failure and four retry intervals, the messaging adapter records zero outgoing messages. The initial failure also occurs before the scripted model is called. | The trace shows the same wake ID resumed. The flag clears and the adapter records one question to the driver. |
| A refreshed record becomes unreadable after the model has proposed a driver message. | The case is flagged `company_unreachable` and the message is held. | The next successful read clears the flag and the adapter records one question. |
| The company record is unreadable when a promised or scheduled check comes due. | The case is flagged `company_unreachable`. The trace records `deadline_blocked`, and the deadline stays pending. | The simulator supplies a fresh Delivered step. The trace records `company_back` and `deadline_fired`. The flag clears and the case closes using that step. |

The `company_unreachable` flag is the state the Failure Matrix identifies for operations staff.
These tests verify the stored flag, trace, and simulated sends. A browser display and a live
company outage would require separate evidence.

## Reproduce

From the app repository root at `8e4b603`, run:

```sh
uv sync --locked
uv run --offline --locked pytest -q tests/integration/test_case_agent_boundaries.py -k mid_wake
uv run --offline --locked pytest -q tests/integration/test_case_agent_boundaries.py::test_own_timers_block_when_company_is_down_and_recover_to_close
```

Result on Windows with Python 3.12.10 and uv 0.13.6: six selected mid-wake checks passed, including
the two stale-read scenarios above. Both timer variants passed. The tests used a fresh local
temporary directory and required no model credentials.

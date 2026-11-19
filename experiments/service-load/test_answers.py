"""M145 offline checks of the load test's scripted answers.

uv run --project WASEL pytest experiments/service-load/test_answers.py -q
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "service-acceptance"))
import live  # noqa: E402


def test_one_best_fact_is_said_once_and_then_referred_back():
    facts, said = live.DELAY_FACTS["driver"], set()
    first = live.answer(facts, "What happened during the delivery attempt?", said)
    assert first == "I called the customer twice and nobody answered, so I kept the parcel."
    again = live.answer(facts, "Sorry, what happened?", said)
    assert again == "As I said, " + first


def test_keywords_match_whole_words_only():
    # "during" once matched "ring" and added an unasked fact.
    facts = live.DELAY_FACTS["driver"]
    assert "rang" not in live.answer(facts, "What happened during the delivery attempt?", set())


def test_call_times_come_before_the_test_clock_start():
    start = live.acc.S.DAYTIME_HOUR
    reply = live.answer(live.DELAY_FACTS["driver"], "What time did you call?", set())
    assert f"{start - 1} am" in reply and f"{start - 1}:30 am" in reply


def test_nothing_matching_is_an_honest_unknown():
    assert live.answer(live.DELAY_FACTS["merchant"], "Where is the parcel?", set()) == live.UNKNOWN

"""Offline probe boundaries, including intentionally wrong reader output and hard stops."""

import asyncio
import json
from copy import deepcopy
from decimal import Decimal

import menu
import pytest
import reader_probe as probe
from wasel_core.geography.execution import DependencyFailure, UsageAllowance


def output(
    words="I did not call the customer in attempt 1.", target="F1", index=0, of="self"
):
    return menu.MenuReplyRead.model_validate(
        {
            "said": [{"text": words, "of": of}],
            "replaces": [target] if target else [],
            "items": [{"id": "E8", "value": "no", "said_index": index}],
        }
    )


def test_context_uses_current_entry_only_and_never_exposes_answer_key():
    cases = probe.load_cases()
    assert len(cases) == 7 and all(case["expected"]["manual"] for case in cases)
    context = probe.reader_input(cases[4])
    assert context["recorded_e8"] == {"value": "no", "entry_id": "F2"}
    assert [entry["id"] for entry in context["their_earlier_entries"]] == ["F2"]
    assert "expected" not in context and "manual" not in context
    assert [entry["id"] for entry in context["items"]] == ["E8"]


def test_valid_correction_and_wrong_relay_are_distinguished_before_and_after_guards():
    case = probe.load_cases()[0]
    before = deepcopy(case)
    good = probe.inspect_result(case, output())
    assert all(good["checks"].values()) and good["manual_review"] == "pending"
    assert good["effective_e8"] == "no"
    assert good["fact_history"][0]["replaced_by"] == "F2"
    wrong = probe.inspect_result(case, output(of="customer"))
    assert not wrong["checks"]["source_link"]
    assert not wrong["checks"]["effective_gate"]
    assert wrong["accepted"]["items"] == [] and wrong["effective_e8"] == "yes"
    assert case == before


def test_wrong_target_and_dangling_index_do_not_receive_a_semantic_pass():
    case = probe.load_cases()[0]
    wrong = probe.inspect_result(case, output(target="F999"))
    assert not wrong["checks"]["replacement_targets"]
    assert not wrong["checks"]["effective_gate"]
    dangling = probe.inspect_result(case, output(index=99))
    assert not dangling["checks"]["source_link"]
    assert dangling["selected_statements"] == [None]
    # Even structurally valid output still requires reading its free-text meaning.
    unsupported = probe.inspect_result(
        case, output(words="The parcel is at Depot Blue.")
    )
    assert (
        all(unsupported["checks"].values())
        and unsupported["manual_review"] == "pending"
    )


def test_an_item_absent_from_the_input_is_flagged_and_filtered_from_projection():
    read = output().model_dump(mode="json")
    read["items"].append({"id": "E4", "value": "no"})
    result = probe.inspect_result(
        probe.load_cases()[0], menu.MenuReplyRead.model_validate(read)
    )
    assert not result["checks"]["only_offered_items"]
    assert [item["id"] for item in result["accepted"]["items"]] == ["E8"]


class FakeReader:
    def __init__(self, failure=None, raw=None, reserve=None):
        self.failure, self.raw, self.reserve = failure, raw, reserve
        self.calls = []

    async def complete(self, messages, context):
        self.calls.append(messages)
        if self.reserve:
            context.allowance.reserve(self.reserve)
        if self.failure:
            raise DependencyFailure(self.failure)
        return self.raw if self.raw is not None else output().model_dump_json()


def test_probe_has_only_one_reader_no_action_calls_and_keeps_manual_review_pending(
    tmp_path,
):
    model = FakeReader()
    metadata = {"test": "scripted"}
    report = asyncio.run(probe.run_cases(model, UsageAllowance(), tmp_path, metadata))
    assert report["status"] == "complete" and len(report["cases"]) == 7
    assert len(model.calls) == 7
    assert all(
        messages[0]["content"] == menu.PROMPT["read_reply"] for messages in model.calls
    )
    assert all(
        row["inspection"]["manual_review"] == "pending" for row in report["cases"]
    )
    assert json.loads((tmp_path / "results.json").read_text())["metadata"] == metadata
    assert not report["cases"][2]["inspection"]["checks"]["replacement_targets"]


def test_provider_failure_is_persisted_and_stops_remaining_cases(tmp_path):
    model = FakeReader(failure="provider_access_denied")
    report = asyncio.run(probe.run_cases(model, UsageAllowance(), tmp_path, {}))
    assert report["status"] == "stopped" and len(model.calls) == 1
    assert report["cases"][0]["failure"] == "provider_access_denied"
    assert len(report["cases"]) == 1
    assert json.loads((tmp_path / "results.json").read_text())["status"] == "stopped"


def test_invalid_schema_stops_after_three_attempts_without_a_second_pass(tmp_path):
    model = FakeReader(raw="not JSON")
    report = asyncio.run(probe.run_cases(model, UsageAllowance(), tmp_path, {}))
    assert len(model.calls) == 3 and len(report["cases"]) == 1
    assert report["cases"][0]["failure"] == "invalid_model_output"
    assert report["cases"][0]["model_attempts"] == 3


def test_shared_allowance_exhaustion_stops_before_remaining_cases(tmp_path):
    model = FakeReader(reserve=Decimal("0.20"))
    ledger = UsageAllowance(limit_usd=probe.CAP_USD)
    report = asyncio.run(probe.run_cases(model, ledger, tmp_path, {}))
    assert report["status"] == "stopped" and len(report["cases"]) == 3
    assert report["cases"][-1]["failure"] == "usage_budget_exhausted"
    assert ledger.reserved_usd == Decimal("0.40")


def test_cli_requires_explicit_live_flag_and_isolated_output(tmp_path, monkeypatch):
    monkeypatch.setattr(probe, "ROOT", tmp_path / "workspace")
    with pytest.raises(SystemExit):
        probe.main([])
    with pytest.raises(SystemExit):
        probe.main(
            [
                "--live",
                "--settings",
                "unused.toml",
                "--output",
                str(tmp_path / "outside"),
            ]
        )
    assert not (tmp_path / "outside").exists()

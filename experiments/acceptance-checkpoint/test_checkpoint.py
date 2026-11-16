"""Exercise the connected runner and its offline/fail-closed boundaries."""

import json
import socket
from types import SimpleNamespace

import pytest
from offline_checkpoint import PHASES, ScriptedEndpoint, checkpoint, loopback_only


def test_connected_checkpoint_in_fresh_processes(tmp_path):
    output = tmp_path / "checkpoint"
    with loopback_only():
        result = checkpoint(output)
    assert result["result"] == "passed"
    assert result["live_model_calls"] == result["real_company_calls"] == 0
    assert result["fresh_processes"] == 8
    for scenario in ("normal", "lost_reply"):
        phases = [row for row in result["phases"] if row["scenario"] == scenario]
        assert [row["phase"] for row in phases] == list(PHASES)
        assert all(row["checks"] for row in phases)
        final = phases[-1]["state"]
        assert final["initial_status"] == (
            "unknown" if scenario == "lost_reply" else "accepted"
        )
        assert phases[-1]["company_orders"] == 1
        assert final["summary_references"][0] != final["summary_references"][1]
    assert json.loads((output / "result.json").read_text()) == result


def test_external_connections_refused_before_io_and_guard_restored():
    original_connect = socket.socket.connect
    original_resolve = socket.getaddrinfo
    with loopback_only():
        with socket.socket() as connection:
            with pytest.raises(RuntimeError, match="external network"):
                connection.connect(("198.51.100.1", 443))
            with pytest.raises(RuntimeError, match="external network"):
                connection.connect_ex(("198.51.100.1", 443))
        with pytest.raises(RuntimeError, match="external name"):
            socket.getaddrinfo("example.invalid", 443)
    assert socket.socket.connect is original_connect
    assert socket.getaddrinfo is original_resolve


def test_existing_output_is_preserved(tmp_path):
    marker = tmp_path / "keep.txt"
    marker.write_text("Existing owner data")
    with pytest.raises(FileExistsError):
        checkpoint(tmp_path)
    assert marker.read_text() == "Existing owner data"


def test_unexpected_message_is_not_given_an_invented_interpretation(tmp_path):
    endpoint = ScriptedEndpoint(tmp_path)
    endpoint.session = SimpleNamespace(
        transcript=[{"id": "m1", "text": "Unexpected input"}]
    )
    with pytest.raises(RuntimeError, match="Unexpected checkpoint message"):
        endpoint.generate([], proposal=True)


def test_semantic_review_is_not_silently_simulated_in_this_profile(tmp_path):
    with pytest.raises(RuntimeError, match="does not enable semantic review"):
        ScriptedEndpoint(tmp_path).generate([], audit=True)


@pytest.mark.parametrize("scenario", ["normal", "lost_reply"])
def test_order_loop_result_reaches_the_merchant_through_the_front_door(
    tmp_path, scenario
):
    """OL1: real order chat (scripted interpretation), background worker, front-door result."""
    import asyncio

    from offline_checkpoint import (
        APPROVE,
        CORRECT,
        FINISH,
        INITIAL,
        company_rows,
        composition,
    )

    with loopback_only():
        _app, host, jobs, synthetic, endpoint = composition(
            tmp_path, scenario, initialize=True
        )
        host.attach_results(jobs, synthetic)
        host.menu("order")
        for text in (INITIAL, FINISH, CORRECT, APPROVE):
            host.message(text)
            assert not endpoint.session.last_error
        order_message = host.log.entries[-1]["reference"]
        host.message("Change the price", reply_to=order_message)
        assert host.routes[-1] == "being_sent"
        assert "Your order is being sent." in host.log.entries[-1]["text"]
        asyncio.run(jobs.run_pending())
        first = host.log.entries[-1]["text"]
        if scenario == "lost_reply":
            assert "We are checking and will message you." in first
            assert jobs.jobs()[0]["phase"] == "checking"
            asyncio.run(jobs.run_pending())
        result = host.log.entries[-1]
        assert result["text"].startswith("New order\n")
        assert "Official order number: " in result["text"]
        assert result["text"].endswith("Choose from the menu for anything else.")
        assert (
            jobs.jobs()[0]["phase"] == "done" and len(company_rows(synthetic[1])) == 1
        )
        assert not jobs.reviewer.messaging.messages  # nothing bypassed the front door
        sent = len(host.log.entries)
        asyncio.run(jobs.run_pending())
        assert len(host.log.entries) == sent
        host.message("Change the price", reply_to=result["reference"])
        assert host.routes[-1] == "change_unavailable"

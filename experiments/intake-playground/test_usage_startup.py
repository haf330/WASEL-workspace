"""Startup connects intake calls to the real application ledger without model calls."""

from decimal import Decimal
from types import SimpleNamespace

import pytest
import server
from wasel_runtime.geography.usage import UsageLedger


@pytest.fixture
def start(tmp_path, monkeypatch):
    monkeypatch.setattr(server, "ROOT", tmp_path)
    monkeypatch.setenv("OPENROUTER_API_KEY", "synthetic-placeholder")
    monkeypatch.setattr(server.Endpoint, "verify", lambda self: None)
    hosts = []

    def host(*args):
        result = SimpleNamespace(serve_forever=lambda: None)
        hosts.append(result)
        return result

    monkeypatch.setattr(server, "ThreadingHTTPServer", host)

    def run(*args):
        monkeypatch.setattr("sys.argv", ["server.py", *args])
        server.main()
        return hosts[-1].app.endpoint.budget

    return run


def test_startup_preserves_call_history_and_reserves_after_restart(start, tmp_path):
    ledger_path = tmp_path / "intake-ledger.sqlite3"
    record_path = tmp_path / "scratch/intake-playground/usage.sqlite3"
    previous = server.Budget(record_path)
    previous.finish(previous.reserve(), {"usage": {"cost": "0.001"}})
    usage = start("--live", "--usage-ledger", str(ledger_path), "--init-usage-ledger")
    attempt = usage.reserve()
    usage.finish(attempt, {"usage": {"cost": "0.002"}})
    restarted = start("--live", "--usage-ledger", str(ledger_path))
    assert restarted.view()["calls"] == 2
    assert restarted.view()["reported_usd"] == "0.003"
    assert restarted.ledger.reserved_usd == Decimal("0.06")
    restarted.reserve()
    assert UsageLedger(ledger_path, None).reserved_usd == Decimal("0.12")
    with pytest.raises(FileExistsError):
        start("--live", "--usage-ledger", str(ledger_path), "--init-usage-ledger")
    assert UsageLedger(ledger_path, None).reserved_usd == Decimal("0.12")


def test_live_start_requires_an_existing_unlimited_ledger(start, tmp_path):
    path = tmp_path / "missing.sqlite3"
    with pytest.raises(ValueError, match="usage_ledger_missing"):
        start("--live", "--usage-ledger", str(path))
    assert not path.exists()
    UsageLedger.initialize(path, Decimal("2"))
    with pytest.raises(ValueError, match="usage_ledger_limit_mismatch"):
        start("--live", "--usage-ledger", str(path))
    assert UsageLedger(path, Decimal("2")).reserved_usd == 0


def test_offline_start_needs_no_ledger(start, tmp_path):
    usage = start()
    assert usage.ledger is None
    assert not (tmp_path / "WASEL/data/intake-usage.sqlite3").exists()

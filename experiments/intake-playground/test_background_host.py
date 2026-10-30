"""Required-field collection can confirm before internal geography starts."""

import asyncio
from unittest.mock import AsyncMock

from server import App, Budget
from test_submission_host import MESSAGE, MerchantEndpoint
from workflow import background_orders, conversation, synthetic_submission


def test_confirmation_saves_then_background_processes(tmp_path):
    synthetic = synthetic_submission(tmp_path / "data")
    background = background_orders(tmp_path / "data", synthetic, None)
    background.checker.check_order = AsyncMock(wraps=background.checker.check_order)
    endpoint = MerchantEndpoint(Budget(tmp_path / "usage.sqlite3"), ["pass"] * 8)
    app = App(endpoint, synthetic=synthetic, intake_only=True, background=background)
    session = app.new_session()
    endpoint.session = session
    app.turn(session, MESSAGE)
    assert not session.address_lookups if hasattr(session, "address_lookups") else True
    assert "address_detail" not in session.snapshot()["issues"]
    app.turn(session, "That is all")
    assert conversation(session).review().summary
    app.turn(session, "Yes, confirm these details")
    assert conversation(session).confirmed_saved
    assert background.jobs()[0]["phase"] == "queued"
    background.checker.check_order.assert_not_awaited()
    assert "saved" in app.view(session)["transcript"][-2]["text"].lower() or any(
        "saved" in m["text"].lower() for m in app.view(session)["transcript"]
    )
    asyncio.run(background.run_pending())
    assert background.jobs()[0]["phase"] == "done"
    assert app.view(session)["submission"]["status"] == "accepted"
    reopened = synthetic_submission(tmp_path / "data", resume=True)
    restarted = background_orders(tmp_path / "data", reopened, None)
    asyncio.run(restarted.run_pending())
    assert restarted.jobs()[0]["phase"] == "done"


def test_shared_technical_fallback_is_bounded(tmp_path):
    from server import TechnicalFailure

    class Temporary(MerchantEndpoint):
        failed = False

        def generate(self, *args, **kwargs):
            if not self.failed:
                self.failed = True
                raise TechnicalFailure("temporary")
            return super().generate(*args, **kwargs)

    endpoint = Temporary(Budget(tmp_path / "usage.sqlite3"), ["pass"] * 8)
    app = App(endpoint, intake_only=True)
    session = app.new_session()
    endpoint.session = session
    state = app.turn(session, MESSAGE)
    assert not state["last_error"]
    assert session.model_calls_this_turn == 3
    assert not state["missing"]


def test_cli_reopens_explicit_background_directory(tmp_path, monkeypatch):
    import sys
    from types import SimpleNamespace

    import server

    class LocalServer:
        def __init__(self, *args):
            pass

        def serve_forever(self):
            pass

    monkeypatch.setattr(server, "ThreadingHTTPServer", LocalServer)
    monkeypatch.setattr(
        server.threading, "Thread", lambda **kwargs: SimpleNamespace(start=lambda: None)
    )
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "server.py",
            "--intake-only",
            "--synthetic-submission",
            "--background-directory",
            str(tmp_path / "persistent"),
        ],
    )
    server.main()
    # This must reopen, rather than attempting exclusive initialization again.
    server.main()

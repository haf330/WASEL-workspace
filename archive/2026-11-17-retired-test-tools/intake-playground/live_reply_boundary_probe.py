"""One explicitly authorized paid CR15 check: ready summary and address-detail controls.

Invented data only; real intake/semantic-review calls, supplied unresolved geography and
simulated validation. No Google, confirmation/submission or external messaging. Three
merchant messages, at most 18 calls. Output stays under ignored scratch/. No retry run.
"""

import argparse
import json
import os
from pathlib import Path

from core import ROOT
from server import App, Endpoint, IntakeUsage
from wasel_runtime.geography.settings import load_credentials_file
from wasel_runtime.geography.usage import UsageLedger


class ProbeUsage(IntakeUsage):
    def reserve(self, *args, **kwargs):
        if self.view()["calls"] >= 18:
            raise ValueError("Probe call allowance reached; no further dispatch.")
        return super().reserve(*args, **kwargs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--directory", type=Path, required=True)
    args = parser.parse_args()
    if not args.live:
        parser.error("--live needs the owner's separate CR12 go-ahead")
    directory = args.directory.resolve()
    if not directory.is_relative_to((ROOT / "scratch").resolve()):
        parser.error("output must stay under ignored scratch/")
    directory.mkdir(parents=True, exist_ok=False)
    load_credentials_file(ROOT / "WASEL/.env")
    ledger_path = directory / "reservations.sqlite3"
    UsageLedger.initialize(ledger_path, None)
    ledger = UsageLedger(ledger_path, None)
    usage = ProbeUsage(directory / "calls.sqlite3", ledger)
    endpoint = Endpoint(os.environ["OPENROUTER_API_KEY"], usage, True)
    endpoint.verify()
    app = App(endpoint)
    turns = []
    checks = []

    def send(session, text):
        before = {item["id"] for item in session.transcript}
        print("MERCHANT: " + text, flush=True)
        state = app.turn(session, text)
        replies = [
            e["text"]
            for e in state["transcript"]
            if e["role"] in ("agent", "system") and e["id"] not in before
        ]
        for reply in replies:
            print("WASEL: " + reply, flush=True)
        turns.append(
            {
                "merchant": text,
                "replies": replies,
                "error": state["last_error"],
                "status": state["status"],
                "review_status": state["review"]["status"],
                "address_quality": state["address_quality"],
            }
        )
        assert not state["last_error"], state["last_error"]
        # A narrow English-run diagnostic, not a general language filter or product guard.
        assert not any(
            term in reply.casefold()
            for reply in replies
            for term in (
                "geographic routing",
                "available mapping",
                "route assignment",
                "routing-review",
            )
        ), "Reply exposed internal routing; inspect exact text without retrying."
        return state, replies

    passed = False
    error_text = None
    try:
        complete = app.new_session()
        state, replies = send(
            complete,
            "Order for Synthetic Customer, +12025550123, price 20 USD, 5kg, "
            "Beirut Hotel Dieu, main entrance. That is all the details.",
        )
        assert state["review"]["status"] == "awaiting_approval" and state["review"]["summary"]
        assert replies[-1] == "Please confirm the summary above or tell us what to correct."
        assert state["review"]["confirmation"] is None
        checks.append("fresh full summary has only the workflow-owned confirmation follow-up")
        partial = app.new_session()
        state, replies = send(
            partial,
            "Order for Draft Customer, +12025550123, price 20 USD. "
            "The delivery address is Beirut. That is all the details.",
        )
        assert state["address_quality"] == "needs_detail"
        assert state["review"]["summary"] is None
        assert any("?" in reply or "؟" in reply for reply in replies)
        checks.append("a broad destination still gets a useful locating question")
        state, replies = send(
            partial, "I cannot provide any more location details. Please use that address as it is."
        )
        assert state["address_quality"] == "no_more_detail"
        assert state["review"]["status"] == "awaiting_approval"
        assert "The address is still incomplete and needs review." in replies[-1]
        checks.append("no-more-detail keeps the address-review notice and confirmation")
        passed = True
    except BaseException as error:
        error_text = f"{type(error).__name__}: {error}"
        raise
    finally:
        report = {
            "passed": passed,
            "error": error_text,
            "checks": checks,
            "turns": turns,
            "usage": usage.view(),
            "reserved_usd": str(ledger.reserved_usd),
        }
        (directory / "result.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
        print(
            "RESULT: " + json.dumps({k: v for k, v in report.items() if k != "turns"}), flush=True
        )


if __name__ == "__main__":
    main()

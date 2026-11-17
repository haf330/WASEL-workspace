"""One paid MB1 check, run only with the owner's go-ahead: does the real model read a burst
of messages as one turn?

Invented data only. Real intake calls through the application front door with burst
grouping; supplied unresolved geography, simulated validation and one simulated company
submission on approval. No Google or external messaging. Four turns, at most 30 calls. Output stays under ignored scratch/.
Run once and read the exact messages; no retry run.
"""

import argparse
import json
import os
from pathlib import Path

from core import ROOT
from front_door_host import MERCHANT, FrontDoorHost
from server import App, Endpoint, IntakeUsage
from workflow import synthetic_submission
from wasel_core.conversation.topics import BurstTimings
from wasel_runtime.geography.settings import load_credentials_file
from wasel_runtime.geography.usage import UsageLedger


class ProbeUsage(IntakeUsage):
    def reserve(self, *args, **kwargs):
        if self.view()["calls"] >= 30:
            raise ValueError("Probe call allowance reached; no further dispatch.")
        return super().reserve(*args, **kwargs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--directory", type=Path, required=True)
    args = parser.parse_args()
    if not args.live:
        parser.error("--live needs the owner's separate go-ahead (CR12)")
    directory = args.directory.resolve()
    if not directory.is_relative_to((ROOT / "scratch").resolve()):
        parser.error("output must stay under ignored scratch/")
    directory.mkdir(parents=True, exist_ok=False)
    load_credentials_file(ROOT / "WASEL/.env")
    ledger_path = directory / "reservations.sqlite3"
    UsageLedger.initialize(ledger_path, None)
    usage = ProbeUsage(directory / "calls.sqlite3", UsageLedger(ledger_path, None))
    endpoint = Endpoint(os.environ["OPENROUTER_API_KEY"], usage, True)
    endpoint.verify()
    # The order task rebuilds the session each turn, so reviews must be in SQLite (run 1
    # used the in-memory store and lost the summary between turns).
    synthetic = synthetic_submission(directory / "company")
    host = FrontDoorHost(
        App(endpoint, synthetic=synthetic), directory / "topics", bursts=BurstTimings()
    )
    turns, checks = [], []

    def burst(*texts):
        """Hold the messages as a burst, handle them as one turn, return what WASEL sent."""
        before = len(host.log.entries)
        for text in texts:
            print("MERCHANT: " + text, flush=True)
            host.message(text)
        assert host.routes[-len(texts) :] == ["held"] * len(texts)
        view = host.settle()
        assert not view["burst_error"], view["burst_error"]
        replies = [e["text"] for e in host.log.entries[before:] if e["who"] == "wasel"]
        for reply in replies:
            print("WASEL: " + reply, flush=True)
        turns.append({"merchant": list(texts), "replies": replies})
        return replies

    passed, error_text = False, None
    try:
        host.menu("order")
        replies = burst(
            "New order for Rana Khoury",
            "her number is +12025550123",
            "Beirut Hotel Dieu, main entrance",
            "price 20 USD",
        )
        assert len(replies) == 1, "a burst of four messages gets one reply"
        checks.append("four messages in a row got one reply")
        replies = burst("That is all the details.")
        summary = next(r for r in replies if "Full order summary" in r)
        assert "Rana Khoury" in summary and "+12025550123" in summary and "20" in summary
        checks.append("details from separate messages reached the summary")
        replies = burst("Yes", "wait, make the price 25 USD")
        summary = next((r for r in replies if "Full order summary" in r), None)
        assert summary is not None and "25" in summary, "a later correction wins over 'Yes'"
        assert host.memory.active(MERCHANT) is not None
        checks.append("'Yes' followed by a correction did not confirm; new summary shows 25")
        replies = burst("Yes", "that is correct now")
        checks.append("a two-message approval was read (inspect the reply)")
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
            "routes": host.routes,
            "usage": usage.view(),
        }
        (directory / "result.json").write_text(
            json.dumps(report, ensure_ascii=False, indent=2, default=str) + "\n"
        )
        print(json.dumps({k: report[k] for k in ("passed", "checks", "usage")}, default=str))


if __name__ == "__main__":
    main()

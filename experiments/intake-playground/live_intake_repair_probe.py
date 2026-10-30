"""Paid, bounded synthetic intake probes under the existing usage ledger."""

import argparse
import os
from uuid import uuid4

from wasel_runtime.geography.settings import load_credentials_file

from core import ROOT
from server import App, Budget, Endpoint
from workflow import background_orders, synthetic_submission


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    if not args.live:
        parser.error("Explicit --live is required; original ledger limits apply")
    load_credentials_file(ROOT / "WASEL/.env")
    budget = Budget(ROOT / "scratch/intake-playground/usage.sqlite3")
    endpoint = Endpoint(os.environ["OPENROUTER_API_KEY"], budget, True)
    endpoint.verify()
    directory = ROOT / "scratch/intake-playground/intake-repair-probe" / uuid4().hex
    synthetic = synthetic_submission(directory)
    jobs = background_orders(directory, synthetic, None)
    app = App(endpoint, synthetic=synthetic, intake_only=True, background=jobs)
    session = app.new_session()
    result = app.turn(
        session, "Order for Synthetic Customer, +12025550123, 20$, 5kg, Beirut Hotel Dieu."
    )
    print(
        "first_turn:",
        "error" if result["last_error"] else "ok",
        "price_saved:",
        result["details"].get("order_price") == "20",
        "summary_shown:",
        bool(result["review"]["summary"]),
        flush=True,
    )
    if result["last_error"] or not result["review"]["summary"]:
        raise SystemExit("Initial extraction/summary failed; no approval probe.")
    result = app.turn(session, "perfect")
    print("perfect:", result["review"]["status"], "error:", bool(result["last_error"]), flush=True)
    assert result["review"]["status"] == "confirmed" and not result["last_error"]
    assert len(jobs.jobs()) == 1 and jobs.jobs()[0]["phase"] == "queued"
    print("passed; no background or company call; reserved:", budget.view()["reserved_usd"])


if __name__ == "__main__":
    main()

"""Explicit paid synthetic collection and background probe; no raw transcript export."""

import argparse
import asyncio
from uuid import uuid4

from wasel_runtime.geography.settings import load_credentials_file
from wasel_runtime.intake_geography import IntakeGeography, IntakeGeographySettings

from core import ROOT
from server import App, Budget, Endpoint
from workflow import background_orders, synthetic_submission


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--routing", action="store_true")
    args = parser.parse_args()
    if not args.live:
        parser.error("Paid probe requires --live, using the original ledgers")
    load_credentials_file(ROOT / "WASEL/.env")
    import os

    endpoint = Endpoint(
        os.environ["OPENROUTER_API_KEY"],
        Budget(ROOT / "scratch/intake-playground/usage.sqlite3"),
        True,
    )
    endpoint.verify()
    directory = ROOT / "scratch/intake-playground/background-probe" / uuid4().hex
    synthetic = synthetic_submission(directory)
    runtime = (
        IntakeGeography(IntakeGeographySettings.load(ROOT / "WASEL/examples/routing-intake.toml"))
        if args.routing
        else None
    )
    jobs = background_orders(directory, synthetic, runtime)
    app = App(endpoint, runtime, synthetic=synthetic, intake_only=True, background=jobs)
    session = app.new_session()
    # Existing invented host identity/phone and owner-supplied address-only wording.
    state = app.turn(
        session,
        "Order for Synthetic Customer, +12025550123, Tripoli, جبل محسن. Price 12.30 USD, 1 parcel, weight 1 kg.",
    )
    assert not state["last_error"], state["last_error"]
    assert state["details"]["original_address"] == "Tripoli, جبل محسن"
    assert not state["address_lookups"]
    assert state["review"]["summary"], (state["missing"], state["issues"])
    state = app.turn(session, "perfect as is")
    assert not state["last_error"], state["last_error"]
    assert jobs.jobs()[0]["phase"] == "queued"
    assert app.sessions[session.id].flow.confirmed_saved
    print("Real collection and confirmation passed; no geographic call before saving.", flush=True)
    asyncio.run(jobs.run_pending())
    job = jobs.jobs()[0]
    assert job["phase"] == "done", (job["phase"], job["error"])
    execution = jobs.submitter.store.load(session.flow.key)
    print(
        "Background phase:",
        job["phase"],
        "company:",
        execution.result.submission.status,
        "geography:",
        execution.journal.request.geo_resolution.status,
        flush=True,
    )
    print("Intake ledger:", endpoint.budget.view()["reserved_usd"], flush=True)


if __name__ == "__main__":
    main()

"""D5 owner-play fixtures. Preparation only; no model calls or credentials."""

import json
from datetime import timedelta
from pathlib import Path

from wasel_core.domain.logistics import ParcelHolder
from wasel_core.domain.messaging import MessageRecipient
from wasel_core.memory.database import SQLiteDatabase
from wasel_runtime.simulator.company import SimulatedCompany
from wasel_runtime.simulator.state import SimulatorState

CATALOG = Path(__file__).with_name("d5_scenarios.json")
STAFF = MessageRecipient(channel="whatsapp", recipient_reference="synthetic:branch-staff")
BRANCH = ParcelHolder(kind="branch", reference="fixture-branch", display_name="Invented Branch")
# A second driver who can take the parcel over, so a hand-over is not recorded under the first
# driver. The simulator reaches a person holder at "synthetic:<reference>".
OTHER_DRIVER = ParcelHolder(
    kind="person", reference="driver-9", display_name="Invented Second Driver"
)
OTHER_DRIVER_CONTACT = MessageRecipient(
    channel="whatsapp", recipient_reference="synthetic:driver-9"
)


def cases():
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    if data.get("synthetic") is not True:
        raise ValueError("Only invented D5 sheets may be loaded.")
    return data["cases"]


def entry(case):
    return case.get("entry", "rejection")


def holders(probe):
    return probe.HOLDERS | {"branch": BRANCH, "other-driver": OTHER_DRIVER}


def prepare_order(probe, case, folder):
    if "entry" not in case:
        return probe.prepare_order(case, folder)
    settings = probe.settings_in(folder)
    SimulatorState.initialize(settings.simulator_database)
    company = SimulatedCompany(settings)
    number = company.state.add_portal_order(probe.MERCHANT)
    # Leave enough future room for the earliest recorded day; never move time backwards.
    earliest = min(int(spec.split()[0]) for spec in case["times"]["steps"])
    day = probe.story_day(company.state.now() + timedelta(days=max(0, -earliest)))
    for step, when in zip(case["steps"], case["times"]["steps"], strict=True):
        probe.move_to(company, probe.story_moment(day, when))
        company.coordination.add_step(
            number,
            step["status"],
            holder=holders(probe)[step["holder"]],
            reason=step.get("reason"),
            detail=step.get("detail"),
            branch_id=probe.BRANCH,
        )
    company.coordination.set_delivery_branch(number, probe.BRANCH)
    company.coordination.set_order_details(
        number, probe.BASE_DETAILS | case["current"], probe.BASE_DETAILS | case["submitted"]
    )
    probe.move_to(company, probe.story_moment(day, case["times"]["now"]))
    if entry(case) == "rejection":
        company.coordination.reject_cancellation(
            number, case["rejection"], probe.CONTACTS["merchant"]
        )
    SQLiteDatabase.initialize(settings.application_database, dataset="synthetic")
    return settings, company, number

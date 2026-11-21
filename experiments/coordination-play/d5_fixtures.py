"""D5 owner-play fixtures. Preparation only; no model calls or credentials."""

import json
from pathlib import Path

from wasel_core.domain.logistics import ParcelHolder
from wasel_core.domain.messaging import MessageRecipient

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
    """Story setup is the app's (`wasel_runtime.evaluation.session.prepare`, 2026-11-21) for every
    sheet with story times; older sheets without times keep the probe's setup."""
    if "times" in case:
        from wasel_runtime.evaluation.session import prepare

        return prepare(case, folder, probe.APP / "examples/simulator.toml")
    return probe.prepare_order(case, folder)

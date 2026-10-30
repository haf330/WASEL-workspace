"""Local invented-data wiring; product intake code lives in WASEL."""

import sys
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "WASEL" / "src"))
from wasel_core.domain.accounts import AccountContext, AccountOrderDefaults  # noqa: E402
from wasel_core.intake.state import FIELDS, TOOL, Proposal, dump  # noqa: E402, F401
from wasel_core.intake.state import Intake as ProductIntake  # noqa: E402


def simulated_account():
    return AccountContext(
        actor_id="playground-merchant-actor",
        merchant_id="playground-merchant",
        merchant_name="Simulated playground merchant",
        entry_mode="merchant",
        defaults=AccountOrderDefaults(
            currency="USD",
            currency_source="company",
            phone_region="LB",
            phone_region_source="company",
            delivery_country="LB",
            delivery_country_source="company",
        ),
        checked_at=datetime.now(UTC),
    )


class Intake(ProductIntake):
    def __init__(self, *, geography_context=None, defer_geography=False):
        super().__init__(
            simulated_account(),
            require_weight=True,
            geography_context=geography_context,
            defer_geography=defer_geography,
        )

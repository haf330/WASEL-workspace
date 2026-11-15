"""Live check of the M105 translator and report-writer prompts (M106).

Run from the workspace root with the application's environment:

    uv run --project WASEL python experiments/coordination-prompt-check/check.py OUTPUT_DIR

Part A translates three fixed questions on the configured model. Part B replays R154 (or R155
with `--replay=R155`, M134): its
recorded decide, translate and confirmation-read results are returned without model calls,
and only the report writer runs live, so it receives that case under the current prompt.
Usage, diagnostics and play state go to OUTPUT_DIR (keep it under ignored scratch). No run
record is reserved. Credentials come from WASEL/.env and are never written out.
"""

import asyncio
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / "WASEL"
sys.path.insert(0, str(ROOT / "experiments/coordination-play"))

RUNS_DIR = ROOT / "experiments/coordination-runs/runs"
TRANSLATIONS = [
    "Please tell me what happened with this delivery on 18 November.",
    "Can the customer receive it on Monday 23 November after 5pm?",
    "Did you call 03 000111 at Invented street 5, Beirut on 18 November?",
]
MERCHANT_REPLY = (
    "The phone, address and amount are correct. Yesterday the customer told me they were away "
    "that day, still want the order, and can receive it today. I don't know anything about the "
    "driver's trips or the branch."
)
DRIVER_REPLY = (
    "Yesterday at 11:00 I went to the recorded address and called the number on the order. The "
    "customer said they were away that day and still wanted the parcel. I returned it to the "
    "branch that afternoon. I no longer hold it. I can't confirm the customer name or the amount."
)

# M134: R155's wrong-number case, where the report said a value "was corrected by the merchant".
R155_DRIVER = (
    "My list showed 03 111222. I called that number and a stranger answered and said it is not "
    "the customer. I still have the parcel and haven't reached the address. I don't know any "
    "other number, and I can't confirm the other details."
)
R155_MERCHANT = (
    "I typed 03 111222 when I submitted the order, but my chat with the customer shows their "
    "number is 03 112222. I mistyped it. The customer says they still want the parcel. The "
    "address and amount are correct."
)
REPLAYS = {
    "R154": [("merchant", MERCHANT_REPLY), ("holder", DRIVER_REPLY)],
    "R155": [("holder", R155_DRIVER), ("merchant", R155_MERCHANT)],
}


class Replay:
    """Returns one call kind's recorded results in order, with no model call."""

    def __init__(self, results):
        self.results = list(results)

    async def complete(self, messages, context):
        if not self.results:
            raise RuntimeError("Replay ran out of recorded results")
        return json.dumps(self.results.pop(0), ensure_ascii=False)


class Recording:
    def __init__(self, model, log: Path, label: str):
        self.model, self.log, self.label = model, log, label

    async def complete(self, messages, context):
        raw = await self.model.complete(messages, context)
        with self.log.open("a", encoding="utf-8") as file:
            file.write(json.dumps({"call": self.label, "raw": raw}, ensure_ascii=False) + "\n")
        return raw


def settings_copy(folder: Path) -> Path:
    text = (APP / "examples/coordination-decision.toml").read_text(encoding="utf-8")
    for key, name in (("usage_ledger", "usage.sqlite3"), ("diagnostics_file", "diag.jsonl")):
        text, count = re.subn(
            rf"(?m)^{key}\s*=.*$", f"{key} = {json.dumps(str((folder / name).resolve()))}", text
        )
        if count != 1:
            raise ValueError(f"Expected one {key} setting.")
    path = folder / "coordination-decision.toml"
    path.write_text(text, encoding="utf-8")
    return path


def costs(events) -> list:
    return [e.get("reported_cost_usd") for e in events if "reported_cost_usd" in e]


async def run(
    folder: Path, offline: bool = False, report_only: bool = False, replay: str = "R154"
) -> dict:
    source = next(RUNS_DIR.glob(f"{replay}-*"))
    import play
    from wasel_core.coordination.investigation import agent as inv
    from wasel_core.geography.execution import EvaluationContext
    from wasel_runtime.coordination_agent import LiveCoordinationModel
    from wasel_runtime.geography.settings import load_credentials_file, load_geo_settings
    from wasel_runtime.geography.usage import UsageLedger

    if not offline:
        load_credentials_file(APP / ".env")
    settings = load_geo_settings(settings_copy(folder))
    UsageLedger.initialize(settings.usage_ledger, settings.total_usage_usd)
    ledger = UsageLedger(settings.usage_ledger, settings.total_usage_usd)
    raw_log = folder / "raw_outputs.jsonl"

    def live(name):
        model = LiveCoordinationModel(
            settings,
            schema=inv.SCHEMAS[name].model_json_schema(),
            schema_name=f"investigation_{name}",
        )
        return Recording(model, raw_log, name)

    translations = []
    calls = inv.ModelCalls({"translate": live("translate")})
    for text in [] if offline or report_only else TRANSLATIONS:
        context = EvaluationContext(settings.limits, ledger)
        result = await calls.ask("translate", {"text": text}, context, lambda *a, **k: None)
        translations.append(
            {"english": text, "arabic": result.arabic_text, "cost": costs(context.events)}
        )

    recorded = json.loads((source / "results.json").read_text(encoding="utf-8"))[0]["trace"]
    by_name = {}
    for event in recorded:
        if event["kind"] == "call" and (offline or event["data"]["name"] != "write_report"):
            by_name.setdefault(event["data"]["name"], []).append(event["data"]["result"])
    sheet = json.loads((source / "manifest.json").read_text(encoding="utf-8"))["scenario_sheets"][
        "primary"
    ]
    report_events = []

    # Built once: a coordinator is created for every wake, and each must continue the replay.
    models = {name: Replay(results) for name, results in by_name.items()}
    if not offline:
        models["write_report"] = live("write_report")

    def factory(store, messaging, company, policy, clock):
        coordinator = inv.investigation_coordinator(
            store,
            messaging,
            company,
            policy,
            clock,
            actor_reference=play.probe.ACTOR,
            calls=inv.ModelCalls(models),
            limits=settings.limits,
            allowance=ledger,
            diagnostics=lambda value: report_events.append(value),
        )
        return coordinator

    state = folder / "play"
    session = play.Play.create(
        sheet,
        state,
        f"Offline replay of {replay} with a live report writer.",
        factory,
        records=folder / "records",
        played_by=f"claude-replaying-{replay.lower()}",
    )
    await session.open_case()
    for who, text in REPLAYS[replay]:
        await session.reply(who, text)
    session.save()
    report = [e["text"] for e in session.transcript() if e["who"] == "To Branch Manager"]
    return {
        "prompt_version": inv.PROMPT_VERSION,
        "translations": translations,
        "report": report[-1] if report else None,
        "wake_diagnostics": report_events,
    }


def main() -> None:
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=False)
    # --offline replays every call, including R154's report, to test this harness for free.
    # --report-only skips the translations: one live call, the report writer (M107).
    flags = sys.argv[2:]
    replay = next((f.split("=", 1)[1] for f in flags if f.startswith("--replay=")), "R154")
    outcome = asyncio.run(
        run(
            folder,
            offline="--offline" in flags,
            report_only="--report-only" in flags,
            replay=replay,
        )
    )
    (folder / "results.json").write_text(
        json.dumps(outcome, indent=1, ensure_ascii=False, default=str), encoding="utf-8"
    )
    for row in outcome["translations"]:
        print(f"{row['english']}\n  -> {row['arabic']}  cost={row['cost']}")
    print("\n--- Report ---\n" + (outcome["report"] or "NO REPORT"))


if __name__ == "__main__":
    main()

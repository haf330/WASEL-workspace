"""Why did "السعر صار 35 دولار مش 20" get a question instead of a change? (2026-11-24)

Replays the change chat's first turn with the real order model and logs every call (order
reading, second-model review, reply) with its output. Variants: the live wording kept while
the order is sent, the same words typed after the order is shown, Arabic without "مش 20" and
English with "not 20". Diagnosis only; nothing in the application changes.
"""

import argparse
import importlib.util
import json
import os
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("being_sent_run", HERE / "run.py")
run = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(run)
_base = run._base

from test_service import DETAILS, MERCHANT, Model  # noqa: E402
from wasel_core.conversation.front_door import Incoming  # noqa: E402
from wasel_core.conversation.topics import TopicKind  # noqa: E402
from wasel_core.memory.database import SQLiteDatabase  # noqa: E402
from wasel_runtime.geography.settings import load_credentials_file  # noqa: E402
from wasel_runtime.intake_turn import ROUTES  # noqa: E402
from wasel_runtime.service import Service  # noqa: E402
from wasel_runtime.settings import load_settings  # noqa: E402
from wasel_runtime.simulator.company import SimulatedCompany  # noqa: E402
from wasel_runtime.simulator.state import SimulatorState  # noqa: E402

VARIANTS = {
    "ar-not20-kept": ("السعر صار 35 دولار مش 20", "kept", 3),
    "ar-not20-after": ("السعر صار 35 دولار مش 20", "after", 2),
    "ar-plain-kept": ("صار السعر 35 دولار", "kept", 2),
    "en-not20-kept": ("the price is 35 dollars now, not 20", "kept", 2),
}


class Logged(_base.PricedEndpoint):
    log: list

    def generate(self, messages, *, proposal, audit=False, **kwargs):
        response, usage = super().generate(messages, proposal=proposal, audit=audit, **kwargs)
        kind = "review" if audit else ("reading" if proposal else "reply")
        if response.get("tool_calls"):
            out = json.loads(response["tool_calls"][0]["function"]["arguments"])
        else:
            content = response.get("content") or ""
            try:
                out = json.loads(content)
            except ValueError:
                out = content
        self.log.append({"kind": kind, "output": out})
        return response, usage


def one(folder, words, mode, endpoint):
    folder.mkdir(parents=True)
    base = load_settings(_base.APP / "examples/simulator.toml")
    settings = base.model_copy(
        update={
            "application_database": folder / "order.db",
            "simulator_database": folder / "company.db",
            "service": base.service.model_copy(update={"tracing": False}),
        }
    )
    SQLiteDatabase.initialize(settings.application_database, dataset="synthetic")
    SimulatorState.initialize(settings.simulator_database)
    service = Service(settings, endpoint=Model(), company=SimulatedCompany(settings))
    n = 0

    def say(*texts, **fields):
        nonlocal n
        for text in texts:
            n += 1
            service.receive(Incoming(person=MERCHANT, text=text, dedupe_key=f"in-{n}", **fields))
        service.runtime.run_bursts(force=True)

    say("", menu=TopicKind.ORDER)
    say(*(text for _, _, text, _ in DETAILS))
    say("That is all.")
    say("Yes")
    say("", menu=TopicKind.CHANGE)
    if mode == "kept":
        say(words)
    say("1")
    service.endpoint = endpoint
    endpoint.log = []
    before = len(service.messaging.messages)
    service.work_once()
    if mode == "after":
        say(words)
    replies = [m.text for m in service.messaging.messages[before:]]
    changed = any(r.startswith(run.CHANGES) for r in replies)
    asked = not changed and any(run.AR.search(r) or "?" in r for r in replies[-1:])
    return {"changed": changed, "asked": asked, "replies": replies, "calls": endpoint.log}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--total-limit", type=Decimal, default=Decimal("0.05"))
    args = parser.parse_args()
    data = _base.ROOT / "scratch/order-being-sent/diagnose"
    if data.exists():
        raise SystemExit(f"{data} exists; move it before a new paid run")
    load_credentials_file(_base.APP / ".env")
    budget = _base.CappedUsage(data / "paid-calls.db", args.total_limit)
    endpoint = Logged(
        os.environ["OPENROUTER_API_KEY"], budget, True, routes=ROUTES, zero_retention_only=False
    )
    endpoint.verify_any()
    results = {}
    for name, (words, mode, tries) in VARIANTS.items():
        for k in range(tries):
            key = f"{name}-{k + 1}"
            results[key] = one(data / key, words, mode, endpoint)
            print(key, "changed" if results[key]["changed"] else "no change", flush=True)
            (data / "results.json").write_text(
                json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
            )
    print(budget.view())


if __name__ == "__main__":
    main()

"""Side-by-side plays of the split agent, for comparing prompt versions (owner, 2026-11-10).

Each play has its own folder under the ignored scratch/coordination-bench/, so many can run at once, and uses a
frozen copy of the split folder as it was at a commit. Nothing is written to experiments/coordination-runs/.
The agent runs live on Luna: start, reply and wait are paid.

    uv run --project WASEL python experiments/coordination-bench/bench.py freeze A 3323371
    uv run --project WASEL python experiments/coordination-bench/bench.py --version A --scenario address-vague --run 1 start
    ... --run 1 reply merchant "Text."      (people: merchant, holder, manager)
    ... --run 1 wait --hours 2
    ... --run 1 show                         (sheets, true cause, whole conversation, status)
    ... --run 1 save                         (writes out/conversation.txt, trace.json, status.txt)
"""

import argparse
import asyncio
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BENCH = ROOT / "scratch/coordination-bench"
SPLIT = "experiments/coordination-chain/split"


def freeze(label: str, commit: str) -> None:
    target = BENCH / "versions" / label
    if target.exists():
        raise SystemExit(f"{target} already exists.")
    target.mkdir(parents=True)
    archive = subprocess.run(["git", "-C", str(ROOT), "archive", commit, SPLIT], check=True, capture_output=True)
    subprocess.run(["tar", "-x", "-C", str(target)], input=archive.stdout, check=True)
    (target / "commit.txt").write_text(commit + "\n", encoding="utf-8")
    print(f"Froze {commit} as {label}.")


def load(version: str):
    """Import the play tool with this version's split folder in place of the working one."""
    folder = BENCH / "versions" / version / SPLIT
    if not (folder / "split.py").is_file():
        raise SystemExit(f"No frozen version {version}. Use `freeze`.")
    sys.path.insert(0, str(folder))
    import split  # noqa: F401  The play tool then finds this module already loaded.

    assert Path(split.__file__).parent == folder
    sys.path.insert(0, str(ROOT / "experiments/coordination-play"))
    import play

    return play


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "freeze":
        freeze(sys.argv[2], sys.argv[3])
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True)
    parser.add_argument("--scenario", required=True)
    parser.add_argument("--run", required=True, type=int)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("start")
    replying = commands.add_parser("reply")
    replying.add_argument("person", choices=("merchant", "holder", "manager"))
    replying.add_argument("text")
    waiting = commands.add_parser("wait")
    waiting.add_argument("--hours", type=float, required=True)
    commands.add_parser("show")
    commands.add_parser("save")
    args = parser.parse_args()

    tool = load(args.version)
    slot = BENCH / "plays" / args.version / args.scenario / f"run{args.run}"
    state = slot / "state"
    factory = tool.FACTORIES["split"]
    if args.command == "start":
        if slot.exists():
            raise SystemExit(f"{slot} already exists.")
        slot.mkdir(parents=True)
        tool.prepare_live()
        play = tool.Play.create(tool.find_case(args.scenario), state, f"Bench {args.version}.", factory,
                                slot / "records", agent="split")
        print(play.briefing() + "\n\nTrue cause (never say it; use it only to answer consistently): "
              + play.answer() + "\n\n--- Agent starts ---\n", flush=True)
        try:
            asyncio.run(play.open_case())
            print(play.report())
        finally:
            play.save()
        return
    play = tool.Play(state, factory)
    try:
        if args.command == "show":
            print(play.briefing() + "\n\n" + play.answer() + "\n\n" + play.all_messages() + "\n\n" + play.status())
        elif args.command == "save":
            out = slot / "out"
            out.mkdir(exist_ok=True)
            (out / "conversation.txt").write_text(play.all_messages(), encoding="utf-8")
            (out / "trace.json").write_text(play.trace_json(), encoding="utf-8")
            (out / "status.txt").write_text(play.status(), encoding="utf-8")
            (out / "case.json").write_text(json.dumps(tool.find_case(args.scenario), ensure_ascii=False, indent=1),
                                           encoding="utf-8")
            print(f"Saved to {out}")
        else:
            tool.prepare_live()
            if args.command == "reply":
                note = asyncio.run(play.reply(args.person, args.text))
            else:
                note = asyncio.run(play.wait(args.hours))
            print("\n\n".join(filter(None, [note, play.report()])))
    finally:
        play.save()


if __name__ == "__main__":
    main()

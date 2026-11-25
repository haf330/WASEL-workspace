"""Turn the off and on runs' results.json into one transcript file and a short table.

    python experiments/saved-order-crosscheck/extract.py scratch/saved-order-crosscheck <out> [switch ...]

The switches are the run folders to read (default: off on).
"""

import json
import sqlite3
import sys
from decimal import Decimal
from pathlib import Path


def details_reads(folder: Path) -> int:
    """Order-details reads in a try's case trace (the summary's early counter used a wrong name)."""
    with sqlite3.connect(folder / "application.sqlite3") as con:
        rows = con.execute("SELECT payload FROM coordination_trace").fetchall()
    events = [json.loads(row[0]) for row in rows]
    return sum(
        1
        for e in events
        if e["kind"] == "open_check"
        and e["data"].get("tool") == "order_details"
        and not e["data"].get("refused")
    )


def main(root: Path, out: Path, switches=("off", "on")) -> None:
    out.mkdir(parents=True, exist_ok=True)
    rows, lines, total = [], ["# Saved-order experiment transcripts (verbatim)\n"], Decimal(0)
    for switch in switches:
        results = json.loads((root / switch / "results.json").read_text(encoding="utf-8"))
        for story in results:
            for number, attempt in enumerate(story["tries"], 1):
                s = attempt["summary"]
                cost = Decimal(s["agent_usd"]) + Decimal(s["people_usd"])
                total += cost
                failed = [c["check"] for c in attempt["checks"] if c["gating"] and not c["passed"]]
                rows.append(
                    {
                        "story": story["story"],
                        "switch": switch,
                        "try": number,
                        "passed": attempt["passed"],
                        "failed_checks": failed,
                        "phase": s["phase"],
                        "questions_to": s["questions_to"],
                        "details_reads": details_reads(
                            root / switch / story["story"] / f"try-{number}"
                        ),
                        "hours": s["hours"],
                        "usd": str(cost),
                    }
                )
                lines.append(f"\n## {story['story']} — switch {switch}, try {number}\n")
                for entry in s["transcript"]:
                    lines.append(f"**{entry['who']}**\n\n```text\n{entry['text']}\n```\n")
    (out / "summary.json").write_text(
        json.dumps({"rows": rows, "total_usd": str(total)}, indent=1) + "\n", encoding="utf-8"
    )
    (out / "transcripts.md").write_text("\n".join(lines), encoding="utf-8")
    for row in rows:
        print(row)
    print("total USD", total)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), tuple(sys.argv[3:]) or ("off", "on"))

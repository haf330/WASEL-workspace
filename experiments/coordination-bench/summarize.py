"""Print a short digest of each saved bench play, for judging: the agent's questions, the report's opening and
suggestion, counts and the true cause. Reads scratch/coordination-bench/plays/<version>/<scenario>/run<N>/out/.

    python3 experiments/coordination-bench/summarize.py [version] [scenario]
"""

import json
import re
import sys
from pathlib import Path

BRIEF = "--brief" in sys.argv
PLAYS = Path(__file__).resolve().parents[2] / "scratch/coordination-bench/plays"
BLOCK = re.compile(r"^\[(To [^,\]]+|[^\]]+ said), \+([\d.]+)h\]\n", re.MULTILINE)


def blocks(text: str) -> list[tuple[str, str]]:
    marks = list(BLOCK.finditer(text))
    return [(mark.group(1), text[mark.end():(marks[i + 1].start() if i + 1 < len(marks) else len(text))].strip())
            for i, mark in enumerate(marks)]


def english(body: str) -> str:
    """Drop the simulated banner and the details check; drop Arabic copies when the message also has English."""
    lines = [line for line in body.splitlines() if line.strip() and "SIMULATED" not in line
             and "please check these details" not in line and "يرجى التحقق من هذه التفاصيل" not in line]
    latin = [line for line in lines if not re.search(r"[\u0600-\u06FF]", line)]
    return " ".join(latin or lines)


def cut(text: str, limit: int) -> str:
    text = re.sub(r"SIM-[0-9a-f]{32}-\d+\s*[—:.,-]*\s*", "", " ".join(text.split()))
    return text if len(text) <= limit else text[:limit] + "…"


def section(report: str, title: str) -> str:
    found = re.search(rf"{title}:\n(.*?)(?:\n\n|\Z)", report, re.DOTALL)
    return found.group(1).strip() if found else ""


def digest(out: Path) -> str:
    case = json.loads((out / "case.json").read_text(encoding="utf-8"))
    status = (out / "status.txt").read_text(encoding="utf-8")
    lines = [f"TRUE CAUSE: {case['true_cause']}"]
    questions = 0
    before_report = None
    for who, body in blocks((out / "conversation.txt").read_text(encoding="utf-8")):
        if who == "To Branch Manager" and "WASEL report" in body:
            before_report = questions if before_report is None else before_report
            lines.append(f"  REPORT stands: {cut(section(body, 'Where it stands'), 420)}")
            lines.append(f"  REPORT errors: {cut(section(body, 'Errors on the record'), 200)}")
            lines.append(f"  REPORT suggests: {cut(section(body, 'Suggested next move'), 320)}")
            lines.append(f"  REPORT open: {cut(section(body, 'Still open'), 200)}")
        elif who.startswith("To "):
            text = english(body)
            if text:
                questions += who != "To Branch Manager"
                lines.append(f"  AGENT -> {who[3:]}: {cut(text, 150 if BRIEF else 300)}")
        else:
            if BRIEF:
                continue
            lines.append(f"  {who.upper()}: {cut(body, 110)}")
    closed = next((line for line in status.splitlines() if line.startswith("Case:")), "Case: ?")
    cost = next((line for line in status.splitlines() if "cost" in line.lower()), "")
    lines.append(f"  END: {closed} | messages to people: {questions}, before the first report: {before_report} | {cost}")
    notes = out / "player_notes.md"
    if notes.is_file() and "improvis" in notes.read_text(encoding="utf-8").lower():
        lines.append("  (player notes mention improvising: read player_notes.md)")
    return "\n".join(lines)


def main() -> None:
    names = [arg for arg in sys.argv[1:] if arg != "--brief"]
    version = names[0] if names else "*"
    scenario = names[1] if len(names) > 1 else "*"
    for out in sorted(PLAYS.glob(f"{version}/{scenario}/run*/out")):
        if (out / "conversation.txt").is_file():
            print(f"\n=== {out.parts[-4]} / {out.parts[-3]} / {out.parts[-2]}")
            print(digest(out))


if __name__ == "__main__":
    main()

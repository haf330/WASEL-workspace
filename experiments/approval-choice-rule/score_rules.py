"""Score versions of the case agent's "did the report offer a choice?" rule on real reports.

Usage: python -I score_rules.py reports.json

The rule decides whether a bare "yes" may approve a plan: it refuses one when the report's
decision line looks like a choice. Patterns are copied from app `approval.py` at each revision.
"""

import json
import re
import sys

CHOICE = re.compile(r"\b(?:which|choose|pick|select|or|أي|اختر|اختار|أو|او)\b", re.I)
PAIR = re.compile(r"\b(?:yes or no|or not|approve or (?:decline|reject))\b", re.I)
OPEN_45871CC = re.compile(
    r"\bor (?:give|tell|send|suggest|propose|share|let me know)\b[^?.!]*"
    r"\b(?:another|other|different|else|instead)\b[^?.!]*",
    re.I,
)
# Tried 2026-12-04 and dropped (never committed).
OPEN_NARROW = re.compile(
    r"\bor (?:give|send|tell)(?: me| us)? "
    r"(?:an(?:other)?|other|a different|a new|new|different) instructions?\b",
    re.I,
)
STRONG = re.compile(r"\b(?:which|choose|pick|select|أي|اختر|اختار)\b", re.I)

RULES = {
    "before 45871cc": lambda q: bool(CHOICE.search(PAIR.sub("", q))),
    "45871cc (live)": lambda q: bool(CHOICE.search(OPEN_45871CC.sub("", PAIR.sub("", q)))),
    "narrowed (dropped)": lambda q: bool(CHOICE.search(OPEN_NARROW.sub("", PAIR.sub("", q)))),
    "strong words only": lambda q: bool(STRONG.search(q)),
}

# The manager-first baseline's fixed text, not written by the case agent.
BASELINE = "What should be done with this order?"
# Play B (hosted replay, 2026-12-04; workspace_intentions.md): not in the saved results.
EXTRA = [{"story": "play-b-hosted", "question": "Approve the return, or give another instruction."}]
# Hand-read 2026-12-04: decision lines that offer a choice between plans. None found.
OFFERS_CHOICE: set[str] = set()


def main(path):
    rows = [r for r in json.load(open(path, encoding="utf-8")) if BASELINE not in r["question"]]
    questions = {}
    for r in [*rows, *EXTRA]:
        questions.setdefault(r["question"], r["story"])
    total = len(questions)
    print(f"{total} distinct case-agent decision lines; {len(OFFERS_CHOICE)} offer a choice\n")
    for name, refuses in RULES.items():
        refused = [q for q in questions if refuses(q)]
        wrong = [q for q in refused if q not in OFFERS_CHOICE]
        caught = len(OFFERS_CHOICE & set(refused))
        print(f"{name}: wrongly refuses {len(wrong)} of {total}; catches {caught} real choices")
        for q in wrong:
            print(f"    - {q}")


if __name__ == "__main__":
    main(*sys.argv[1:])

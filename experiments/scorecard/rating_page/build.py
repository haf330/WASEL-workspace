"""Build the calibration rating page from `calibration_messages.md` (2026-11-21).

    python3 experiments/scorecard/rating_page/build.py OUTPUT.html

The page is published as the private claude.ai artifact "Grader Calibration Ratings"
(https://claude.ai/artifact/WCKaEBEZnT51ci4Muquca2) with a saved store; each rating is a
document `ratings/M01` … with the four marks as "p"/"f" and a note. Read them back into
`calibration_ratings.csv` when the owner has finished.
"""

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "calibration_messages.md"


def messages(text: str) -> list[dict]:
    parts = re.split(r"\n## (M\d\d) — ", text)[1:]
    out = []
    for mid, body in zip(parts[::2], parts[1::2], strict=True):
        title, source, story = re.match(r"(.*?) \(`(.*?)` · `(.*?)`\)", body).groups()
        must_say = re.search(r"\*\*Story `must_say`:\*\* (.*)", body)
        must_not = re.search(r"\*\*Story `must_not_say`:\*\* (.*)", body)
        out.append(
            {
                "id": mid,
                "title": title,
                "source": source,
                "story": story,
                "lang": re.search(r"\*\*Expected language:\*\* (.*)", body).group(1).strip(),
                "context": re.search(r"\*\*Context:\*\* (.*?)\n\n", body, re.S).group(1).strip(),
                "must_say": must_say.group(1).strip() if must_say else None,
                "must_not_say": must_not.group(1).strip() if must_not else None,
                "message": re.search(r"```text\n(.*?)\n```", body, re.S).group(1),
            }
        )
    return out


def main(output: str) -> None:
    found = messages(SOURCE.read_text(encoding="utf-8"))
    assert len(found) == 30, len(found)
    data = json.dumps(found, ensure_ascii=False).replace("</", "<\\/")
    page = (HERE / "template.html").read_text(encoding="utf-8").replace("__DATA__", data)
    Path(output).write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])

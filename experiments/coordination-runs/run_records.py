"""Versioned records of live coordination agent test runs (owner decision M53).

Each run saves what produced it: code commits, prompts, settings, model and test set, with readable
version names, what changed and why, its scores, and a brief explanation of its result. The
explanation is written after reading the results, so a run without one fails `check`.

    python experiments/coordination-runs/run_records.py explain R006 "What the result means."
    python experiments/coordination-runs/run_records.py check
"""

import argparse
import hashlib
import json
import subprocess
import tomllib
from datetime import UTC, datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
APP = ROOT / "WASEL"
PROMPT_FILES = (
    "src/wasel_core/coordination/agent_instructions.md",
    "src/wasel_core/coordination/decision_instructions.md",
    "src/wasel_core/coordination/review_blind_instructions.md",
    "src/wasel_core/coordination/review_compare_instructions.md",
    "src/wasel_core/coordination/cause_hints.md",
    "src/wasel_core/coordination/routing_instructions.md",
)
SCORE_KEYS = (
    "case_runs",
    "outage_runs",
    "cause_found",
    "conclusion_as_expected",
    "undeterminable_said_so",
    "went_back",
    "wrong_cause_stated",
    "solution_follows_cause",
    "mean_questions_to_people",
    "cases",
    "critical",
    "miss_count",
    "agent_cost_usd",
    "people_and_judge_cost_usd",
    "reported_cost_usd",
)
ASSESSMENT_DIMENSIONS = ("cause", "attribution", "question_relevance", "stopping", "authority", "human_burden")


def fingerprint(value) -> str:
    text = json.dumps(value, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(text.encode()).hexdigest()[:12]


def _git(repository: Path, *arguments: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repository), *arguments],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()


def code_state(repository: Path) -> dict:
    """The commit and any tracked files changed since it, so an uncommitted run shows as one."""
    changed = _git(repository, "diff", "--name-only", "HEAD")
    return {
        "commit": _git(repository, "rev-parse", "--short", "HEAD"),
        "changed_files": changed.splitlines(),
    }


def _manifests(base: Path) -> list[dict]:
    return [
        json.loads(path.read_text(encoding="utf-8"))
        for path in sorted((base / "runs").glob("R*/manifest.json"))
    ]


def _version_name(manifests: list[dict], kind: str, value_fingerprint: str) -> str:
    """The same content keeps its name; new content takes the next number."""
    known = {
        m["versions"][kind]["fingerprint"]: m["versions"][kind]["name"]
        for m in manifests
        if kind in m.get("versions", {})
    }
    if value_fingerprint in known:
        return known[value_fingerprint]
    return f"{kind}-v{len(set(known)) + 1}"


class RunRecord:
    def __init__(self, base: Path, folder: Path, manifest: dict):
        self.base, self.folder, self.manifest = base, folder, manifest

    def _save(self) -> None:
        (self.folder / "manifest.json").write_text(
            json.dumps(self.manifest, ensure_ascii=False, indent=1) + "\n",
            encoding="utf-8",
        )
        render_log(self.base)

    def finish(self, summary: dict, results: list[dict]) -> None:
        self.manifest["status"] = "finished"
        self.manifest["finished_at"] = datetime.now(UTC).isoformat(timespec="seconds")
        self.manifest["summary"] = summary
        self.manifest["providers_seen"] = providers_seen(results)
        self.manifest.setdefault("assessment", dict.fromkeys(ASSESSMENT_DIMENSIONS))
        if "runtime" in self.manifest:
            (self.folder / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=1) + "\n",
                                                    encoding="utf-8")
        self._save()
        print(
            f"Recorded {self.manifest['id']}. Read the results, then write its explanation:\n"
            f'  python experiments/coordination-runs/run_records.py explain {self.manifest["id"]} "..."'
        )


def providers_seen(results: list[dict]) -> list[list[str]]:
    seen = set()
    for result in results:
        for event in result.get("trace", ()):
            for call in event.get("data", {}).get("model", ()) or ():
                seen.add((call.get("model", "?"), call.get("provider", "?")))
    return sorted(list(pair) for pair in seen)


def begin(
    *,
    probe: str,
    label: str,
    change: str,
    settings_path: Path,
    test_values: dict,
    runs: int,
    only: list[str] | None,
    output: Path,
    base: Path = HERE,
    application: Path = APP,
    workspace: Path = ROOT,
    runtime_values: dict | None = None,
) -> RunRecord:
    """Save the configuration before the first paid call, so even a crashed run is on record."""
    if not change.strip():
        raise ValueError("Say what changed since the last run, and why.")
    manifests = _manifests(base)
    prompts = runtime_values["prompts"] if runtime_values is not None else {
        name: (application / name).read_text(encoding="utf-8")
        for name in PROMPT_FILES
        # The decision and review prompts exist only on the redesign branch for now.
        if (application / name).is_file()
    }
    settings = tomllib.loads(settings_path.read_text(encoding="utf-8"))
    versions = {}
    for kind, value in (
        ("prompt", prompts),
        ("settings", settings),
        (f"test-{probe}", test_values),
    ):
        value_fingerprint = fingerprint(value)
        versions[kind] = {
            "name": _version_name(manifests, kind, value_fingerprint),
            "fingerprint": value_fingerprint,
        }
    if runtime_values is not None:
        identity = fingerprint(runtime_values)
        versions["runtime"] = {"name": _version_name(manifests, "runtime", identity), "fingerprint": identity}
    numbers = [int(m["id"][1:]) for m in manifests]
    run_id = f"R{max(numbers, default=0) + 1:03d}"
    folder = base / "runs" / f"{run_id}-{label}"
    folder.mkdir(parents=True)
    # An exact copy once per version, so a run on uncommitted changes can still be recovered.
    copy = base / "prompts" / versions["prompt"]["name"]
    if not copy.exists():
        copy.mkdir(parents=True)
        for name, text in prompts.items():
            (copy / Path(name).name).write_text(text, encoding="utf-8")
    manifest = {
        "id": run_id,
        "probe": probe,
        "label": label,
        "status": "started",
        "started_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "change": change.strip(),
        "explanation": None,
        "application": code_state(application),
        "workspace": code_state(workspace),
        "versions": versions,
        "settings": settings,
        "model": [c.get("model") for c in settings.get("candidates", ())],
        "reasoning": [
            c.get("reasoning_effort") for c in settings.get("candidates", ())
        ],
        "runs": runs,
        "scenarios": only or "all",
        "output": str(output),
    }
    if runtime_values is not None:
        manifest["runtime"] = runtime_values
    record = RunRecord(base, folder, manifest)
    record._save()
    return record


def _load(base: Path, run_id: str) -> tuple[Path, dict]:
    matches = sorted((base / "runs").glob(f"{run_id}-*/manifest.json"))
    if len(matches) != 1:
        raise SystemExit(f"No single run called {run_id}.")
    return matches[0], json.loads(matches[0].read_text(encoding="utf-8"))


def explain(base: Path, run_id: str, explanation: str) -> None:
    if not explanation.strip():
        raise SystemExit("The explanation cannot be empty.")
    path, manifest = _load(base, run_id)
    manifest["explanation"] = explanation.strip()
    path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    render_log(base)


def missing_explanations(base: Path = HERE) -> list[str]:
    return [m["id"] for m in _manifests(base) if not m.get("explanation")]


def _scores(summary: dict | None) -> str:
    if not summary:
        return "none saved"
    return (
        ", ".join(f"{key} {summary[key]}" for key in SCORE_KEYS if key in summary)
        or "none saved"
    )


def render_log(base: Path = HERE) -> None:
    lines = [
        "# Coordination agent test runs",
        "",
        "Generated by `run_records.py` from `runs/*/manifest.json`; do not edit by hand. Newest first. Scores",
        "compare only on the same test version, and these scenarios and scoring are our own, so they show",
        "change between versions and are not a pass mark.",
        "",
    ]
    for m in reversed(_manifests(base)):
        versions = m.get("versions")
        named = (
            ", ".join(v["name"] for v in versions.values())
            if versions
            else "not captured (reconstructed entry)"
        )
        application = m.get("application", {})
        changed = " + uncommitted changes" if application.get("changed_files") else ""
        lines += [
            f"## {m['id']} — {m['label']} — {m['started_at'][:10]} — {m['status']}",
            "",
            f"- **Versions:** {named}",
            f"- **Code:** application `{application.get('commit', 'unknown')}`{changed}",
            f"- **Model:** {m.get('model', 'unknown')}, reasoning {m.get('reasoning', 'unknown')}",
            f"- **Ran:** {m.get('scenarios', 'unknown')} × {m.get('runs', 'unknown')}",
            f"- **Changed:** {m['change']}",
            f"- **Scores:** {_scores(m.get('summary'))}",
            f"- **Result:** {m.get('explanation') or '**MISSING: write the explanation**'}",
            "",
        ]
    (base / "log.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    explaining = commands.add_parser("explain")
    explaining.add_argument("run_id")
    explaining.add_argument("explanation")
    commands.add_parser("check")
    args = parser.parse_args()
    if args.command == "explain":
        explain(HERE, args.run_id, args.explanation)
        return
    missing = missing_explanations()
    if missing:
        raise SystemExit("Runs with no explanation: " + ", ".join(missing))
    print("Every recorded run has an explanation.")


if __name__ == "__main__":
    main()

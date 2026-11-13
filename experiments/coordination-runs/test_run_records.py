import json
import subprocess

import pytest
import run_records


@pytest.fixture
def space(tmp_path):
    application = tmp_path / "app"
    folder = application / "src/wasel_core/coordination"
    folder.mkdir(parents=True)
    for name in run_records.PROMPT_FILES:
        (application / name).write_text("first prompt", encoding="utf-8")
    settings = tmp_path / "settings.toml"
    settings.write_text(
        'dataset = "synthetic"\n[[candidates]]\nmodel = "m"\nreasoning_effort = "none"\n',
        encoding="utf-8",
    )
    for command in (
        ["init", "-q"],
        ["add", "."],
        ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "first"],
    ):
        subprocess.run(["git", "-C", str(application), *command], check=True)
    return tmp_path, application, settings


def start(space, label="one", test="test one", change="First run.", runtime=None):
    base, application, settings = space
    return run_records.begin(
        probe="investigation",
        label=label,
        change=change,
        settings_path=settings,
        test_values={"cases": test},
        runs=3,
        only=None,
        output=base / "out",
        base=base / "records",
        application=application,
        workspace=application,
        runtime_values=runtime,
    )


def test_runtime_changes_do_not_change_test_identity(space):
    first = start(space, runtime={"prompts": {"decide.md": "Open instructions"}, "source_hash": "one"})
    second = start(space, runtime={"prompts": {"decide.md": "Open instructions"}, "source_hash": "two"})
    assert first.manifest["versions"]["test-investigation"] == second.manifest["versions"]["test-investigation"]
    assert first.manifest["versions"]["runtime"] != second.manifest["versions"]["runtime"]
    assert first.manifest["versions"]["prompt"] == second.manifest["versions"]["prompt"]
    copied = space[0] / "records/prompts" / first.manifest["versions"]["prompt"]["name"] / "decide.md"
    assert copied.read_text() == "Open instructions"
    second.finish({}, [{"trace": [], "failure": "Kept for inspection"}])
    assert json.loads((second.folder / "results.json").read_text())[0]["failure"] == "Kept for inspection"
    assert all(value is None for value in second.manifest["assessment"].values())


def test_a_crashed_run_is_on_record_and_needs_an_explanation(space):
    record = start(space)
    base = space[0] / "records"
    assert record.manifest["id"] == "R001"
    assert record.manifest["status"] == "started"
    assert run_records.missing_explanations(base) == ["R001"]
    assert "MISSING" in (base / "log.md").read_text(encoding="utf-8")
    run_records.explain(base, "R001", "Crashed on a provider failure; nothing to read.")
    assert run_records.missing_explanations(base) == []
    assert "Crashed on a provider" in (base / "log.md").read_text(encoding="utf-8")


def test_versions_change_only_when_their_content_changes(space):
    first = start(space)
    same = start(space, label="two")
    assert same.manifest["versions"] == first.manifest["versions"]
    assert same.manifest["id"] == "R002"
    application = space[1]
    (application / run_records.PROMPT_FILES[0]).write_text(
        "second prompt", encoding="utf-8"
    )
    newer = start(space, label="three", test="test two")
    assert newer.manifest["versions"]["prompt"]["name"] == "prompt-v2"
    assert (
        newer.manifest["versions"]["test-investigation"]["name"]
        == "test-investigation-v2"
    )
    assert newer.manifest["versions"]["settings"]["name"] == "settings-v1"
    assert newer.manifest["application"]["changed_files"] == [
        run_records.PROMPT_FILES[0]
    ]
    copied = space[0] / "records/prompts/prompt-v2/agent_instructions.md"
    assert copied.read_text(encoding="utf-8") == "second prompt"
    assert "reasoning_effort" in json.dumps(newer.manifest["settings"])


def test_a_run_must_say_what_changed(space):
    with pytest.raises(ValueError):
        start(space, change="  ")


def test_finish_saves_scores_and_the_providers_that_answered(space):
    record = start(space)
    trace = [{"data": {"model": [{"model": "m", "provider": "Azure"}]}}, {"data": {}}]
    record.finish({"case_runs": 3, "cause_found": {"yes": 2}}, [{"trace": trace}])
    assert record.manifest["providers_seen"] == [["m", "Azure"]]
    log = (space[0] / "records/log.md").read_text(encoding="utf-8")
    assert "case_runs 3" in log and "finished" in log


def test_explaining_an_unknown_run_is_refused(space):
    start(space)
    with pytest.raises(SystemExit):
        run_records.explain(space[0] / "records", "R099", "Nothing.")

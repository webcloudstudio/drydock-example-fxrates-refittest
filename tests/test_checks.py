"""Private verifier checks. All test state lives under pytest's temporary directory."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location(
    "fxrates_checks", Path(__file__).with_name("check.py")
)
checks = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(checks)


def setup_state(tmp_path, monkeypatch):
    target = tmp_path / "workspace/targets/FxRates"
    directory = target / "refit"
    (directory / "builds").mkdir(parents=True)
    (tmp_path / "evidence").mkdir()
    app = tmp_path / "build/FxRates"
    app.mkdir(parents=True)
    for key, path in (("TARGET_DIR", target), ("APP", app), ("RUN", tmp_path)):
        monkeypatch.setenv("UAT_" + key, str(path))
    revisions = [
        {
            "event": "revision",
            "role": "core",
            "blueprint_id": "history",
            "revision": 1,
            "source_path": "blueprint/FEATURE-History.md",
            "core_id": "history",
        },
        {
            "event": "revision",
            "role": "core",
            "blueprint_id": "load",
            "revision": 1,
            "source_path": "blueprint/FEATURE-Load.md",
            "core_id": "load",
        },
    ]
    build = {
        "workspace": str(app),
        "build_id": "independent",
        "last_passing_commit": "abc",
        "applied": {"history": 1, "load": 1},
        "last_step": {"governing": ["proof"]},
    }
    save(directory, revisions, [], build)
    return directory, revisions, build


def save(directory, revisions, requests, build):
    (directory / "specifications.jsonl").write_text(
        "".join(json.dumps(r) + "\n" for r in revisions)
    )
    (directory / "requests.jsonl").write_text("".join(json.dumps(r) + "\n" for r in requests))
    (directory / "builds/copy.json").write_text(json.dumps(build))


def test_state_checks_accept_applied_core_and_ticket_sequence(tmp_path, monkeypatch):
    directory, revisions, build = setup_state(tmp_path, monkeypatch)
    checks.state("baseline")
    revisions.append({**revisions[0], "revision": 2})
    build["applied"]["history"] = 2
    save(directory, revisions, [], build)
    checks.state("history")
    revisions.append({
        "event": "revision",
        "role": "ticket",
        "blueprint_id": "ticket",
        "core_id": "load",
        "revision": 1,
        "source_path": "blueprint/load_refit_001.md",
    })
    request = {"request_id": checks.REQUEST_ID, "ticket_id": "ticket"}
    build["applied"]["ticket"] = 1
    save(directory, revisions, [request], build)
    checks.state("validator")
    build["applied"]["ticket"] = 2
    save(directory, revisions, [request], build)
    with pytest.raises(RuntimeError, match="not applied"):
        checks.state("validator")


@pytest.mark.parametrize(
    "fault", ["unapplied", "new_identity", "retirement", "extra_revision", "synthetic_ticket"]
)
def test_state_checks_refuse_false_history_success(tmp_path, monkeypatch, fault):
    directory, revisions, build = setup_state(tmp_path, monkeypatch)
    checks.state("baseline")
    revisions.append({**revisions[0], "revision": 2})
    build["applied"]["history"] = 2
    requests = []
    if fault == "unapplied":
        build["applied"]["history"] = 1
    elif fault == "new_identity":
        build["build_id"] = "different"
    elif fault == "retirement":
        build["retired_criteria"] = ["old-criterion"]
    elif fault == "extra_revision":
        revisions[-1]["revision"] = 3
        build["applied"]["history"] = 3
    else:
        requests.append({"request_id": "synthetic"})
    save(directory, revisions, requests, build)
    with pytest.raises(RuntimeError):
        checks.state("history")

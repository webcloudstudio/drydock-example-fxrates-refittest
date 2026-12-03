"""Deterministic scenario checks use private temporary data only."""

import importlib.util
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
spec = importlib.util.spec_from_file_location(
    "refit_scenario", Path(__file__).with_name("scenario.py")
)
scenario = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scenario)


def test_owner_uses_provider_not_consumer():
    text = """## story 1: history
implements: FEATURE-New.md
provides: GET /history/{code}
## story 2: suite
implements: FEATURE-Test.md
provides: pytest
consumes: GET /history/{code}
"""
    assert scenario.owner(text) == "FEATURE-New.md"
    with pytest.raises(RuntimeError, match="one Manifest owner"):
        scenario.owner(
            text
            + """## story 3: duplicate
implements: FEATURE-Other.md
provides: GET /history/{code}
"""
        )
    with pytest.raises(RuntimeError, match="one Manifest owner"):
        scenario.owner("## story 1: empty\nprovides: other\n")


def test_prepare_preserves_selected_blueprint(tmp_path, monkeypatch):
    target = tmp_path / "target"
    (target / "blueprint").mkdir(parents=True)
    (target / "refit").mkdir()
    (tmp_path / "evidence").mkdir()
    (target / "MANIFEST.md").write_text(
        "## story 1: history\nimplements: FEATURE-Renamed.md\nprovides: GET /history/{code}\n"
    )
    path = target / "blueprint/FEATURE-Renamed.md"
    original = "---\ndrydock_blueprint_id: unique\n---\n# Existing\n\nExisting acceptance stays.\n"
    path.write_text(original)
    (target / "refit/specifications.jsonl").write_text(
        json.dumps({
            "event": "revision",
            "role": "core",
            "source_path": "blueprint/FEATURE-Renamed.md",
            "blueprint_id": "unique",
            "revision": 3,
        })
        + "\n"
    )
    monkeypatch.setenv("UAT_TARGET_DIR", str(target))
    monkeypatch.setenv("UAT_RUN", str(tmp_path))
    scenario.prepare()
    assert path.read_text().startswith(original.rstrip())
    assert scenario.OLD in path.read_text()
    receipt = json.loads((tmp_path / "evidence/refit-scenario.json").read_text())
    assert receipt == {"path": "FEATURE-Renamed.md", "core_id": "unique", "revision": 3}
    with pytest.raises(RuntimeError, match="already applied"):
        scenario.prepare()


def _source(text):
    return text.split("\n\n", 1)[1].rsplit("=== END AC", 1)[0]


def test_criteria_compile_and_labels_are_distinct():
    texts = [
        scenario.criterion(scenario.OLD, 100),
        scenario.prefix_criterion(),
        *scenario.validator_criteria(),
    ]
    labels = [t.split("=== AC ", 1)[1].split(" ===", 1)[0] for t in texts]
    assert len(set(labels)) == len(labels)
    assert set(scenario.VALIDATOR_ACS) <= set(labels)
    for name, text in zip(labels, texts):
        compile(_source(text), name, "exec")


def test_database_edit_adds_one_index(tmp_path, monkeypatch):
    target = tmp_path / "target"
    (target / "blueprint").mkdir(parents=True)
    path = target / "blueprint/DATABASE.md"
    path.write_text("| rate | TEXT NOT NULL |\n\n- UNIQUE (date, currency)\n")
    monkeypatch.setenv("UAT_TARGET_DIR", str(target))
    monkeypatch.setenv("UAT_RUN", str(tmp_path))
    scenario.edit_database()
    assert path.read_text().count("- INDEX (currency, date)") == 1
    assert "| rate | TEXT NOT NULL |" in path.read_text()


def test_plain_text_request_names_the_route_and_no_blueprint(tmp_path, monkeypatch):
    assert "GET /currencies" in scenario.PREFIX_PROSE
    assert ".md" not in scenario.PREFIX_PROSE


def test_pending_reads_story_state(tmp_path, monkeypatch):
    target = tmp_path / "target"
    target.mkdir()
    (target / "MANIFEST.md").write_text(
        "## story 1: a\nimplements: DATABASE.md\nstate: pending\n"
        "## story 2: b\nimplements: FEATURE-A.md\nstate: closed/implemented\n"
    )
    monkeypatch.setenv("UAT_TARGET_DIR", str(target))
    monkeypatch.setenv("UAT_RUN", str(tmp_path))
    assert scenario.pending() == [{"implements": ["DATABASE.md"], "state": "pending"}]
    assert (
        scenario.owner("## story 1\nimplements: L.md\nprovides: fxrates load\n", "fxrates load")
        == "L.md"
    )


def test_every_step_mode_exists():
    assert set(scenario.MODES) == {"change", "test", "integrate", "nothing-owed"}

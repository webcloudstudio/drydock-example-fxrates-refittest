"""Use a disposable initialized store for ordinary local pytest runs."""

import os
import subprocess
import sys

import pytest


@pytest.fixture(scope="session", autouse=True)
def isolated_test_store(tmp_path_factory):
    """Honor an injected test store; otherwise provision a temporary database."""
    if os.environ.get("DATABASE_URL") or os.environ.get("DATABASE_PATH"):
        yield
        return
    store = tmp_path_factory.mktemp("fxrates-tests") / "rates.db"
    os.environ["DATABASE_PATH"] = str(store)
    result = subprocess.run(
        [sys.executable, "-m", "cli", "init"], capture_output=True, text=True
    )
    if result.returncode != 0:
        pytest.fail("could not initialize isolated pytest database")
    yield
    os.environ.pop("DATABASE_PATH", None)

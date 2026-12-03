"""Initialization remains safe to repeat and preserves existing rates."""

import os
import subprocess
import sys

from persistence import initialize_database, open_database


def test_init_command_is_idempotent_and_preserves_existing_data(tmp_path):
    dsn = str(tmp_path / "init.db")
    db = initialize_database(dsn)
    db.rates.upsert(date="2099-05-01", currency="INI", rate="3.1400")
    db.close()
    env = os.environ.copy()
    env["DATABASE_PATH"] = dsn
    env.pop("DATABASE_URL", None)
    for _ in range(2):
        result = subprocess.run([sys.executable, "-m", "cli", "init"], env=env)
        assert result.returncode == 0
    db = open_database(dsn)
    try:
        row = db.rates.get(date="2099-05-01", currency="INI")
        assert row is not None and row.rate == "3.1400"
    finally:
        db.close()

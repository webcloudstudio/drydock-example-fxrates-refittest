---
drydock_blueprint_id: 02ca5f68-5861-4260-98ae-5594c6f10726
drydock_core_id: 02ca5f68-5861-4260-98ae-5594c6f10726
---
# FEATURE: Database Initialization

| Field       | Value |
|-------------|-------|
| Version     | 20261105 V1 |
| Description | Implements explicit, repeatable initialization of the configured rate database. |
| Depends On  | ARCHITECTURE.md, FEATURE-CLI-Foundation.md, DATABASE.md |
| Provides    | fxrates init |
| Consumes    | cli.main, persistence.initialize_database |

## Purpose

`fxrates init` creates missing schema objects in the selected database through the generated persistence initializer, then closes the returned database handle. It is safe to run repeatedly and preserves existing rates.

## Behavior

- Resolve the configured location from `DATABASE_URL`, then `DATABASE_PATH`, then `data/app.db`.
- Call `persistence.initialize_database(dsn)` and close the returned database.
- Do not author SQL, read the schema file directly, reset the store, or delete existing rates.
- On success, write nothing to standard output and return exit code 0.

## Programmatic Acceptance

=== AC init-uses-selected-store ===
Intent: The explicit init command creates a newly selected database store and succeeds again when repeated.
Requires: python-package=pytest; scope=test

from pathlib import Path
from drydock_acceptance import database_environment
from cli.testing import cli_runner

with database_environment(url="sqlite://selected.db") as root:
    code, out, err = cli_runner("init")
    assert code == 0
    assert out == ""
    assert (root / "selected.db").exists()
    code, out, err = cli_runner("init")
    assert code == 0
=== END AC init-uses-selected-store ===

=== AC init-preserves-existing-rate ===
Intent: Reinitialization preserves an existing rate in the selected database.
Requires: python-package=pytest; scope=test

from drydock_acceptance import database_environment
from cli.testing import cli_runner
from persistence import open_database

with database_environment(url="sqlite://selected.db") as root:
    code, out, err = cli_runner("init")
    assert code == 0
    db = open_database(str(root / "selected.db"))
    try:
        date = "2099-01-02"
        currency = "ZZZ"
        rate = "0.943"
        db.rates.upsert(date=date, currency=currency, rate=rate)
    finally:
        db.close()
    code, out, err = cli_runner("init")
    assert code == 0
    db = open_database(str(root / "selected.db"))
    try:
        row = db.rates.get(date=date, currency=currency)
    finally:
        db.close()
    assert row is not None
    assert row.rate == rate
=== END AC init-preserves-existing-rate ===

## User Acceptance

- None.

## Guardrails

- Initialization must go through `persistence.initialize_database(dsn)`.
- Do not reset or delete data, author SQL, or initialize during ordinary application startup.
- Close every database handle returned by the initializer.

---
drydock_blueprint_id: a039fddb-5168-43eb-b93f-8cb9b0bdb486
drydock_core_id: a039fddb-5168-43eb-b93f-8cb9b0bdb486
---
# ARCHITECTURE: FxRates

| Field       | Value |
|-------------|-------|
| Version     | 20261105 V1 |
| Description | Defines the application, API, command, and persistence boundaries for the FxRates service. |
| Depends On  | DATABASE.md |
| Provides    | app_server.create_app, app_server.main:app, app_server.testing.web_client |
| Consumes    | rates.list |

## Intent

The application exposes a FastAPI JSON API and the `fxrates` command line over one configured SQLite database. Both paths use the generated persistence package; only that package accesses the database.

## Technology Stack

- Python 3.11 or newer supplies the application and command implementation.
- FastAPI defines the API application; uvicorn serves it on `127.0.0.1`.
- SQLite stores ECB rates through the generated persistence library.
- The CLI provides the root `fxrates` executable.
- pytest and FastAPI TestClient support the automated suite and API checks.
- ECB reference-rate files supply published rate history; POSIX shell runs the test and grading scripts.

## Component Boundaries

| Component | Responsibility | Allowed low-level access |
|---|---|---|
| `app_server` | Construct the FastAPI application and expose its test client helper. | FastAPI and services; no database driver. |
| `cli` | Parse command arguments and dispatch commands. | CLI library and application services; no database driver. |
| Feature services | Validate ECB inputs and implement API behavior. | Declared operations through `persistence`. |
| `persistence` | Own configured database connections, generated schema operations, and initialization. | Shipped persistence library and SQLite engine. |

`app_server.main` exposes `create_app()` and a module-level `app`. `app_server.testing.web_client()` returns a TestClient for `create_app()`. Feature routes are added by their owning feature stories.

The CLI foundation supplies the root executable and `cli.main(argv: list[str] | None = None) -> int`, with `cli.testing.cli_runner(*args)` returning `(exit_code, stdout, stderr)`. Command behavior belongs to the corresponding command stories.

## Data and Service Flow

The loader parses and validates a complete ECB history file before writing any rate. It then calls `db.rates.upsert` for each validated rate, preserving the published text and replacing a matching date/currency record. API services query rates through the generated `rates.get` and `rates.list` operations.

Database location resolves from `DATABASE_URL`, then `DATABASE_PATH`, then `data/app.db`. Explicit initialization uses `persistence.initialize_database(dsn)`. Ordinary application opens do not initialize the schema.

## Programmatic Acceptance

=== AC app-factory-contract ===
Intent: The application factory and module-level app are importable, and the published helper creates a FastAPI TestClient.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from fastapi import FastAPI
from fastapi.testclient import TestClient
from app_server.main import app, create_app
from app_server.testing import web_client

assert isinstance(create_app(), FastAPI)
assert isinstance(app, FastAPI)
client = web_client()
assert isinstance(client, TestClient)
=== END AC app-factory-contract ===

=== AC factory-is-independent-of-feature-routes ===
Intent: The foundation factory responds as a FastAPI application before feature routes are added.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.main import create_app

application = create_app()
assert application.openapi_url is not None
=== END AC factory-is-independent-of-feature-routes ===

## User Acceptance

- None.

## Guardrails

- Do not implement feature routes in the application-foundation story.
- Do not access a database driver outside the shipped persistence library.
- Resolve the database location from `DATABASE_URL`, then `DATABASE_PATH`, then `data/app.db`.
- Store published ECB rates as text and use Decimal for arithmetic.

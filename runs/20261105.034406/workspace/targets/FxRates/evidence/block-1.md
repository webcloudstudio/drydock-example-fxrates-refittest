# Evidence: Block 1 · Foundational (block-1)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 5296
- execution id: 20261105.035336.866Z-f9ede8fa

## Stories built
- Establish the Python application structure and FastAPI app factory. (application-foundation) [story]

## Acceptance tooling authorization
- ARCHITECTURE.md#e4b69f8f-87bb-5f9b-bec7-31b1b9bb9d9e: python-package=fastapi; scope=test; authorization=existing Target environment
- ARCHITECTURE.md#e4b69f8f-87bb-5f9b-bec7-31b1b9bb9d9e: python-package=httpx2; scope=test; authorization=Drydock test environment
- ARCHITECTURE.md#5ca40be2-362c-5591-b90c-fc2d926d5dad: python-package=fastapi; scope=test; authorization=existing Target environment
- ARCHITECTURE.md#5ca40be2-362c-5591-b90c-fc2d926d5dad: python-package=httpx2; scope=test; authorization=Drydock test environment

## Reusable compacts
- ARCHITECTURE_compact.md

## Stacked context
- implements: python.md (SP 973)
- compass: COMPASS.md (SP 752)
- implements: ARCHITECTURE.md (SP 1037)
- stack: common.md (SP 1812)
- stack: fastapi.md (SP 667)

## Build directory changes
- app_server/__init__.py
- app_server/main.py
- app_server/testing.py
- pyproject.toml
- tests/test_app_factory.py
- uv.lock

## Pre-build acceptance observation
- RED: e4b69f8f-87bb-5f9b-bec7-31b1b9bb9d9e (ARCHITECTURE.md)
  intent: The application factory and module-level app are importable, and the published helper creates a FastAPI TestClient.
  error: foundation not built: `app_server` is the package the web-server foundation (django.md, fastapi.md, flask.md) builds, and the build directory has no `app_server/`. The criterion exercises the built application, so it was not run.
- RED: 5ca40be2-362c-5591-b90c-fc2d926d5dad (ARCHITECTURE.md)
  intent: The foundation factory responds as a FastAPI application before feature routes are added.
  error: foundation not built: `app_server` is the package the web-server foundation (django.md, fastapi.md, flask.md) builds, and the build directory has no `app_server/`. The criterion exercises the built application, so it was not run.

## Post-build programmatic acceptance
- PASS: e4b69f8f-87bb-5f9b-bec7-31b1b9bb9d9e (ARCHITECTURE.md)
  intent: The application factory and module-level app are importable, and the published helper creates a FastAPI TestClient.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5ca40be2-362c-5591-b90c-fc2d926d5dad (ARCHITECTURE.md)
  intent: The foundation factory responds as a FastAPI application before feature routes are added.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
<reusable-compact filename="ARCHITECTURE.md">
- `app_server.main` exposes `create_app() -> FastAPI` and a module-level `app`; feature routes belong to their owning stories.
- `app_server.testing.web_client()` returns `TestClient(create_app())`.
- The app and CLI use the configured SQLite database through the shipped persistence package. Database location precedence: `DATABASE_URL`, `DATABASE_PATH`, then `data/app.db`; ordinary opens do not initialize the schema.
- Python 3.11+; use FastAPI, Uvicorn, pytest, and the root `fxrates` executable. Do not access a database driver outside `persistence`.
</reusable-compact>

RESULT: SUCCESS

FILES CHANGED:
- pyproject.toml
- uv.lock
- app_server/__init__.py
- app_server/main.py
- app_server/testing.py
- tests/test_app_factory.py

SUMMARY:
Added the FastAPI factory, module-level app, and TestClient helper, with tests for both declared acceptance contracts. `uv run pytest -q` passed: 5 tests. Dependencies were resolved together through `uv`.

BLOCKERS:
- None

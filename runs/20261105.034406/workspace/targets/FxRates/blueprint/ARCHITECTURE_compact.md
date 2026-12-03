<!-- Compacted from ARCHITECTURE.md sha256=50874869ddf0098687586a1ae5a645292abb618574e9d7a92cd562d9b9bec5e6 on 2026-11-04 by drydock build agent -->

- `app_server.main` exposes `create_app() -> FastAPI` and a module-level `app`; feature routes belong to their owning stories.
- `app_server.testing.web_client()` returns `TestClient(create_app())`.
- The app and CLI use the configured SQLite database through the shipped persistence package. Database location precedence: `DATABASE_URL`, `DATABASE_PATH`, then `data/app.db`; ordinary opens do not initialize the schema.
- Python 3.11+; use FastAPI, Uvicorn, pytest, and the root `fxrates` executable. Do not access a database driver outside `persistence`.

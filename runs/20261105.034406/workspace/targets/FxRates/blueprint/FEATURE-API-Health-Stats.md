---
drydock_blueprint_id: 4788fa59-d332-4ee2-b8e6-4fdb7bc67b38
drydock_core_id: 4788fa59-d332-4ee2-b8e6-4fdb7bc67b38
---
# FEATURE: API Health and Statistics

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Provides service health and stored-rate statistics endpoints. |
| Depends On | ARCHITECTURE.md, DATABASE.md |
| Provides | GET /health, GET /stats |
| Consumes | app_server.create_app, rates.list |

## Purpose

Provide a health response and statistics derived from the configured rates store. Statistics report distinct publication dates, stored rate rows, and the earliest and latest publication dates. An empty store reports null date bounds.

## Behavior

- `GET /health` returns status 200 with a JSON object whose status is `ok`.
- `GET /stats` returns status 200 with date count, rate count, and first and last publication dates.
- When the store has no rates, the date and rate counts are zero and both bounds are null.

## Programmatic Acceptance

=== AC health-endpoint ===
Intent: The health route is reachable and returns the service health response.
Requires: python-package=pytest; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client

client = web_client()
response = client.get("/health")
assert response.status_code == 200
assert response.json()["status"] == "ok"
=== END AC health-endpoint ===

=== AC stats-empty-store ===
Intent: Statistics report zero counts and null date bounds when the configured rates store has no rows.
Requires: python-package=pytest; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    db.rates.list()

client = web_client()
response = client.get("/stats")
assert response.status_code == 200
body = response.json()
assert body["dates"] == 0
assert body["rates"] == 0
assert body["first"] is None
assert body["last"] is None
=== END AC stats-empty-store ===

=== AC stats-populated-store ===
Intent: Statistics count the supplied publication dates and rows and derive their date bounds from stored data.
Requires: python-package=pytest; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

rows = [
    ("2099-01-02", "ZZZ", "0.943"),
    ("2099-01-02", "YYY", "1.5"),
    ("2099-01-04", "ZZZ", "7.45"),
]
with db_session() as db:
    for date, currency, rate in rows:
        db.rates.upsert(date=date, currency=currency, rate=rate)

client = web_client()
response = client.get("/stats")
assert response.status_code == 200
body = response.json()
assert body["dates"] == len({date for date, currency, rate in rows})
assert body["rates"] == len(rows)
assert body["first"] == min(date for date, currency, rate in rows)
assert body["last"] == max(date for date, currency, rate in rows)
=== END AC stats-populated-store ===

## User Acceptance

- None.

## Guardrails

- Derive all statistics from persisted rates; do not hardcode counts or date bounds.
- Use the declared persistence operations and do not open a database driver directly.

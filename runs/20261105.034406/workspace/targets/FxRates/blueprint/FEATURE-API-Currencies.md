---
drydock_blueprint_id: 377b9beb-0a65-405d-86c7-8cdc50bff783
drydock_core_id: 377b9beb-0a65-405d-86c7-8cdc50bff783
---
# FEATURE: API Currencies

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Lists currencies represented by stored rates. |
| Depends On | ARCHITECTURE.md, DATABASE.md |
| Provides | GET /currencies |
| Consumes | app_server.create_app, rates.list |

## Purpose

List currencies with at least one stored rate, sorted by currency code, and identify EUR as the base currency.

## Behavior

- `GET /currencies` returns status 200.
- The response includes base `EUR` and the ascending set of currencies present in stored rates.
- EUR is not added to the available-currency list unless it has a stored rate.

## Programmatic Acceptance

=== AC currencies-endpoint ===
Intent: The currencies route is reachable and returns the base currency alongside the sorted currencies represented in the store.
Requires: python-package=pytest; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

stored = [
    ("2099-01-02", "ZZZ", "0.943"),
    ("2099-01-02", "YYY", "1.5"),
    ("2099-01-03", "ZZZ", "7.45"),
]
with db_session() as db:
    for date, currency, rate in stored:
        db.rates.upsert(date=date, currency=currency, rate=rate)

client = web_client()
response = client.get("/currencies")
assert response.status_code == 200
body = response.json()
assert body["base"] == "EUR"
assert body["currencies"] == sorted({currency for date, currency, rate in stored})
=== END AC currencies-endpoint ===

=== AC currencies-empty-store ===
Intent: An empty rates store produces an empty currency list while retaining EUR as the base.
Requires: python-package=pytest; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client

client = web_client()
response = client.get("/currencies")
assert response.status_code == 200
body = response.json()
assert body["base"] == "EUR"
assert body["currencies"] == []
=== END AC currencies-empty-store ===

## User Acceptance

- None.

## Guardrails

- Include only currencies with at least one stored rate.
- Sort currency codes in ascending order and use EUR as the base.
- Do not access the database outside the generated persistence library.

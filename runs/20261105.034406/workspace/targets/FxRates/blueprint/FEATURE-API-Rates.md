---
drydock_blueprint_id: 5dd0576c-59e9-439d-94a8-d0994fd8b37f
drydock_core_id: 5dd0576c-59e9-439d-94a8-d0994fd8b37f
---
# FEATURE: API Rates

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Returns rates for an effective publication date or the latest publication. |
| Depends On | ARCHITECTURE.md, DATABASE.md |
| Provides | GET /rates/{date}, GET /rates/latest |
| Consumes | app_server.create_app, rates.list |

## Purpose

Return the rates from the latest ECB publication on or before a requested date, or from the latest publication when requested through `/rates/latest`.

## Behavior

- A date request echoes the requested date and returns the effective publication date.
- A request before the first publication returns 404; a malformed calendar date returns 422.
- `/rates/latest` uses the latest stored publication and reports `latest` as the requested value.
- Rates are returned as the stored text, with EUR as the base.

## Programmatic Acceptance

=== AC rates-effective-date ===
Intent: A date without a publication resolves to the latest seeded publication on or before it, and the returned rates preserve their input text.
Requires: python-package=pytest; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

requested = "2099-01-03"
publication = "2099-01-02"
currency = "ZZZ"
rate = "0.943"
with db_session() as db:
    db.rates.upsert(date=publication, currency=currency, rate=rate)

client = web_client()
response = client.get(f"/rates/{requested}")
assert response.status_code == 200
body = response.json()
assert body["date"] == publication
assert body["requested"] == requested
assert body["base"] == "EUR"
assert body["rates"][currency] == rate
=== END AC rates-effective-date ===

=== AC rates-latest ===
Intent: The latest route returns rates from the latest seeded publication and identifies the request as latest.
Requires: python-package=pytest; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

publication = "2099-01-04"
currency = "YYY"
rate = "7.45"
with db_session() as db:
    db.rates.upsert(date=publication, currency=currency, rate=rate)

client = web_client()
response = client.get("/rates/latest")
assert response.status_code == 200
body = response.json()
assert body["date"] == publication
assert body["requested"] == "latest"
assert body["base"] == "EUR"
assert body["rates"][currency] == rate
=== END AC rates-latest ===

=== AC rates-errors ===
Intent: The date route returns 404 when no publication exists by the requested date and 422 for a malformed calendar date.
Requires: python-package=pytest; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

publication = "2099-01-02"
currency = "ZZZ"
rate = "0.943"
with db_session() as db:
    db.rates.upsert(date=publication, currency=currency, rate=rate)

client = web_client()
not_found = client.get("/rates/1999-01-01")
assert not_found.status_code == 404
malformed = client.get("/rates/2099-13-01")
assert malformed.status_code == 422
=== END AC rates-errors ===

## User Acceptance

- None.

## Guardrails

- Resolve dates using stored publications only, never a hardcoded calendar or rate.
- Preserve each rate’s stored text in JSON.
- Return 404 when no publication is on or before the request and 422 for malformed dates.

---
drydock_blueprint_id: 5b25bcbe-3a8b-4e47-857c-82a0732eb644
drydock_core_id: 5b25bcbe-3a8b-4e47-857c-82a0732eb644
---
# FEATURE: API Convert

| Field | Value |
|-------|-------|
| Version | 20261105 V1 |
| Description | Converts amounts between currencies using effective ECB rates. |
| Depends On | ARCHITECTURE.md, DATABASE.md |
| Provides | GET /convert |
| Consumes | app_server.create_app, rates.list |

## Purpose

Convert an amount between two currencies using ECB rates for the effective publication date. EUR has an implicit rate of one. Compute with `Decimal`, preserving the original amount string in the response.

## Behavior

- The amount must match `[0-9]+(\.[0-9]+)?`; required inputs and malformed values return 422.
- The optional date uses the latest publication on or before it; without a date, use the latest publication.
- A currency without an effective rate returns 404.
- The returned cross-rate is rounded half-even to six decimal places. The result is computed from unrounded source rates and rounded half-even to two decimal places.

## Programmatic Acceptance

=== AC convert-derived-values ===
Intent: Conversion returns the effective date, echoes the supplied amount, and computes the cross-rate and result from stored Decimal rates with the specified rounding.
Requires: python-package=pytest; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from decimal import Decimal, ROUND_HALF_EVEN
from app_server.testing import web_client
from persistence.testing import db_session

publication = "2099-01-02"
from_currency = "ZZZ"
to_currency = "YYY"
from_rate = "2"
to_rate = "5"
amount = "2.00"
expected_rate = (Decimal(to_rate) / Decimal(from_rate)).quantize(
    Decimal("0.000001"), rounding=ROUND_HALF_EVEN
)
expected_result = (Decimal(amount) * Decimal(to_rate) / Decimal(from_rate)).quantize(
    Decimal("0.01"), rounding=ROUND_HALF_EVEN
)
with db_session() as db:
    db.rates.upsert(date=publication, currency=from_currency, rate=from_rate)
    db.rates.upsert(date=publication, currency=to_currency, rate=to_rate)

client = web_client()
response = client.get(
    "/convert",
    params={"from": from_currency, "to": to_currency, "amount": amount, "date": publication},
)
assert response.status_code == 200
body = response.json()
assert body["date"] == publication
assert body["from"] == from_currency
assert body["to"] == to_currency
assert body["amount"] == amount
assert body["rate"] == f"{expected_rate:.6f}"
assert body["result"] == f"{expected_result:.2f}"
=== END AC convert-derived-values ===

=== AC convert-validation-and-missing-rate ===
Intent: Conversion rejects a missing required amount and malformed amount with 422, and an unavailable currency with 404.
Requires: python-package=pytest; scope=test
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

publication = "2099-01-02"
currency = "ZZZ"
rate = "2"
with db_session() as db:
    db.rates.upsert(date=publication, currency=currency, rate=rate)

client = web_client()
missing = client.get("/convert", params={"from": currency, "to": currency})
assert missing.status_code == 422
malformed = client.get(
    "/convert", params={"from": currency, "to": currency, "amount": "1x"}
)
assert malformed.status_code == 422
unknown = client.get(
    "/convert", params={"from": currency, "to": "XXX", "amount": "1"}
)
assert unknown.status_code == 404
=== END AC convert-validation-and-missing-rate ===

## User Acceptance

- None.

## Guardrails

- Use `Decimal` for all arithmetic; never convert rates or amounts to floating point.
- Compute the result from the unrounded source rates, not the rounded response rate.
- Preserve the supplied amount string and use half-even rounding at the specified output boundaries.
- Do not access the database outside the generated persistence library.

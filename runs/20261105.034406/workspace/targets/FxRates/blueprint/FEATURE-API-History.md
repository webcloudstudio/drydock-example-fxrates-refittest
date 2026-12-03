---
drydock_blueprint_id: 99293ea3-3d76-4af6-a9b5-599a9e42a1d5
drydock_core_id: 99293ea3-3d76-4af6-a9b5-599a9e42a1d5
---
# FEATURE: API Currency History

| Field       | Value |
|-------------|-------|
| Version     | 20261105 V1 |
| Description | Returns a currency's stored rate history and summary statistics. |
| Depends On  | ARCHITECTURE.md, DATABASE.md |
| Provides    | GET /history/{code} |
| Consumes    | app_server.create_app, rates.list |

## Purpose

Provide `GET /history/{code}` with optional `start` and `end` date bounds. Bounds are inclusive, and returned points are ordered by date ascending.

## Behavior

- Return `currency`, `base` (`EUR`), `count`, `min`, `max`, `mean`, and `points`.
- Each point contains the publication `date` and its stored `rate` text.
- Select minimum and maximum by numeric rate value while returning the original stored text.
- Compute the mean using `Decimal`, round half-even to six decimal places, and return exactly six decimal places as a JSON string.
- For a known currency with no points in the requested range, return count zero, null summaries, and an empty points array.
- Return 404 only if the currency has no stored history at all, including EUR.
- Return 422 for malformed date bounds.

## Database Interface

- `FEATURE-ECB-002` — read: list rates with optional date and currency filters - supplies: `date`, `currency` - returns: `date`, `currency`, `rate`

## Programmatic Acceptance

=== AC history-range ===
Intent: The history endpoint returns points within inclusive bounds, in ascending date order, with summaries derived from the stored rate values.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from decimal import Decimal, ROUND_HALF_EVEN
from app_server.testing import web_client
from persistence.testing import db_session

values = [
    ("2099-01-03", "ZZZ", "1.5"),
    ("2099-01-02", "ZZZ", "0.943"),
    ("2099-01-04", "ZZZ", "7.45"),
]
with db_session() as db:
    for date, currency, rate in values:
        db.rates.upsert(date=date, currency=currency, rate=rate)

client = web_client()
response = client.get("/history/ZZZ", params={"start": "2099-01-02", "end": "2099-01-04"})
assert response.status_code == 200
body = response.json()
ordered = sorted(values, key=lambda item: item[0])
rates = [Decimal(rate) for _, _, rate in ordered]
mean = (sum(rates) / len(rates)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_EVEN)
assert body["points"] == [{"date": date, "rate": rate} for date, _, rate in ordered]
assert body["min"] == min(zip(rates, [rate for _, _, rate in ordered]))[1]
assert body["max"] == max(zip(rates, [rate for _, _, rate in ordered]))[1]
assert body["mean"] == f"{mean:.6f}"
assert body["count"] == len(ordered)
=== END AC history-range ===

=== AC history-empty-range ===
Intent: A known currency with history outside the requested bounds returns the specified empty-range shape rather than 404.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    db.rates.upsert(date="2099-02-01", currency="ZZZ", rate="1.2")

response = web_client().get("/history/ZZZ", params={"start": "2099-03-01"})
assert response.status_code == 200
body = response.json()
assert body["count"] == 0
assert body["min"] is None and body["max"] is None and body["mean"] is None
assert body["points"] == []
=== END AC history-empty-range ===

=== AC history-errors ===
Intent: Malformed date bounds receive 422, while a currency with no stored history receives 404.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    db.rates.upsert(date="2099-04-01", currency="ZZZ", rate="1")

client = web_client()
assert client.get("/history/ZZZ", params={"start": "2099-13-01"}).status_code == 422
assert client.get("/history/ZZZ", params={"end": "bad-date"}).status_code == 422
assert client.get("/history/NOH").status_code == 404
=== END AC history-errors ===

## User Acceptance

- None.

## Guardrails

- Preserve published rate text in points and min/max values.
- Use exact decimal arithmetic for statistics; do not use floating point.
- Keep bounds inclusive and points ordered by date ascending.
- Distinguish an empty bounded range from a currency with no history.

## Default history limit

When no bounds are supplied, return at most the newest 100 points in ascending date order. Calculate count and statistics over the returned points. All other history behavior remains unchanged.

=== AC uat-history-default-100 ===
Intent: Unbounded currency history returns the newest 100 points when more are available.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from datetime import date, timedelta
from app_server.testing import web_client
from persistence.testing import db_session

start = date(2098, 1, 1)
with db_session() as db:
    for n in range(201):
        db.rates.upsert(date=(start + timedelta(days=n)).isoformat(), currency="QZX", rate="2")
response = web_client().get("/history/QZX")
assert response.status_code == 200
body = response.json()
assert body["count"] == 100
assert len(body["points"]) == 100
assert body["points"][0]["date"] == (start + timedelta(days=201 - 100)).isoformat()
assert body["points"][-1]["date"] == (start + timedelta(days=200)).isoformat()
=== END AC uat-history-default-100 ===

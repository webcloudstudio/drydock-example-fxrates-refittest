---
drydock_id: TICKET-001
drydock_subject: Filter currencies by prefix
drydock_description: # Filter currencies by prefix Change GET /currencies: accept an optional `prefix` query parameter. When it is supplied, return only the currencies whose code starts with that prefix, still ascending. Without it the response is unchanged. `b
drydock_create_dtm: 2026-11-15T01:17:43.852735+00:00
drydock_source_dtm: 2026-11-15T01:17:43.852735+00:00
drydock_source: ticket-file
drydock_source_ref: uat-currencies-prefix.md#ecf3fbc0d4e3
drydock_amends: FEATURE-API-Currencies.md
drydock_kind: blueprint
drydock_operation: change
drydock_status: incorporated
drydock_blueprint_id: 476c787a-b4fe-4dde-9c74-271f51639e7f
drydock_core_id: 377b9beb-0a65-405d-86c7-8cdc50bff783
drydock_request_id: bb4cc59c-49bf-4e01-912d-c85087fecf1d
---

## Change

# Filter currencies by prefix Change GET /currencies: accept an optional `prefix` query parameter. When it is supplied, return only the currencies whose code starts with that prefix, still ascending. Without it the response is unchanged. `b

## Contract Delta

To be established from the source ticket and the amended Blueprint.

## Source Evidence

# Filter currencies by prefix

Change GET /currencies: accept an optional `prefix` query parameter. When it is
supplied, return only the currencies whose code starts with that prefix, still ascending. Without
it the response is unchanged. `base` is always `EUR`.

=== AC uat-currencies-prefix ===
Intent: The prefix query parameter filters the currency list; without it the list is unchanged.
Requires: python-package=fastapi; scope=test
Requires: python-package=httpx2; scope=test

from app_server.testing import web_client
from persistence.testing import db_session

with db_session() as db:
    for currency in ("QQA", "QQB", "QXA"):
        db.rates.upsert(date="2096-01-02", currency=currency, rate="2")
client = web_client()
body = client.get("/currencies?prefix=QQ").json()
assert body["base"] == "EUR"
assert body["currencies"] == ["QQA", "QQB"]
everything = client.get("/currencies").json()["currencies"]
assert {"QQA", "QQB", "QXA"} <= set(everything)
assert everything == sorted(everything)
=== END AC uat-currencies-prefix ===

## Acceptance Conditions

To be established during refit matching.

## Impact

Owner: FEATURE-API-Currencies.md

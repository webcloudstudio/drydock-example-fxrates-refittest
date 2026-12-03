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

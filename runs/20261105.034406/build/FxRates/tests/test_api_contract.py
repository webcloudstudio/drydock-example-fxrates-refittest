"""HTTP status and parsed response contracts for the public API."""

from datetime import date, timedelta

from app_server.testing import web_client
from persistence.testing import committed_session


def _seed(date, currency, rate):
    with committed_session() as db:
        db.rates.upsert(date=date, currency=currency, rate=rate)


def test_stats_and_latest_response_are_query_derived():
    _seed("2099-03-01", "TST", "1.2500")
    client = web_client()
    stats = client.get("/stats")
    assert stats.status_code == 200
    assert stats.json()["last"] >= "2099-03-01"
    latest = client.get("/rates/2099-03-01")
    assert latest.status_code == 200
    assert latest.json()["date"] == "2099-03-01"
    assert latest.json()["rates"]["TST"] == "1.2500"


def test_rate_effective_date_before_first_publication_is_not_found():
    response = web_client().get("/rates/1900-01-01")
    assert response.status_code == 404


def test_convert_requires_parameters_and_rejects_unknown_codes():
    client = web_client()
    assert client.get("/convert").status_code == 422
    assert client.get(
        "/convert", params={"from": "EUR", "to": "NOPE", "amount": "1"}
    ).status_code == 404
    assert client.get(
        "/convert", params={"from": "EUR", "to": "EUR", "amount": "-1"}
    ).status_code == 422


def test_history_empty_range_and_invalid_end_date():
    _seed("2099-04-01", "RNG", "2.00")
    client = web_client()
    empty = client.get("/history/RNG", params={"start": "2099-04-02"})
    assert empty.status_code == 200
    assert empty.json() == {
        "currency": "RNG", "base": "EUR", "count": 0,
        "min": None, "max": None, "mean": None, "points": [],
    }
    assert client.get("/history/RNG", params={"end": "bad"}).status_code == 422


def test_history_unknown_currency_is_not_found():
    assert web_client().get("/history/ZZQ").status_code == 404


def test_unbounded_history_returns_newest_100_points_in_ascending_order():
    first = date(2098, 1, 1)
    with committed_session() as db:
        for offset in range(101):
            db.rates.upsert(
                date=(first + timedelta(days=offset)).isoformat(),
                currency="LIM",
                rate="2",
            )

    response = web_client().get("/history/LIM")

    assert response.status_code == 200
    body = response.json()
    assert body["count"] == 100
    assert body["points"][0]["date"] == (first + timedelta(days=1)).isoformat()
    assert body["points"][-1]["date"] == (first + timedelta(days=100)).isoformat()
    assert body["points"] == sorted(body["points"], key=lambda point: point["date"])

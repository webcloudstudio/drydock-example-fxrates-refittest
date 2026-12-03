"""Behavioral coverage for the ECB loader and HTTP service."""
import pytest

from app_server.testing import web_client
from persistence.testing import committed_session
from services.ecb_loader import load_ecb_file


def test_loader_preserves_text_and_replaces_existing(tmp_path):
    with committed_session() as db:
        db.rates.upsert(date="2099-01-02", currency="ZZZ", rate="0.9430")
    path = tmp_path / "history.csv"
    path.write_text("Date,ZZZ,\n2099-01-02,0.943,\n", encoding="utf-8")
    assert load_ecb_file(path) == (1, 1)
    with committed_session() as db:
        assert db.rates.get(date="2099-01-02", currency="ZZZ").rate == "0.943"


def test_loader_rejects_complete_file_before_writing(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("Date,ZZZ,\n2099-01-03,1.25,\n2099-01-04,1.0x,\n", encoding="utf-8")
    with pytest.raises(ValueError):
        load_ecb_file(path)
    with committed_session() as db:
        assert db.rates.get(date="2099-01-03", currency="ZZZ") is None


def test_foundation_routes_and_currency_listing():
    with committed_session() as db:
        db.rates.upsert(date="2099-01-02", currency="ZZZ", rate="0.943")
        db.rates.upsert(date="2099-01-02", currency="YYY", rate="1.5")
    client = web_client()
    assert client.get("/health").json() == {"status": "ok"}
    currencies = client.get("/currencies").json()
    assert currencies["base"] == "EUR"
    assert {"YYY", "ZZZ"}.issubset(currencies["currencies"])
    stats = client.get("/stats").json()
    assert stats["dates"] >= 1 and stats["rates"] >= 2
    assert stats["first"] <= "2099-01-02" <= stats["last"]


def test_effective_rates_and_decimal_conversion():
    with committed_session() as db:
        db.rates.upsert(date="2099-01-02", currency="ZZZ", rate="2")
        db.rates.upsert(date="2099-01-02", currency="YYY", rate="5")
    client = web_client()
    body = client.get("/rates/2099-01-03").json()
    assert (body["date"], body["requested"], body["rates"]["ZZZ"]) == ("2099-01-02", "2099-01-03", "2")
    converted = client.get("/convert", params={"from": "ZZZ", "to": "YYY", "amount": "2.00", "date": "2099-01-02"}).json()
    assert converted["rate"] == "2.500000" and converted["result"] == "5.00"
    assert converted["amount"] == "2.00"


def test_history_bounds_and_exact_summary():
    with committed_session() as db:
        db.rates.upsert(date="2099-02-01", currency="HIS", rate="1")
        db.rates.upsert(date="2099-02-02", currency="HIS", rate="2")
    body = web_client().get("/history/HIS", params={"start": "2099-02-02"}).json()
    assert body["count"] == 1 and body["min"] == body["max"] == "2"
    assert body["mean"] == "2.000000"
    assert body["points"] == [{"date": "2099-02-02", "rate": "2"}]


def test_routes_report_declared_error_statuses():
    client = web_client()
    assert client.get("/rates/1999-01-01").status_code == 404
    assert client.get("/rates/2099-13-01").status_code == 422
    assert client.get("/history/ABSENT").status_code == 404
    assert client.get("/history/HIS", params={"start": "bad-date"}).status_code == 422
    assert client.get("/convert", params={"from": "ZZZ", "to": "YYY", "amount": "1x"}).status_code == 422

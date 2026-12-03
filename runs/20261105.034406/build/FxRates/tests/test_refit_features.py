"""Regression coverage for the read-only validator and currency prefix filter."""

from cli.testing import cli_runner
from persistence.testing import committed_session
from app_server.testing import web_client


def test_validate_reports_counts_without_opening_database(tmp_path, monkeypatch):
    path = tmp_path / "ok.csv"
    path.write_text(
        "Date,USD,JPY\n2025-01-02,2,150\n2025-01-03,4,160\n2025-01-06,6,180\n",
        encoding="utf-8",
    )

    def fail_if_opened(_dsn):
        raise AssertionError("validate must not open the database")

    monkeypatch.setattr("services.ecb_loader.open_database", fail_if_opened)
    code, out, err = cli_runner("validate", str(path))

    assert (code, out, err) == (0, "dates,rates\n3,6\n", "")


def test_validate_rejects_later_invalid_row_with_no_output(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text(
        "Date,USD,JPY\n2025-01-02,2,150\n2025-01-03,0,160\n",
        encoding="utf-8",
    )

    code, out, err = cli_runner("validate", str(path))

    assert code == 3
    assert out == ""
    assert err.count("\n") == 1
    assert "3" in err


def test_validate_missing_file_and_missing_argument_have_distinct_statuses(tmp_path):
    assert cli_runner("validate", str(tmp_path / "missing.csv"))[0] == 1
    assert cli_runner("validate")[0] == 2


def test_currencies_prefix_filters_sorted_codes_and_preserves_base():
    with committed_session() as db:
        for currency in ("QQA", "QQB", "QXA"):
            db.rates.upsert(date="2096-01-02", currency=currency, rate="2")

    client = web_client()
    filtered = client.get("/currencies?prefix=QQ")
    all_currencies = client.get("/currencies")

    assert filtered.status_code == 200
    assert filtered.json() == {"base": "EUR", "currencies": ["QQA", "QQB"]}
    assert all_currencies.status_code == 200
    assert {"QQA", "QQB", "QXA"} <= set(all_currencies.json()["currencies"])
    assert all_currencies.json()["currencies"] == sorted(all_currencies.json()["currencies"])

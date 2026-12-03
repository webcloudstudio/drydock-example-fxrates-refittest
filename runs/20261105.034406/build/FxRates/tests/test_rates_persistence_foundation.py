from persistence.testing import db_session


def test_rates_get_reads_upserted_published_text() -> None:
    with db_session() as db:
        key = {"date": "2099-01-02", "currency": "ZZZ"}
        db.rates.upsert(**key, rate="0.9430")
        row = db.rates.get(**key)
        assert row is not None
        assert (row.date, row.currency, row.rate) == (key["date"], key["currency"], "0.9430")


def test_rates_list_filters_and_orders_rows() -> None:
    with db_session() as db:
        rows = [
            ("2099-01-03", "ZZZ", "1.5"),
            ("2099-01-02", "ZZZ", "7.45"),
            ("2099-01-02", "YYY", "0.943"),
        ]
        for date, currency, rate in rows:
            db.rates.upsert(date=date, currency=currency, rate=rate)
        observed = db.rates.list(date="2099-01-02")
        assert [(row.date, row.currency, row.rate) for row in observed] == [
            ("2099-01-02", "YYY", "0.943"),
            ("2099-01-02", "ZZZ", "7.45"),
        ]


def test_rates_upsert_replaces_existing_value() -> None:
    with db_session() as db:
        key = {"date": "2099-01-04", "currency": "ZZZ"}
        db.rates.upsert(**key, rate="0.943")
        db.rates.upsert(**key, rate="0.9430")
        row = db.rates.get(**key)
        assert row is not None
        assert row.rate == "0.9430"

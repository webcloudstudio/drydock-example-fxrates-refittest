"""FastAPI application and currency rate routes."""
from __future__ import annotations

import re
from datetime import date
from decimal import Decimal, ROUND_HALF_EVEN

from fastapi import FastAPI, HTTPException, Query

from persistence import open_database
from services.ecb_loader import database_dsn


def _rows():
    db = open_database(database_dsn())
    try:
        return db.rates.list()
    finally:
        db.close()


def _valid_date(value: str) -> str:
    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail="invalid date") from exc
    if parsed.isoformat() != value:
        raise HTTPException(status_code=422, detail="invalid date")
    return value


def _effective(rows, requested: str | None):
    dates = sorted({row.date for row in rows})
    if requested is None:
        requested = "latest"
        chosen = dates[-1] if dates else None
    else:
        _valid_date(requested)
        chosen = max((item for item in dates if item <= requested), default=None)
    if chosen is None:
        raise HTTPException(status_code=404, detail="publication not found")
    return requested, chosen


def create_app() -> FastAPI:
    """Create the FxRates ASGI application."""
    app = FastAPI()

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.get("/stats")
    def stats():
        rows = _rows()
        dates = sorted({row.date for row in rows})
        return {"dates": len(dates), "rates": len(rows), "first": dates[0] if dates else None, "last": dates[-1] if dates else None}

    @app.get("/currencies")
    def currencies(prefix: str | None = Query(None)):
        currencies = sorted({row.currency for row in _rows()})
        if prefix is not None:
            currencies = [currency for currency in currencies if currency.startswith(prefix)]
        return {"base": "EUR", "currencies": currencies}

    @app.get("/rates/latest")
    def latest_rates():
        return rate_response(None)

    def rate_response(requested):
        rows = _rows()
        asked, effective = _effective(rows, requested)
        values = {row.currency: row.rate for row in rows if row.date == effective}
        return {"date": effective, "requested": asked, "base": "EUR", "rates": values}

    @app.get("/rates/{requested}")
    def rates_by_date(requested: str):
        return rate_response(requested)

    @app.get("/convert")
    def convert(from_code: str = Query(alias="from"), to_code: str = Query(alias="to"), amount: str = Query(...), requested: str | None = Query(None, alias="date")):
        if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", amount):
            raise HTTPException(status_code=422, detail="invalid amount")
        rows = _rows()
        asked, effective = _effective(rows, requested)
        selected = {row.currency: Decimal(row.rate) for row in rows if row.date == effective}
        source = Decimal(1) if from_code == "EUR" else selected.get(from_code)
        target = Decimal(1) if to_code == "EUR" else selected.get(to_code)
        if source is None or target is None:
            raise HTTPException(status_code=404, detail="currency rate not found")
        cross = target / source
        result = Decimal(amount) * target / source
        return {"date": effective, "from": from_code, "to": to_code, "amount": amount,
                "rate": f"{cross.quantize(Decimal('0.000001'), rounding=ROUND_HALF_EVEN):.6f}",
                "result": f"{result.quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN):.2f}"}

    @app.get("/history/{code}")
    def history(code: str, start: str | None = None, end: str | None = None):
        if start is not None: _valid_date(start)
        if end is not None: _valid_date(end)
        all_rows = _rows()
        currency_rows = [row for row in all_rows if row.currency == code]
        if not currency_rows:
            raise HTTPException(status_code=404, detail="currency history not found")
        points = [row for row in currency_rows if (start is None or row.date >= start) and (end is None or row.date <= end)]
        points.sort(key=lambda row: row.date)
        if start is None and end is None:
            points = points[-100:]
        if not points:
            return {"currency": code, "base": "EUR", "count": 0, "min": None, "max": None, "mean": None, "points": []}
        numeric = [(Decimal(row.rate), row.rate) for row in points]
        mean = (sum((value for value, _ in numeric), Decimal(0)) / len(numeric)).quantize(Decimal("0.000001"), rounding=ROUND_HALF_EVEN)
        return {"currency": code, "base": "EUR", "count": len(points), "min": min(numeric, key=lambda pair: pair[0])[1],
                "max": max(numeric, key=lambda pair: pair[0])[1], "mean": f"{mean:.6f}",
                "points": [{"date": row.date, "rate": row.rate} for row in points]}

    return app


app = create_app()

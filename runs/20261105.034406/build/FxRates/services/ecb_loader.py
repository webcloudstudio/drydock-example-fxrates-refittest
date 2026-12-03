"""Complete-file validation and loading for ECB history CSV files."""
from __future__ import annotations

import csv
import re
from datetime import date
from pathlib import Path
import os

from persistence import open_database

RATE = re.compile(r"[0-9]+(?:\.[0-9]+)?\Z")
CURRENCY = re.compile(r"[A-Z]{3}\Z")


def database_dsn() -> str:
    return os.environ.get("DATABASE_URL") or os.environ.get("DATABASE_PATH") or "data/app.db"


def validate_ecb_file(path: str | Path) -> tuple[int, int, list[tuple[str, str, str]]]:
    """Validate a complete ECB CSV without opening the configured database."""
    try:
        with Path(path).open("r", newline="", encoding="utf-8-sig") as stream:
            reader = csv.reader(stream)
            rows = [(row, reader.line_num) for row in reader]
    except (OSError, UnicodeError, csv.Error) as exc:
        raise OSError(f"cannot read ECB file: {exc}") from exc
    if not rows:
        raise ValueError("invalid CSV on line 1: CSV is empty")
    header, header_line = rows[0]
    if header and header[-1] == "":
        header = header[:-1]
    if len(header) < 2 or header[0] != "Date" or any(not CURRENCY.fullmatch(c) for c in header[1:]) or len(set(header[1:])) != len(header[1:]):
        raise ValueError(f"invalid ECB header on line {header_line}")
    parsed: list[tuple[str, str, str]] = []
    seen_dates: set[str] = set()
    active_dates: set[str] = set()
    for raw, line_number in rows[1:]:
        values = list(raw)
        if values and values[-1] == "":
            values.pop()
        if len(values) != len(header):
            raise ValueError(f"invalid row width on line {line_number}")
        date_text = values[0]
        try:
            parsed_date = date.fromisoformat(date_text)
        except ValueError as exc:
            raise ValueError(f"invalid date on line {line_number}") from exc
        if parsed_date.isoformat() != date_text or date_text in seen_dates:
            raise ValueError(f"invalid or duplicate date on line {line_number}")
        seen_dates.add(date_text)
        for currency, rate in zip(header[1:], values[1:], strict=True):
            if rate == "N/A":
                continue
            if not RATE.fullmatch(rate) or not any(ch != "0" and ch != "." for ch in rate):
                raise ValueError(f"invalid rate on line {line_number}")
            parsed.append((date_text, currency, rate))
            active_dates.add(date_text)
    return len(active_dates), len(parsed), parsed


def load_ecb_file(path: str | Path) -> tuple[int, int]:
    """Validate a whole ECB CSV, then upsert accepted rates; return date and rate counts."""
    dates, rates, parsed = validate_ecb_file(path)
    db = open_database(database_dsn())
    try:
        for date_text, currency, rate in parsed:
            db.rates.upsert(date=date_text, currency=currency, rate=rate)
    finally:
        db.close()
    return dates, rates

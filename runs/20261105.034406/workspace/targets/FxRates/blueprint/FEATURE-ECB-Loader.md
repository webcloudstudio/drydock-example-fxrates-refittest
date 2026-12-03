---
drydock_blueprint_id: 29275f15-84ea-45d4-8c93-8ab75c80dd31
drydock_core_id: 29275f15-84ea-45d4-8c93-8ab75c80dd31
---
# FEATURE: ECB Loader

| Field       | Value |
|-------------|-------|
| Version     | 20261105 V1 |
| Description | Validates ECB history CSV files completely before atomically replacing stored rates. |
| Depends On  | DATABASE.md, ARCHITECTURE.md |
| Provides    | load_ecb_file |
| Consumes    | rates.upsert |

## Purpose

Load ECB history files into the configured rates store. The loader owns parsing, complete-file validation, and the write boundary; the CLI load and fetch commands call this interface.

## Processing Contract

- Read the entire CSV before the first persistence write.
- The header begins with `Date`; remaining nonempty fields are three-letter uppercase currency codes. Ignore a trailing empty field caused by the ECB's trailing comma.
- For each row, require a real calendar date in `YYYY-MM-DD` form, unique within the file, and exactly one value per currency after trailing-empty-field handling.
- Accept `N/A` as an absent rate and do not store it. Every other rate must match `[0-9]+(\.[0-9]+)?` and be nonzero.
- Reject the whole file if any header, row width, date, duplicate date, or rate is invalid. A rejected file performs no writes.
- Store accepted rate strings exactly as supplied, replacing existing values for the same date and currency through `rates.upsert`.
- Report the number of distinct dates with at least one stored rate and the number of rates stored from the file.

## Interface

`load_ecb_file(path)` returns the counts needed by the command layer: dates with at least one non-N/A rate and non-N/A rates in the accepted file. It raises a validation error for rejected content and an operational error when the file cannot be read.

## Programmatic Acceptance

=== AC loader-preserves-text ===
Intent: The loader stores supplied published rate text without normalization and replaces a matching stored rate.
Requires: python-package=pytest; scope=test

import csv
import tempfile
from pathlib import Path
from persistence.testing import db_session
from services.ecb_loader import load_ecb_file

date = "2099-01-02"
currency = "ZZZ"
published = "0.943"
replacement = "0.9430"

with db_session() as db:
    db.rates.upsert(date=date, currency=currency, rate=replacement)

with tempfile.TemporaryDirectory() as directory:
    path = Path(directory) / "history.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["Date", currency, ""])
        writer.writerow([date, published, ""])
    result = load_ecb_file(path)
    with db_session() as db:
        row = db.rates.get(date=date, currency=currency)
    assert row is not None
    assert row.rate == published

=== END AC loader-preserves-text ===

=== AC loader-rejects-without-writing ===
Intent: A malformed rate in any row rejects the complete file before its valid earlier row can be stored.
Requires: python-package=pytest; scope=test

import csv
import tempfile
from pathlib import Path
from persistence.testing import db_session
from services.ecb_loader import load_ecb_file

valid_date = "2099-01-03"
invalid_date = "2099-01-04"
currency = "ZZZ"

with db_session() as db:
    before = len(db.rates.list())

with tempfile.TemporaryDirectory() as directory:
    path = Path(directory) / "history.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["Date", currency, ""])
        writer.writerow([valid_date, "1.25", ""])
        writer.writerow([invalid_date, "1.0x", ""])
    try:
        load_ecb_file(path)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid file was accepted")

with db_session() as db:
    rows = db.rates.list()
    assert not any(row.date in {valid_date, invalid_date} and row.currency == currency for row in rows)
=== END AC loader-rejects-without-writing ===

## User Acceptance

- None.

## Guardrails

- Validate the full file before the first write.
- Do not use floating-point arithmetic or normalize published rate strings.
- Do not reach SQLite except through the generated persistence package.

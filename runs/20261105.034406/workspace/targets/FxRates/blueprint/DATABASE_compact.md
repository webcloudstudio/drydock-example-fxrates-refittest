<!-- Compacted from DATABASE.md sha256=d0b6a05788ff6f1bea6e2a9d1828d589a298800b762d616a55eeace1b3827232 on 2026-11-04 by drydock build agent -->

- Rates are stored as text and preserve the ECB’s exact spelling. The unique key is `(date, currency)`.
- Application access uses `persistence.open_database(dsn)` and generated `db.rates.get(date=..., currency=...)`, `db.rates.list(...)`, and `db.rates.upsert(date=..., currency=..., rate=...)` operations. Do not access the database driver directly or author SQL.
- Resolve the database from `DATABASE_URL`, then `DATABASE_PATH`, then `data/app.db`.
- Explicit initialization uses `persistence.initialize_database(dsn)`, preserves existing data, and requires closing the returned database handle. Ordinary opens do not initialize the schema.

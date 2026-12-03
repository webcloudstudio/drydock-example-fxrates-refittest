# drydock FxRates Uat Case

Drydock uat - FxRates is the web-service kit and the first to exercise FastAPI. The source is an original brief for a currency rates service: a command line loads the European Central Bank euro reference rate history into SQLite, and a FastAPI JSON API serves rates by date (resolved to the latest publication on or before it), conversions between any two currencies with exact decimal rounding, and a currency's history. The supplied grader, sources/run.sh, loads real ECB files for January 2025 plus two February dates, starts the server on a free local port, and makes 35 checks of command output and HTTP status and JSON body. Run with drydock uat FxRates. Source Repo: none, the brief is original to this kit; data from the ECB euro foreign exchange reference rates.

## Intent

Build a currency rates service, an executable named `fxrates` at the application root, as
described in `sources/INSTRUCTIONS.md`. A command line loads the ECB euro reference rate history
into SQLite, and a FastAPI JSON API serves the rates on a date, conversions between any two
currencies, and a currency's history with minimum, maximum, and mean.

Correctness is measured by `sources/run.sh`: it loads the supplied ECB files, starts the server on
a free local port, and makes 35 checks of command output and HTTP status and JSON body. The goal is
every check passing.

## What It Does

Convert an amount between two currencies using ECB rates for the effective publication date. EUR has an implicit rate of one. Compute with `Decimal`, preserving the original amount string in the response.

List currencies with at least one stored rate, sorted by currency code, and identify EUR as the base currency.

Provide a health response and statistics derived from the configured rates store. Statistics report distinct publication dates, stored rate rows, and the earliest and latest publication dates. An empty store reports null date bounds.

Provide `GET /history/{code}` with optional `start` and `end` date bounds. Bounds are inclusive, and returned points are ordered by date ascending.

Return the rates from the latest ECB publication on or before a requested date, or from the latest publication when requested through `/rates/latest`.

Provide the executable and Python interfaces that later command stories use to deliver `init`, `load`, `fetch`, and `serve`. This story establishes those entry points without implementing command behavior.

`fxrates init` creates missing schema objects in the selected database through the generated persistence initializer, then closes the returned database handle. It is safe to run repeatedly and preserves existing rates.

`fxrates fetch` downloads the ECB history ZIP, extracts `eurofxref-hist.csv`, and passes that file through the same complete validation and atomic loading behavior as `fxrates load`.

Expose the ECB file loader through `fxrates load <csv>`. Successful loads print a two-line CSV summary: the header `dates,rates`, then the count of dates with at least one stored rate and the number of rates stored.

Load ECB history files into the configured rates store. The loader owns parsing, complete-file validation, and the write boundary; the CLI load and fetch commands call this interface.

Supply the project's automated verification suite and a POSIX-compatible `bin/test.sh` that runs pytest from the application root. The runner exits zero only when every test passes.

## Stack

Python

## Setup and Running

**Before first run:**

- Confirm the repository has the expected remote with `git remote -v`; add `origin` if the startup guard requires it.
- Run `git status --short` and commit or intentionally stash local changes before deployment-oriented runs.

**Install dependencies:**

```bash
uv sync
```

## Verification

```bash
bash bin/test.sh
```

## Next Steps

- Complete the first-run checks above.
- Run `bash bin/test.sh` before making release or deployment changes.

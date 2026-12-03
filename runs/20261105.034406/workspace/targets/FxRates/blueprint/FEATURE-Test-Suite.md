---
drydock_blueprint_id: 994da6cb-f1b6-4add-a920-e3e7f4e968e1
drydock_core_id: 994da6cb-f1b6-4add-a920-e3e7f4e968e1
---
# FEATURE: Offline Test Suite

| Field       | Value |
|-------------|-------|
| Version     | 20261105 V1 |
| Description | Provides an offline pytest suite and a POSIX test runner for FxRates. |
| Depends On  | FEATURE-Database-Init.md, FEATURE-ECB-Fetch.md, FEATURE-ECB-Load-Command.md, FEATURE-API-Health-Stats.md, FEATURE-API-Currencies.md, FEATURE-API-Rates.md, FEATURE-API-Convert.md, FEATURE-API-History.md |
| Provides    | bin/test.sh, pytest suite |
| Consumes    | fxrates init, fxrates load, fxrates fetch, GET /health, GET /stats, GET /currencies, GET /rates/{date}, GET /rates/latest, GET /convert, GET /history/{code} |

## Purpose

Supply the project's automated verification suite and a POSIX-compatible `bin/test.sh` that runs pytest from the application root. The runner exits zero only when every test passes.

## Test Requirements

- Cover each CLI command, usage behavior, exit code, and output contract.
- Cover every loader validation rule, atomic rejection, exact rate text storage, and replacement of an existing date/currency rate.
- Cover all API routes, effective-date resolution, rounding, required and malformed parameters, unknown currencies, and empty history ranges.
- Cover initialization of a missing store, repeated initialization, and preservation of existing rates.
- Stub fetch downloads for successful extraction/loading and operational download failure; tests must not access the network.
- Each test owns its records and uses an isolated initialized database. Initialize through the application init command or generated persistence initializer before table operations.
- Keep the suite offline and deterministic. Do not delete or replace the configured working application database.

## Programmatic Acceptance

=== AC test-runner-contract ===
Intent: The project's POSIX test runner executes the pytest suite and returns success when the suite passes.
Requires: executable=sh; scope=test

import subprocess

result = subprocess.run(["sh", "bin/test.sh"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC test-runner-contract ===

## User Acceptance

- None.

## Guardrails

- Fetch tests replace the download with a stub and never use the network.
- Tests use isolated initialized stores and preserve the configured working database.
- `bin/test.sh` is POSIX-compatible and reports success only if all tests pass.

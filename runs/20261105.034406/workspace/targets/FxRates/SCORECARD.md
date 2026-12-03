# Scorecard: FxRates

## Specification

> **NOT YET RUN**
> drydock score spec FxRates

## Acceptance

> **PASSED**
> drydock score ac FxRates · 2026-11-15T01:21:18.465+00:00

PASS 37   FAIL 0   UNVERIFIED 0   PREPASSED 1   (38 AC total)

## Build

> **RECORDED**
> drydock score build FxRates

Blocks: 7   Repaired: 1   Failed: 0
Tokens: 633,887 (cached 553,088, output 6,614)   Cache hit rate: 88.2%

## Release

> **RELEASED**
> drydock score release FxRates · 2026-11-15T01:22:58.020+00:00

- Verdict: PASSED

FxRates: PASSED — 10 of 10

  st-001  MET       ["sh", "sources/run.sh"] exited 0; sh sources/run.sh exited 0; sources/run.sh: FxRates: 35 passed, 0 failed (of 35)
  st-002  MET       sh bin/test.sh: 47 passed in 0.74s; bin/test.sh is executable and uses a POSIX shell
  st-003  MET       .drydock-probe/assess.py: invalid load returned exit code 3 and created no row; services/ecb_loader.py: validation completes before database opening and writes use upsert
  st-004  MET       sources/run.sh: PASS H1: GET /health; app_server/main.py: health returns {"status":"ok"}
  st-005  MET       .drydock-probe/assess.py: 2099-01-04 resolved to 2099-01-03 and 1999-01-01 returned 404; sources/run.sh: PASS H4, H5, H6, H7, H8
  st-006  MET       sources/run.sh: PASS H9 through H12 and H17 through H21; app_server/main.py: Decimal arithmetic uses ROUND_HALF_EVEN; bin/test.sh: 47 passed
  st-007  MET       .drydock-probe/assess.py: malformed amount and missing amount returned 422; unknown currency returned 404; sources/run.sh: PASS H13 through H16 and H21
  st-008  MET       services/ecb_loader.py: database_dsn prioritizes DATABASE_URL; app_server/main.py: persistence access uses open_database and db.rates.list; schema.sql: rate is declared TEXT NOT NULL; persistence/schema.py: rate fields are typed str
  st-009  MET       ["unshare", "-rn", "sh", "bin/test.sh"] exited 0; unshare -rn sh bin/test.sh exited 0; unshare output: 47 passed in 0.77s
  st-010  MET       tests/test_fetch_load_commands.py: successful fetch patches download_archive and loads data; tests/test_fetch_load_commands.py: failed download asserts exit code 1; bin/test.sh: 47 passed
  reported: Build directory has uncommitted changes

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| st-001 | technical | The completed fxrates shall make sh sources/run.sh exit zero; that script's exit status is the sole acceptance verdict. | MET | ["sh", "sources/run.sh"] exited 0; sh sources/run.sh exited 0; sources/run.sh: FxRates: 35 passed, 0 failed (of 35) |
| st-002 | technical | The application shall provide a POSIX-compatible bin/test.sh that exits zero when every automated test passes. | MET | sh bin/test.sh: 47 passed in 0.74s; bin/test.sh is executable and uses a POSIX shell |
| st-003 | behavioral | When an ECB history file is loaded, the application shall store every non-N/A rate as published text, replace rates already stored for the same date and currency, and, if any row is invalid, exit 3 and store nothing. | MET | .drydock-probe/assess.py: invalid load returned exit code 3 and created no row; services/ecb_loader.py: validation completes before database opening and writes use upsert |
| st-004 | technical | When fxrates serve --port is run, the application shall answer GET /health on 127.0.0.1 at that port with status 200 and {"status": "ok"}. | MET | sources/run.sh: PASS H1: GET /health; app_server/main.py: health returns {"status":"ok"} |
| st-005 | behavioral | When rates or a conversion are requested for a date, the application shall use the latest publication date on or before it, and respond 404 when there is none. | MET | .drydock-probe/assess.py: 2099-01-04 resolved to 2099-01-03 and 1999-01-01 returned 404; sources/run.sh: PASS H4, H5, H6, H7, H8 |
| st-006 | behavioral | The application shall compute /convert rates and results and /history statistics with exact decimal arithmetic rounded half to even, matching the known answers in sources/run.sh. | MET | sources/run.sh: PASS H9 through H12 and H17 through H21; app_server/main.py: Decimal arithmetic uses ROUND_HALF_EVEN; bin/test.sh: 47 passed |
| st-007 | behavioral | If a request has a malformed date or amount or lacks a required parameter, then the application shall respond 422; if it names an unknown currency, then it shall respond 404. | MET | .drydock-probe/assess.py: malformed amount and missing amount returned 422; unknown currency returned 404; sources/run.sh: PASS H13 through H16 and H21 |
| st-008 | technical | The application shall reach the database only through the shipped persistence library, selected by DATABASE_URL, with rates stored as text and never as floating point. | MET | services/ecb_loader.py: database_dsn prioritizes DATABASE_URL; app_server/main.py: persistence access uses open_database and db.rates.list; schema.sql: rate is declared TEXT NOT NULL; persistence/schema.py: rate fields are typed str |
| st-009 | technical | The application's bin/test.sh shall exit zero when run with network access denied. | MET | ["unshare", "-rn", "sh", "bin/test.sh"] exited 0; unshare -rn sh bin/test.sh exited 0; unshare output: 47 passed in 0.77s |
| st-010 | technical | The application's automated tests shall run fetch against a stubbed download, covering a successful load and a failed download that exits 1. | MET | tests/test_fetch_load_commands.py: successful fetch patches download_archive and loads data; tests/test_fetch_load_commands.py: failed download asserts exit code 1; bin/test.sh: 47 passed |

**Advisory warnings:**
- Build directory has uncommitted changes

**Material decisions:**

- Organize the service as separate application, CLI, and persistence packages — 

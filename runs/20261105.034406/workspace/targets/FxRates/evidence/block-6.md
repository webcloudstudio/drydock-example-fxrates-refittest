# Evidence: Block 6 · Service (block-6)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 10457
- execution id: 20261105.042945.948Z-e4afe573

## Stories built
- Pass the supplied FxRates grader against a fresh initialized store. (full-verification) [story]

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 752)
- implements: VERIFICATION.md (SP 407)
- context: run.sh (SP 2422)
- stack: common_compact.md (SP 1079)
- stack: fastapi_compact.md (SP 732)
- stack: sqlite_compact.md (SP 2451)
- stack: cli.md (SP 1755)

## Build directory changes
- data/app.db-shm
- data/app.db-wal

## Pre-build acceptance observation
- GREEN (prepassed): 5908df45-ac93-533e-a191-dbbd3a668745 (VERIFICATION.md)
  intent: The completed application passes every check in the supplied FxRates grader.
  return code: 0
  stdout:
    PASS A1: fxrates init
    PASS A2: fxrates load /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/sources/eurofxref-hist_2025-01.csv
    PASS A3: fxrates load /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/sources/eurofxref-hist_2025-01.csv
    PASS A4: fxrates load /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/sources/eurofxref-hist_bad.csv
    PASS A5: fxrates load /tmp/tmp.14RI1mc1Mp/no-such-file.csv
    PASS U1: fxrates 
    PASS U2: fxrates frobnicate
    PASS U3: fxrates load
    PASS U4: fxrates serve --port notaport
    PASS H1: GET /health
    PASS H2: GET /stats
    PASS H3: GET /currencies
    PASS H4: GET /rates/2025-01-17
    PASS H5: GET /rates/2025-01-18
    PASS H6: GET /rates/2024-12-31
    PASS H7: GET /rates/2025-13-01
    PASS H8: GET /rates/latest
    PASS H9: GET /convert?from=USD&to=GBP&amount=100&date=2025-01-17
    PASS H10: GET /convert?from=EUR&to=JPY&amount=250.25&date=2025-01-05
    PASS H11: GET /convert?from=GBP&to=EUR&amount=1000
    PASS H12: GET /convert?from=SEK&to=CNY&amount=12345.67&date=2025-01-20
    PASS H13: GET /convert?from=USD&to=XXX&amount=1
    PASS H14: GET /convert?from=USD&to=GBP
    PASS H15: GET /convert?from=USD&to=GBP&amount=abc
    PASS H16: GET /convert?from=USD&to=GBP&amount=10&date=2024-12-01
    PASS H17: GET /history/USD?start=2025-01-20&end=2025-01-24
    PASS H18: GET /history/CHF?start=2025-01-27
    PASS H19: GET /history/HRK
    PASS H20: GET /history/USD?start=2025-02-01
    PASS H21: GET /history/GBP?start=2025-01-31-x
    PASS L1: fxrates load /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/sources/eurofxref-hist_2025-02-03_04.csv
    PASS L2: GET /stats
    PASS L3: GET /rates/latest
    PASS L4: GET /rates/2025-02-01
    PASS L5: GET /history/AUD?start=2025-01-30
    FxRates: 35 passed, 0 failed (of 35)

## Post-build programmatic acceptance
- PASS: 5908df45-ac93-533e-a191-dbbd3a668745 (VERIFICATION.md)
  intent: The completed application passes every check in the supplied FxRates grader.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    PASS A1: fxrates init
    PASS A2: fxrates load /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/sources/eurofxref-hist_2025-01.csv
    PASS A3: fxrates load /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/sources/eurofxref-hist_2025-01.csv
    PASS A4: fxrates load /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/sources/eurofxref-hist_bad.csv
    PASS A5: fxrates load /tmp/tmp.syDYMyvVtX/no-such-file.csv
    PASS U1: fxrates 
    PASS U2: fxrates frobnicate
    PASS U3: fxrates load
    PASS U4: fxrates serve --port notaport
    PASS H1: GET /health
    PASS H2: GET /stats
    PASS H3: GET /currencies
    PASS H4: GET /rates/2025-01-17
    PASS H5: GET /rates/2025-01-18
    PASS H6: GET /rates/2024-12-31
    PASS H7: GET /rates/2025-13-01
    PASS H8: GET /rates/latest
    PASS H9: GET /convert?from=USD&to=GBP&amount=100&date=2025-01-17
    PASS H10: GET /convert?from=EUR&to=JPY&amount=250.25&date=2025-01-05
    PASS H11: GET /convert?from=GBP&to=EUR&amount=1000
    PASS H12: GET /convert?from=SEK&to=CNY&amount=12345.67&date=2025-01-20
    PASS H13: GET /convert?from=USD&to=XXX&amount=1
    PASS H14: GET /convert?from=USD&to=GBP
    PASS H15: GET /convert?from=USD&to=GBP&amount=abc
    PASS H16: GET /convert?from=USD&to=GBP&amount=10&date=2024-12-01
    PASS H17: GET /history/USD?start=2025-01-20&end=2025-01-24
    PASS H18: GET /history/CHF?start=2025-01-27
    PASS H19: GET /history/HRK
    PASS H20: GET /history/USD?start=2025-02-01
    PASS H21: GET /history/GBP?start=2025-01-31-x
    PASS L1: fxrates load /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/sources/eurofxref-hist_2025-02-03_04.csv
    PASS L2: GET /stats
    PASS L3: GET /rates/latest
    PASS L4: GET /rates/2025-02-01
    PASS L5: GET /history/AUD?start=2025-01-30
    FxRates: 35 passed, 0 failed (of 35)

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- None

SUMMARY:
The supplied grader passed against a fresh initialized store: 35 checks passed, 0 failed.

BLOCKERS:
- None

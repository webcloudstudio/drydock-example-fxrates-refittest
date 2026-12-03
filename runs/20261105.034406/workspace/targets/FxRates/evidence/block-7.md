# Evidence: Block 7 · Service (block-7)

- block type: block
- date: 2026-11-14
- resulting state: closed/verified
- story points (combined assembled cost): 10748
- execution id: 20261115.011924.503Z-e34e9a7a

## Stories built
- Read-only CSV validator (feature-ecb-load-command-refit-001) [story]
- Filter currencies by prefix (ticket-001-filter-currencies-by-prefix) [story]

## Acceptance tooling authorization
- FEATURE-API-Currencies.md#3e9da123-2d89-5b81-bc17-7a593843df30: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#3e9da123-2d89-5b81-bc17-7a593843df30: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#3e9da123-2d89-5b81-bc17-7a593843df30: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#a70daa55-007a-538d-b4b1-3477bf87d066: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#a70daa55-007a-538d-b4b1-3477bf87d066: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-Currencies.md#a70daa55-007a-538d-b4b1-3477bf87d066: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command_refit_001.md#8388e9a9-e6b3-54b4-821a-80d0619189e2: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command_refit_001.md#5d329c3e-8ab3-5075-92e8-652191b2808c: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command_refit_001.md#d1696129-c193-530b-8fe3-ebcc2f415765: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command_refit_001.md#f4321828-510a-5074-a428-ba35607a8aa3: python-package=pytest; scope=test; authorization=existing Target environment
- changes/TICKET-001-Uat-Currencies-Prefix.md#b51f53d3-64b7-552f-be95-34bd1bcd899e: python-package=fastapi; scope=test; authorization=existing Target environment
- changes/TICKET-001-Uat-Currencies-Prefix.md#b51f53d3-64b7-552f-be95-34bd1bcd899e: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command.md#7f32d4e4-52c3-5f60-8fc7-398c4e55b246: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command.md#848378e1-5f81-5dcc-9c2b-a268d8152c28: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command.md#bba898f7-2f95-54e6-bd73-859303c99400: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command.md#9f4efd98-3d85-56a5-b333-4a410145f105: python-package=pytest; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 757)
- implements: FEATURE-ECB-Load-Command_refit_001.md (SP 719)
- context: FEATURE-ECB-Load-Command.md (SP 714)
- context: ARCHITECTURE_compact.md (SP 177)
- context: DATABASE_compact.md (SP 198)
- stack: common_compact.md (SP 1079)
- stack: sqlite_compact.md (SP 2502)
- stack: cli.md (SP 1755)
- implements: changes/TICKET-001-Uat-Currencies-Prefix.md (SP 584)
- context: FEATURE-API-Currencies.md (SP 610)
- stack: fastapi_compact.md (SP 732)

## Build directory changes
- app_server/main.py
- cli/commands.py
- data/app.db-shm
- data/app.db-wal
- services/ecb_loader.py
- tests/test_refit_features.py

## Pre-build acceptance observation
- GREEN (prepassed): 3e9da123-2d89-5b81-bc17-7a593843df30 (FEATURE-API-Currencies.md)
  intent: The currencies route is reachable and returns the base currency alongside the sorted currencies represented in the store.
  return code: 0
- GREEN (prepassed): a70daa55-007a-538d-b4b1-3477bf87d066 (FEATURE-API-Currencies.md)
  intent: An empty rates store produces an empty currency list while retaining EUR as the base.
  return code: 0
- RED: 8388e9a9-e6b3-54b4-821a-80d0619189e2 (FEATURE-ECB-Load-Command_refit_001.md)
  intent: A valid ECB CSV validates with load's counts and exits 0.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "8388e9a9-e6b3-54b4-821a-80d0619189e2.py", line 9, in <module>
        assert code == 0
               ^^^^^^^^^
    AssertionError
- RED: 5d329c3e-8ab3-5075-92e8-652191b2808c (FEATURE-ECB-Load-Command_refit_001.md)
  intent: An invalid later row exits 3 with empty stdout and a diagnostic naming physical row 3.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "5d329c3e-8ab3-5075-92e8-652191b2808c.py", line 9, in <module>
        assert code == 3
               ^^^^^^^^^
    AssertionError
- RED: d1696129-c193-530b-8fe3-ebcc2f415765 (FEATURE-ECB-Load-Command_refit_001.md)
  intent: A missing input file exits 1 with empty stdout.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      code = 2
    --- drydock: end values ---
    Traceback (most recent call last):
      File "d1696129-c193-530b-8fe3-ebcc2f415765.py", line 7, in <module>
        assert code == 1
               ^^^^^^^^^
    AssertionError
- GREEN (prepassed): f4321828-510a-5074-a428-ba35607a8aa3 (FEATURE-ECB-Load-Command_refit_001.md)
  intent: validate without a file argument exits 2.
  return code: 0
- RED: b51f53d3-64b7-552f-be95-34bd1bcd899e (changes/TICKET-001-Uat-Currencies-Prefix.md)
  intent: The prefix query parameter filters the currency list; without it the list is unchanged.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      body = {'base': 'EUR', 'currencies': ['QQA', 'QQB', 'QXA']}
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b51f53d3-64b7-552f-be95-34bd1bcd899e.py", line 10, in <module>
        assert body["currencies"] == ["QQA", "QQB"]
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 7f32d4e4-52c3-5f60-8fc7-398c4e55b246 (FEATURE-ECB-Load-Command.md)
  intent: A valid staged ECB file loads successfully and the command reports the number of dates with rates and stored rates in its CSV output.
  return code: 0
- GREEN (prepassed): 848378e1-5f81-5dcc-9c2b-a268d8152c28 (FEATURE-ECB-Load-Command.md)
  intent: The load command rejects a missing file argument with the source-defined usage exit code.
  return code: 0
- GREEN (prepassed): bba898f7-2f95-54e6-bd73-859303c99400 (FEATURE-ECB-Load-Command.md)
  intent: The load command reports an unreadable file with the source-defined operational exit code.
  return code: 0
- GREEN (prepassed): 9f4efd98-3d85-56a5-b333-4a410145f105 (FEATURE-ECB-Load-Command.md)
  intent: A file with an invalid rate is rejected with the source-defined rejected-file exit code.
  return code: 0

## Post-build programmatic acceptance
- PASS: 3e9da123-2d89-5b81-bc17-7a593843df30 (FEATURE-API-Currencies.md)
  intent: The currencies route is reachable and returns the base currency alongside the sorted currencies represented in the store.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a70daa55-007a-538d-b4b1-3477bf87d066 (FEATURE-API-Currencies.md)
  intent: An empty rates store produces an empty currency list while retaining EUR as the base.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 8388e9a9-e6b3-54b4-821a-80d0619189e2 (FEATURE-ECB-Load-Command_refit_001.md)
  intent: A valid ECB CSV validates with load's counts and exits 0.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 5d329c3e-8ab3-5075-92e8-652191b2808c (FEATURE-ECB-Load-Command_refit_001.md)
  intent: An invalid later row exits 3 with empty stdout and a diagnostic naming physical row 3.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d1696129-c193-530b-8fe3-ebcc2f415765 (FEATURE-ECB-Load-Command_refit_001.md)
  intent: A missing input file exits 1 with empty stdout.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: f4321828-510a-5074-a428-ba35607a8aa3 (FEATURE-ECB-Load-Command_refit_001.md)
  intent: validate without a file argument exits 2.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: b51f53d3-64b7-552f-be95-34bd1bcd899e (changes/TICKET-001-Uat-Currencies-Prefix.md)
  intent: The prefix query parameter filters the currency list; without it the list is unchanged.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 7f32d4e4-52c3-5f60-8fc7-398c4e55b246 (FEATURE-ECB-Load-Command.md)
  intent: A valid staged ECB file loads successfully and the command reports the number of dates with rates and stored rates in its CSV output.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 848378e1-5f81-5dcc-9c2b-a268d8152c28 (FEATURE-ECB-Load-Command.md)
  intent: The load command rejects a missing file argument with the source-defined usage exit code.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: bba898f7-2f95-54e6-bd73-859303c99400 (FEATURE-ECB-Load-Command.md)
  intent: The load command reports an unreadable file with the source-defined operational exit code.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 9f4efd98-3d85-56a5-b333-4a410145f105 (FEATURE-ECB-Load-Command.md)
  intent: A file with an invalid rate is rejected with the source-defined rejected-file exit code.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
Implemented both requested stories.

Tests passed:
- `sh bin/test.sh` — 47 passed
- `sh sources/run.sh` — 35 passed

FILES CHANGED:
- `services/ecb_loader.py`
- `cli/commands.py`
- `app_server/main.py`
- `tests/test_refit_features.py`

SUMMARY:
Added read-only `validate` command and optional `/currencies?prefix=` filtering with regression coverage.

BLOCKERS:
- None

Restart required — Python server changes are included.

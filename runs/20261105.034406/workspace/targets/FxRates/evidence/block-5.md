# Evidence: Block 5 · Service (block-5)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 3747
- execution id: 20261105.042342.315Z-e26ae87d

## Stories built
- Provide an offline pytest suite and POSIX test runner. (automated-tests) [story]

## Acceptance tooling authorization
- FEATURE-Test-Suite.md#abe60271-cc2b-50c6-bcd3-51e07fde9de3: executable=sh; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 752)
- implements: FEATURE-Test-Suite.md (SP 637)
- context: ARCHITECTURE_compact.md (SP 177)
- context: DATABASE_compact.md (SP 198)
- stack: common_compact.md (SP 1079)

## Build directory changes
- bin/test.sh
- conftest.py
- data/app.db
- data/app.db-shm
- data/app.db-wal
- tests/test_api_contract.py
- tests/test_init_command.py
- tests/test_loader_validation.py
- tests/test_service_block.py

## Pre-build acceptance observation
- RED: abe60271-cc2b-50c6-bcd3-51e07fde9de3 (FEATURE-Test-Suite.md)
  intent: The project's POSIX test runner executes the pytest suite and returns success when the suite passes.
  return code: 1
  stdout:
    sh: 0: cannot open bin/test.sh: No such file
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['sh', 'bin/test.sh'], returncode=2, stdout='', stderr='sh: 0: cannot open bin/test.sh: No such file\n')
    --- drydock: end values ---
    Traceback (most recent call last):
      File "abe60271-cc2b-50c6-bcd3-51e07fde9de3.py", line 6, in <module>
        assert result.returncode == 0
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: abe60271-cc2b-50c6-bcd3-51e07fde9de3 (FEATURE-Test-Suite.md)
  intent: The project's POSIX test runner executes the pytest suite and returns success when the suite passes.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
  stdout:
    ..........................................                               [100%]
    42 passed in 10.09s

## Repair attempts
- attempt 0 (initial build): failed; 0/1 checks; 43/45 cases model=gpt-6-luna; execution 20261105.041920.951Z-01f9815e; reason: programmatic acceptance failed: abe60271-cc2b-50c6-bcd3-51e07fde9de3
- attempt 1 (repair 1): built; 1/1 checks model=gpt-6-luna; execution 20261105.042342.315Z-e26ae87d

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- bin/test.sh
- conftest.py
- tests/test_api_contract.py
- tests/test_init_command.py
- tests/test_loader_validation.py
- tests/test_service_block.py

SUMMARY:
Updated the API tests to account for preloaded ECB currencies and use the seeded conversion date. Added the POSIX test runner and offline coverage for API contracts, initialization, and loader validation. `sh bin/test.sh` passed: 42 tests.

BLOCKERS:
- None

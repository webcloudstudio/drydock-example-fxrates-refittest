# Evidence: Block 4 · Service (block-4)

- block type: block
- date: 2026-11-04
- resulting state: closed/verified
- story points (combined assembled cost): 8751
- execution id: 20261105.041500.277Z-40579edc

## Stories built
- Fetch, extract, and load ECB history with download failures reported. (fetch-command) [story]
- Expose validated ECB file loading through the CLI. (load-command) [story]

## Acceptance tooling authorization
- FEATURE-ECB-Fetch.md#f6749703-49a1-5aea-a9f3-713ff834472b: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Fetch.md#49953f0a-51ae-5d19-afb9-7ee2e86f5c44: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command.md#7f32d4e4-52c3-5f60-8fc7-398c4e55b246: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command.md#848378e1-5f81-5dcc-9c2b-a268d8152c28: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command.md#bba898f7-2f95-54e6-bd73-859303c99400: python-package=pytest; scope=test; authorization=existing Target environment
- FEATURE-ECB-Load-Command.md#9f4efd98-3d85-56a5-b333-4a410145f105: python-package=pytest; scope=test; authorization=existing Target environment

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 752)
- implements: FEATURE-ECB-Fetch.md (SP 689)
- context: ARCHITECTURE_compact.md (SP 177)
- context: DATABASE_compact.md (SP 198)
- stack: common_compact.md (SP 1079)
- stack: sqlite_compact.md (SP 2451)
- stack: cli.md (SP 1755)
- implements: FEATURE-ECB-Load-Command.md (SP 714)

## Build directory changes
- cli/commands.py
- cli/parser.py
- data/app.db-shm
- data/app.db-wal
- services/ecb_fetch.py
- tests/test_fetch_load_commands.py

## Pre-build acceptance observation
- RED: f6749703-49a1-5aea-a9f3-713ff834472b (FEATURE-ECB-Fetch.md)
  intent: Fetch extracts the expected CSV member from a stubbed ZIP download and loads its rates.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      p = 'ecb_fetch'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "f6749703-49a1-5aea-a9f3-713ff834472b.py", line 13, in <module>
        with patch("services.ecb_fetch.download_archive", return_value=payload):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/barlo/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/unittest/mock.py", line 1451, in __enter__
        self.target = self.getter()
                      ^^^^^^^^^^^^^
      File "/home/barlo/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pkgutil.py", line 528, in resolve_name
        result = getattr(result, p)
                 ^^^^^^^^^^^^^^^^^^
    AttributeError: module 'services' has no attribute 'ecb_fetch'
- RED: 49953f0a-51ae-5d19-afb9-7ee2e86f5c44 (FEATURE-ECB-Fetch.md)
  intent: A failing stubbed download returns the operational failure exit code without writing rate data.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      p = 'ecb_fetch'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "49953f0a-51ae-5d19-afb9-7ee2e86f5c44.py", line 4, in <module>
        with patch("services.ecb_fetch.download_archive", side_effect=OSError("offline")):
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/barlo/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/unittest/mock.py", line 1451, in __enter__
        self.target = self.getter()
                      ^^^^^^^^^^^^^
      File "/home/barlo/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/pkgutil.py", line 528, in resolve_name
        result = getattr(result, p)
                 ^^^^^^^^^^^^^^^^^^
    AttributeError: module 'services' has no attribute 'ecb_fetch'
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
- PASS: f6749703-49a1-5aea-a9f3-713ff834472b (FEATURE-ECB-Fetch.md)
  intent: Fetch extracts the expected CSV member from a stubbed ZIP download and loads its rates.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 49953f0a-51ae-5d19-afb9-7ee2e86f5c44 (FEATURE-ECB-Fetch.md)
  intent: A failing stubbed download returns the operational failure exit code without writing rate data.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 7f32d4e4-52c3-5f60-8fc7-398c4e55b246 (FEATURE-ECB-Load-Command.md)
  intent: A valid staged ECB file loads successfully and the command reports the number of dates with rates and stored rates in its CSV output.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 848378e1-5f81-5dcc-9c2b-a268d8152c28 (FEATURE-ECB-Load-Command.md)
  intent: The load command rejects a missing file argument with the source-defined usage exit code.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: bba898f7-2f95-54e6-bd73-859303c99400 (FEATURE-ECB-Load-Command.md)
  intent: The load command reports an unreadable file with the source-defined operational exit code.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 9f4efd98-3d85-56a5-b333-4a410145f105 (FEATURE-ECB-Load-Command.md)
  intent: A file with an invalid rate is rejected with the source-defined rejected-file exit code.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/FxRates/.git/drydock-candidates/951d9b17-aadd-442a-9ed4-20803b6bad14/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- `cli/commands.py`
- `cli/parser.py`
- `services/ecb_fetch.py`
- `tests/test_fetch_load_commands.py`

SUMMARY:
Added `fxrates fetch` to download the ECB archive, extract its CSV, and use the existing loader. Added load argument-count handling and tests for successful loads, invalid inputs, download failures, and missing archive members. `pytest -q` passed: 24 tests. Restart required — run the start script or equivalent.

BLOCKERS:
- None.

# Evidence: Block 3 · Service (block-3)

- block type: block
- date: 2026-11-14
- resulting state: closed/verified
- story points (combined assembled cost): 7724
- execution id: 20261115.011815.459Z-d740b353

## Stories built
- Return bounded currency history and exact summary statistics. (api-history) [story]

## Acceptance tooling authorization
- FEATURE-API-History.md#f8f78590-20e1-5eff-9af5-be7950bc494b: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#f8f78590-20e1-5eff-9af5-be7950bc494b: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#34b66b3a-4b9a-5288-8e7d-50bb446b3b9c: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#34b66b3a-4b9a-5288-8e7d-50bb446b3b9c: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#35f32569-dd92-5888-b737-0c4fecf5e524: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#35f32569-dd92-5888-b737-0c4fecf5e524: python-package=httpx2; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#c874874c-c77f-5efe-81d8-ac351ff500f6: python-package=fastapi; scope=test; authorization=existing Target environment
- FEATURE-API-History.md#c874874c-c77f-5efe-81d8-ac351ff500f6: python-package=httpx2; scope=test; authorization=existing Target environment

## Stories already verified
- Validate complete ECB CSV files and atomically replace stored rates. (ecb-loader)
- List currencies represented by stored rates. (api-currencies)
- Serve health and database statistics routes. (api-foundation)
- Return rates for an effective publication date or the latest publication. (api-rates)
- Convert amounts between currencies with exact decimal arithmetic. (api-convert)
- Initialize the selected database through the persistence initializer. (init-command)

## Stacked context
- stack: python_compact.md (SP 812)
- compass: COMPASS.md (SP 757)
- implements: FEATURE-API-History.md (SP 1397)
- context: ARCHITECTURE_compact.md (SP 177)
- context: DATABASE_compact.md (SP 198)
- stack: common_compact.md (SP 1079)
- stack: fastapi_compact.md (SP 732)
- stack: sqlite_compact.md (SP 2502)

## Build directory changes
- .drydock-tests/.gitignore
- app_server/main.py
- tests/test_api_contract.py

## Pre-build acceptance observation
- GREEN (prepassed): f8f78590-20e1-5eff-9af5-be7950bc494b (FEATURE-API-History.md)
  intent: The history endpoint returns points within inclusive bounds, in ascending date order, with summaries derived from the stored rate values.
  return code: 0
- GREEN (prepassed): 34b66b3a-4b9a-5288-8e7d-50bb446b3b9c (FEATURE-API-History.md)
  intent: A known currency with history outside the requested bounds returns the specified empty-range shape rather than 404.
  return code: 0
- GREEN (prepassed): 35f32569-dd92-5888-b737-0c4fecf5e524 (FEATURE-API-History.md)
  intent: Malformed date bounds receive 422, while a currency with no stored history receives 404.
  return code: 0
- RED: c874874c-c77f-5efe-81d8-ac351ff500f6 (FEATURE-API-History.md)
  intent: Unbounded currency history returns the newest 100 points when more are available.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      body = {'currency': 'QZX', 'base': 'EUR', 'count': 201, 'min': '2', 'max': '2', 'mean': '2.000000', 'points': [{'date': '2098-01-01', 'rate': '2'}, {'date': '2098-01-02', 'rate': '2'}, {'date': '2098-01-03', 'rate': '2'}, {'date': '2098-01-04', 'rate': '2'}, {'date': '2098-01-05', 'rate': '2'}, {'date': '2098-01-06', 'rate': '2'}, {'date': '2098-01-07', 'rate': '2'}, {'date': '2098-01-08', 'rate': '2'}, … (+7141 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c874874c-c77f-5efe-81d8-ac351ff500f6.py", line 12, in <module>
        assert body["count"] == 100
               ^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: f8f78590-20e1-5eff-9af5-be7950bc494b (FEATURE-API-History.md)
  intent: The history endpoint returns points within inclusive bounds, in ascending date order, with summaries derived from the stored rate values.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 34b66b3a-4b9a-5288-8e7d-50bb446b3b9c (FEATURE-API-History.md)
  intent: A known currency with history outside the requested bounds returns the specified empty-range shape rather than 404.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 35f32569-dd92-5888-b737-0c4fecf5e524 (FEATURE-API-History.md)
  intent: Malformed date bounds receive 422, while a currency with no stored history receives 404.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c874874c-c77f-5efe-81d8-ac351ff500f6 (FEATURE-API-History.md)
  intent: Unbounded currency history returns the newest 100 points when more are available.
  target interpreter: /home/barlo/projects/drydock/uat/FxRates_RefitTest/runs/20261105.034406/build/.drydock-candidates/add4d0fb-b23d-4a1c-a75e-ef857904a3a2/3f6e31b8-f9d3-495c-a845-eba422e82790/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- app_server/main.py
- tests/test_api_contract.py

SUMMARY:
Implemented newest-100 default history behavior while preserving bounded queries and exact Decimal statistics. Added regression coverage.

Checks passed: 43 pytest tests; `sources/run.sh` 35/35.

BLOCKERS:
- None

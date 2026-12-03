---
drydock_blueprint_id: 0eb18ef8-52e5-43f4-8b2e-d5d21e203d7f
drydock_core_id: 0eb18ef8-52e5-43f4-8b2e-d5d21e203d7f
---
# FEATURE: Supplied Grader Verification

| Field       | Value |
|-------------|-------|
| Version     | 20261105 V1 |
| Description | Runs the supplied FxRates grader as the terminal full-suite acceptance gate. |
| Depends On  | FEATURE-Test-Suite.md |
| Provides    | supplied grader verification |
| Consumes    | fxrates init, fxrates load, fxrates serve, GET /health, GET /stats, GET /currencies, GET /rates/{date}, GET /rates/latest, GET /convert, GET /history/{code} |

## Purpose

Run the supplied `sources/run.sh` unfiltered from the completed application root. Its exit status is the full verification verdict. The staged grader and data files remain unchanged.

## Verification

The grader initializes its own fresh database through `fxrates init`, loads the staged ECB files, starts the service, and checks command outputs and HTTP responses. It uses no network beyond localhost. Do not alter or substitute the grader or its input assets.

## Programmatic Acceptance

=== AC supplied-grader ===
Intent: The completed application passes every check in the supplied FxRates grader.
Suite: full

import subprocess

result = subprocess.run(["sh", "sources/run.sh"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
assert result.returncode == 0
=== END AC supplied-grader ===

## User Acceptance

- None.

## Guardrails

- Do not modify, rewrite, regenerate, or substitute any file under `sources/`.
- The grader is run unfiltered and its exit status is the sole verdict.

---
drydock_blueprint_id: 4caff0b8-a7b0-422c-a42c-5821ee59c2d5
drydock_core_id: 4caff0b8-a7b0-422c-a42c-5821ee59c2d5
---
# FEATURE: CLI Foundation

| Field       | Value |
|-------------|-------|
| Version     | 20261105 V1 |
| Description | Establishes the root executable and in-process CLI entry points for FxRates. |
| Depends On  | ARCHITECTURE.md |
| Provides    | fxrates executable, cli.main, cli.testing.cli_runner |
| Consumes    | — |

## Purpose

Provide the executable and Python interfaces that later command stories use to deliver `init`, `load`, `fetch`, and `serve`. This story establishes those entry points without implementing command behavior.

## Interface

- `./fxrates <command>` is executable from the application root.
- `cli.main(argv: list[str] | None = None) -> int` is the command dispatcher.
- `cli.testing.cli_runner(*args: str) -> tuple[int, str, str]` invokes `main` in process and returns exit code, stdout, and stderr.
- Individual command stories own their commands and responses.

## Programmatic Acceptance

=== AC cli-entrypoints ===
Intent: The root executable exists and the CLI main and in-process runner expose their declared interfaces.
Requires: python-package=pytest; scope=test

import os
from cli import main
from cli.testing import cli_runner

assert callable(main)
assert callable(cli_runner)
assert os.path.isfile("fxrates")
assert os.access("fxrates", os.X_OK)
=== END AC cli-entrypoints ===

=== AC cli-runner-tuple ===
Intent: The in-process runner returns an exit code and captured output streams for a command invocation.
Requires: python-package=pytest; scope=test

from cli.testing import cli_runner

result = cli_runner("--help")
assert isinstance(result, tuple)
assert len(result) == 3
assert isinstance(result[0], int)
assert isinstance(result[1], str)
assert isinstance(result[2], str)
=== END AC cli-runner-tuple ===

## User Acceptance

- None.

## Guardrails

- Keep command-specific behavior in the stories that implement each command.
- The executable delegates to the declared `cli.main` entry point.
- Diagnostics are written to standard error.

#!/bin/sh
# CommandCenter Operation
# Name: Run offline pytest suite
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$ROOT"
if [ -x "$ROOT/.venv/bin/python" ]; then
    exec "$ROOT/.venv/bin/python" -m pytest -q "$@"
fi
exec python3 -m pytest -q "$@"

---
drydock_blueprint_id: 41c17409-8257-4a84-841c-65520d1b9cdd
drydock_core_id: 77903acf-e43a-4627-a14b-2f312530ced1
drydock_request_id: 6f1d2c1e-3b0a-4c55-9a51-0c6f3d8e7a02
---
# REFIT: FEATURE-ECB-Load-Command 001 — Read-only CSV validator

| Field | Value |
|-------|-------|
| Blueprint | FEATURE-ECB-Load-Command.md |
| Parent | FEATURE-ECB-Load-Command.md |

This ticket amends `FEATURE-ECB-Load-Command.md`.

Add `./fxrates validate <csv>` to the existing command line. It reuses the complete
ECB CSV validation rules of load without invoking the writing loader, checks every row before
reporting success, and never opens, initializes, creates or changes the configured database,
including on failure. Existing load/init/serve commands and HTTP endpoints keep their behavior.

Valid input exits 0 with exactly `dates,rates\n<dates>,<rates>\n`, counting dates with at least
one rate and non-N/A rates as load does. Invalid CSV exits 3 with empty stdout and a stderr
diagnostic naming the offending one-based physical CSV row. A missing file exits 1 with empty
stdout. A missing argument exits 2. Bad dates, zero/negative rates and short rows are invalid.

=== AC validate-valid ===
Intent: A valid ECB CSV validates with load's counts and exits 0.
Requires: python-package=pytest; scope=test

import tempfile
from pathlib import Path
from cli.testing import cli_runner

with tempfile.TemporaryDirectory() as d:
    path = Path(d) / "ok.csv"
    path.write_text("Date,USD,JPY\n2025-01-02,2,150\n2025-01-03,4,160\n2025-01-06,6,180\n")
    code, out, err = cli_runner("validate", str(path))
    assert code == 0
    assert out == "dates,rates\n3,6\n"
=== END AC validate-valid ===

=== AC validate-later-row ===
Intent: An invalid later row exits 3 with empty stdout and a diagnostic naming physical row 3.
Requires: python-package=pytest; scope=test

import tempfile
from pathlib import Path
from cli.testing import cli_runner

with tempfile.TemporaryDirectory() as d:
    path = Path(d) / "bad.csv"
    path.write_text("Date,USD,JPY\n2025-01-02,2,150\n2025-01-03,0,160\n")
    code, out, err = cli_runner("validate", str(path))
    assert code == 3
    assert out == ""
    assert "3" in err
=== END AC validate-later-row ===

=== AC validate-missing ===
Intent: A missing input file exits 1 with empty stdout.
Requires: python-package=pytest; scope=test

import tempfile
from pathlib import Path
from cli.testing import cli_runner

with tempfile.TemporaryDirectory() as d:
    code, out, err = cli_runner("validate", str(Path(d) / "missing.csv"))
    assert code == 1
    assert out == ""
=== END AC validate-missing ===

=== AC validate-usage ===
Intent: validate without a file argument exits 2.
Requires: python-package=pytest; scope=test

from cli.testing import cli_runner

code, out, err = cli_runner("validate")
assert code == 2
=== END AC validate-usage ===

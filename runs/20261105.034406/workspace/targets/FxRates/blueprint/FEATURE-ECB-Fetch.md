---
drydock_blueprint_id: 3ac2d9e4-01ef-45ac-9a2a-3f9e70b16732
drydock_core_id: 3ac2d9e4-01ef-45ac-9a2a-3f9e70b16732
---
# FEATURE: ECB Fetch

| Field       | Value |
|-------------|-------|
| Version     | 20261105 V1 |
| Description | Downloads, extracts, validates, and loads the ECB history archive. |
| Depends On  | ARCHITECTURE.md, FEATURE-CLI-Foundation.md, FEATURE-ECB-Loader.md |
| Provides    | fxrates fetch |
| Consumes    | cli.main, load_ecb_file |

## Purpose

`fxrates fetch` downloads the ECB history ZIP, extracts `eurofxref-hist.csv`, and passes that file through the same complete validation and atomic loading behavior as `fxrates load`.

## Behavior

- Download `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip`.
- Extract the `eurofxref-hist.csv` member and load it using `load_ecb_file`.
- On success, report the same two-line CSV summary as `fxrates load`.
- A download failure returns exit code 1, writes no standard output, and writes one diagnostic line to standard error.
- Tests replace the downloader with a stub; tests never require a network connection.

## Programmatic Acceptance

=== AC fetch-success-with-stub ===
Intent: Fetch extracts the expected CSV member from a stubbed ZIP download and loads its rates.
Requires: python-package=pytest; scope=test

import io
import zipfile
from unittest.mock import patch
from cli.testing import cli_runner
from persistence.testing import db_session

csv_bytes = b"Date,ZZZ,\n2099-01-02,0.943,\n"
archive = io.BytesIO()
with zipfile.ZipFile(archive, "w") as zipped:
    zipped.writestr("eurofxref-hist.csv", csv_bytes)
payload = archive.getvalue()

with patch("services.ecb_fetch.download_archive", return_value=payload):
    code, out, err = cli_runner("fetch")
assert code == 0
with db_session() as db:
    row = db.rates.get(date="2099-01-02", currency="ZZZ")
assert row is not None
assert row.rate == "0.943"
=== END AC fetch-success-with-stub ===

=== AC fetch-download-failure ===
Intent: A failing stubbed download returns the operational failure exit code without writing rate data.
Requires: python-package=pytest; scope=test

from unittest.mock import patch
from cli.testing import cli_runner

with patch("services.ecb_fetch.download_archive", side_effect=OSError("offline")):
    code, out, err = cli_runner("fetch")
assert code == 1
assert out == ""
=== END AC fetch-download-failure ===

## User Acceptance

- None.

## Guardrails

- Use the same loader validation and atomicity rules as the file-loading command.
- Do not access the network in automated tests; replace the download with a stub.
- Extract the named CSV member without modifying staged source assets.
- Report operational failures through exit code 1 and standard-error diagnostics.

"""CLI behavior for loading local ECB files and fetching the ECB archive."""

import csv
import io
import zipfile
from unittest.mock import patch

from cli.testing import cli_runner
from persistence.testing import committed_session


def _archive(csv_bytes: bytes) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as zipped:
        zipped.writestr("eurofxref-hist.csv", csv_bytes)
    return buffer.getvalue()


def test_load_command_prints_date_and_rate_counts():
    code, out, err = cli_runner("load", "sources/eurofxref-hist_2025-01.csv")
    rows = list(csv.reader(io.StringIO(out)))
    assert code == 0
    assert rows[0] == ["dates", "rates"]
    assert len(rows[1]) == 2
    assert err == ""


def test_load_command_rejects_missing_and_extra_arguments():
    assert cli_runner("load")[0] == 2
    assert cli_runner("load", "one.csv", "two.csv")[0] == 2


def test_load_command_reports_unreadable_and_invalid_files():
    assert cli_runner("load", "sources/no-such-file.csv")[0] == 1
    assert cli_runner("load", "sources/eurofxref-hist_bad.csv")[0] == 3


def test_fetch_command_extracts_and_loads_stubbed_archive():
    payload = _archive(b"Date,ZZZ,\n2099-01-02,0.943,\n")
    with patch("services.ecb_fetch.download_archive", return_value=payload):
        code, out, err = cli_runner("fetch")
    rows = list(csv.reader(io.StringIO(out)))
    assert code == 0
    assert rows == [["dates", "rates"], ["1", "1"]]
    assert err == ""
    with committed_session() as db:
        row = db.rates.get(date="2099-01-02", currency="ZZZ")
    assert row is not None and row.rate == "0.943"


def test_fetch_download_failure_returns_operational_error():
    with patch("services.ecb_fetch.download_archive", side_effect=OSError("offline")):
        code, out, err = cli_runner("fetch")
    assert code == 1
    assert out == ""
    assert err.count("\n") == 1


def test_fetch_rejects_archive_without_expected_csv_member():
    payload = _archive(b"Date,ZZZ,\n2099-01-02,0.943,\n").replace(
        b"eurofxref-hist.csv", b"other.csv"
    )
    with patch("services.ecb_fetch.download_archive", return_value=payload):
        code, out, err = cli_runner("fetch")
    assert code == 1
    assert out == ""
    assert err.count("\n") == 1

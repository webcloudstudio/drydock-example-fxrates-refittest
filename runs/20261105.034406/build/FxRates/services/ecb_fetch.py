"""Download and load the ECB history archive."""

from __future__ import annotations

import io
import urllib.request
import zipfile

from services.ecb_loader import load_ecb_file

ECB_ARCHIVE_URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip"


def download_archive() -> bytes:
    """Return the ECB history ZIP payload."""
    with urllib.request.urlopen(ECB_ARCHIVE_URL, timeout=30) as response:
        return response.read()


def load_ecb_archive(payload: bytes) -> tuple[int, int]:
    """Extract the expected CSV member and pass it through the shared loader."""
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        csv_bytes = archive.read("eurofxref-hist.csv")
    # Keep extraction ephemeral; the loader remains the sole validation and write path.
    import tempfile
    from pathlib import Path

    temp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(prefix="fxrates-", suffix=".csv", delete=False) as stream:
            temp_path = Path(stream.name)
            stream.write(csv_bytes)
        return load_ecb_file(temp_path)
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)

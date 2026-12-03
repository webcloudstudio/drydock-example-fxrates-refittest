"""Complete-file validation and storage behavior for ECB CSV input."""

import pytest

from persistence.testing import committed_session
from services.ecb_loader import load_ecb_file


@pytest.mark.parametrize("content", [
    "",
    "Date\n2099-01-01\n",
    "Date,not-a-code\n2099-01-01,1\n",
    "Date,ZZZ,ZZZ\n2099-01-01,1,2\n",
    "Day,ZZZ\n2099-01-01,1\n",
    "Date,ZZZ\n2099-02-30,1\n",
    "Date,ZZZ\n2099-01-01,1\n2099-01-01,2\n",
    "Date,ZZZ\n2099-01-01\n",
    "Date,ZZZ\n2099-01-01,1x\n",
    "Date,ZZZ\n2099-01-01,-1\n",
    "Date,ZZZ\n2099-01-01,0\n",
])
def test_invalid_csv_is_rejected_without_partial_writes(tmp_path, content):
    path = tmp_path / "invalid.csv"
    path.write_text(content, encoding="utf-8")
    with pytest.raises(ValueError):
        load_ecb_file(path)
    with committed_session() as db:
        assert db.rates.get(date="2099-01-01", currency="ZZZ") is None


def test_na_values_do_not_create_rows_and_blank_trailing_column_is_accepted(tmp_path):
    path = tmp_path / "na.csv"
    path.write_text("Date,ZZZ,YYY,\n2099-01-05,N/A,1.2500,\n", encoding="utf-8")
    assert load_ecb_file(path) == (1, 1)
    with committed_session() as db:
        assert db.rates.get(date="2099-01-05", currency="ZZZ") is None
        assert db.rates.get(date="2099-01-05", currency="YYY").rate == "1.2500"

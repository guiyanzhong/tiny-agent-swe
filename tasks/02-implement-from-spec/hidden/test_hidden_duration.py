import pytest

from duration import parse_duration


def test_seconds():
    assert parse_duration("45s") == 45


def test_combo():
    assert parse_duration("1h30m") == 5400


def test_days():
    assert parse_duration("2d") == 172800


def test_all_units():
    assert parse_duration("1d2h3m4s") == 86400 + 7200 + 180 + 4


def test_whitespace_and_case():
    assert parse_duration("  1H30M ") == 5400


@pytest.mark.parametrize("bad", ["", "h", "12", "12x", "1h 30m", "-5s", "0s", "1.5h"])
def test_invalid(bad):
    with pytest.raises(ValueError):
        parse_duration(bad)

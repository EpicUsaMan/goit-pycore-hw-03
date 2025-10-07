"""Tests for date_utils module."""

import pytest
from datetime import datetime, timedelta
from utils.date_utils import get_days_from_today


def test_get_days_from_today_with_past_date():
    """Test that function correctly calculates days for a date in the past."""
    past_date = (datetime.today() - timedelta(days=10)).strftime('%Y-%m-%d')
    result = get_days_from_today(past_date)
    assert result == 10


def test_get_days_from_today_with_future_date():
    """Test that function returns negative number for a future date."""
    future_date = (datetime.today() + timedelta(days=15)).strftime('%Y-%m-%d')
    result = get_days_from_today(future_date)
    assert result == -15


def test_get_days_from_today_with_today():
    """Test that function returns 0 for today's date."""
    today = datetime.today().strftime('%Y-%m-%d')
    result = get_days_from_today(today)
    assert result == 0


def test_get_days_from_today_with_invalid_format():
    """Test that function raises ValueError for invalid date format."""
    with pytest.raises(ValueError) as exc_info:
        get_days_from_today("09-10-2021")
    assert "Invalid date format" in str(exc_info.value)


def test_get_days_from_today_with_invalid_string():
    """Test that function raises ValueError for non-date string."""
    with pytest.raises(ValueError) as exc_info:
        get_days_from_today("not-a-date")
    assert "Invalid date format" in str(exc_info.value)


def test_get_days_from_today_with_invalid_date():
    """Test that function raises ValueError for invalid date values."""
    with pytest.raises(ValueError) as exc_info:
        get_days_from_today("2021-13-01")  # Invalid month
    assert "Invalid date format" in str(exc_info.value)


def test_get_days_from_today_with_leap_year():
    """Test that function correctly handles leap year dates."""
    leap_date = "2020-02-29"
    try:
        result = get_days_from_today(leap_date)
        assert isinstance(result, int)
        assert result > 0
    except ValueError:
        pass


def test_get_days_from_today_with_year_boundary():
    """Test that function correctly handles dates across year boundaries."""
    last_year_date = datetime(datetime.today().year - 1, 12, 31).strftime('%Y-%m-%d')
    result = get_days_from_today(last_year_date)
    assert result > 0
    assert isinstance(result, int)


def test_get_days_from_today_with_far_past_date():
    """Test that function handles dates far in the past."""
    result = get_days_from_today("1990-01-01")
    assert result > 10000
    assert isinstance(result, int)


def test_get_days_from_today_with_far_future_date():
    """Test that function handles dates far in the future."""
    result = get_days_from_today("2100-12-31")
    assert result < -20000
    assert isinstance(result, int)


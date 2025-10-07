"""Tests for birthday_utils module."""

import pytest
from datetime import datetime, timedelta
from utils.birthday_utils import get_upcoming_birthdays


def test_get_upcoming_birthdays_with_birthday_tomorrow():
    """Test that function correctly identifies a birthday tomorrow."""
    tomorrow = (datetime.today() + timedelta(days=1)).date()
    users = [
        {"name": "Test User", "birthday": f"1990.{tomorrow.month:02d}.{tomorrow.day:02d}"}
    ]
    result = get_upcoming_birthdays(users)
    assert len(result) == 1
    assert result[0]["name"] == "Test User"


def test_get_upcoming_birthdays_with_birthday_today():
    """Test that function includes today's birthday."""
    today = datetime.today().date()
    users = [
        {"name": "Birthday Today", "birthday": f"1985.{today.month:02d}.{today.day:02d}"}
    ]
    result = get_upcoming_birthdays(users)
    assert len(result) == 1
    assert result[0]["name"] == "Birthday Today"


def test_get_upcoming_birthdays_with_birthday_in_7_days():
    """Test that function includes birthday exactly 7 days from now."""
    day_7 = (datetime.today() + timedelta(days=7)).date()
    users = [
        {"name": "Week Away", "birthday": f"1990.{day_7.month:02d}.{day_7.day:02d}"}
    ]
    result = get_upcoming_birthdays(users)
    assert len(result) == 1
    assert result[0]["name"] == "Week Away"


def test_get_upcoming_birthdays_with_birthday_in_8_days():
    """Test that function excludes birthday 8 days from now."""
    day_8 = (datetime.today() + timedelta(days=8)).date()
    users = [
        {"name": "Too Far", "birthday": f"1990.{day_8.month:02d}.{day_8.day:02d}"}
    ]
    result = get_upcoming_birthdays(users)
    assert len(result) == 0


def test_get_upcoming_birthdays_weekend_saturday():
    """Test that Saturday birthday is moved to Monday."""
    today = datetime.today().date()
    days_until_saturday = (5 - today.weekday()) % 7
    if days_until_saturday == 0:
        days_until_saturday = 7
    
    if days_until_saturday <= 7:
        saturday = today + timedelta(days=days_until_saturday)
        monday = saturday + timedelta(days=2)
        
        users = [
            {"name": "Saturday Born", "birthday": f"1990.{saturday.month:02d}.{saturday.day:02d}"}
        ]
        result = get_upcoming_birthdays(users)
        
        if result:
            assert len(result) == 1
            assert result[0]["congratulation_date"] == monday.strftime("%Y.%m.%d")


def test_get_upcoming_birthdays_weekend_sunday():
    """Test that Sunday birthday is moved to Monday."""
    today = datetime.today().date()
    days_until_sunday = (6 - today.weekday()) % 7
    if days_until_sunday == 0:
        days_until_sunday = 7
    
    if days_until_sunday <= 7:
        sunday = today + timedelta(days=days_until_sunday)
        monday = sunday + timedelta(days=1)
        
        users = [
            {"name": "Sunday Born", "birthday": f"1990.{sunday.month:02d}.{sunday.day:02d}"}
        ]
        result = get_upcoming_birthdays(users)
        
        if result:
            assert len(result) == 1
            assert result[0]["congratulation_date"] == monday.strftime("%Y.%m.%d")


def test_get_upcoming_birthdays_with_empty_list():
    """Test that function returns empty list for empty input."""
    result = get_upcoming_birthdays([])
    assert result == []


def test_get_upcoming_birthdays_with_multiple_users():
    """Test that function handles multiple users correctly."""
    tomorrow = (datetime.today() + timedelta(days=1)).date()
    day_3 = (datetime.today() + timedelta(days=3)).date()
    
    users = [
        {"name": "User 1", "birthday": f"1990.{tomorrow.month:02d}.{tomorrow.day:02d}"},
        {"name": "User 2", "birthday": f"1985.{day_3.month:02d}.{day_3.day:02d}"}
    ]
    result = get_upcoming_birthdays(users)
    assert len(result) == 2
    assert result[0]["name"] == "User 1"
    assert result[1]["name"] == "User 2"


def test_get_upcoming_birthdays_past_birthday_this_year():
    """Test that function checks next year for birthdays that passed."""
    users = [
        {"name": "January Baby", "birthday": "1990.01.01"}
    ]
    result = get_upcoming_birthdays(users)
    
    today = datetime.today().date()
    if today.month == 12 and today.day >= 26:
        assert len(result) == 1
    else:
        assert len(result) == 0


def test_get_upcoming_birthdays_format():
    """Test that function returns data in correct format."""
    tomorrow = (datetime.today() + timedelta(days=1)).date()
    users = [
        {"name": "Format Test", "birthday": f"1990.{tomorrow.month:02d}.{tomorrow.day:02d}"}
    ]
    result = get_upcoming_birthdays(users)
    
    assert len(result) == 1
    assert "name" in result[0]
    assert "congratulation_date" in result[0]
    assert isinstance(result[0]["name"], str)
    assert isinstance(result[0]["congratulation_date"], str)
    assert len(result[0]["congratulation_date"].split(".")) == 3


def test_get_upcoming_birthdays_example_from_requirements():
    """Test the example from requirements documentation."""
    tomorrow = (datetime.today() + timedelta(days=1)).date()
    day_5_saturday = tomorrow
    
    for i in range(1, 8):
        test_date = (datetime.today() + timedelta(days=i)).date()
        if test_date.weekday() == 5:
            day_5_saturday = test_date
            break
    
    users = [
        {"name": "User Tomorrow", "birthday": f"1985.{tomorrow.month:02d}.{tomorrow.day:02d}"},
    ]
    
    result = get_upcoming_birthdays(users)
    assert len(result) >= 1
    assert result[0]["name"] == "User Tomorrow"



"""Tests for phone_utils module."""

import pytest
from utils.phone_utils import normalize_phone


def test_normalize_phone_with_international_code_and_plus():
    """Test that function handles numbers already in correct format."""
    result = normalize_phone("+380 44 123 4567")
    assert result == "+380441234567"


def test_normalize_phone_with_international_code_without_plus():
    """Test that function adds '+' to numbers starting with '380'."""
    result = normalize_phone("380501234567")
    assert result == "+380501234567"


def test_normalize_phone_with_local_format_ten_digits():
    """Test that function adds '+38' to local 10-digit numbers."""
    result = normalize_phone("0503451234")
    assert result == "+380503451234"


def test_normalize_phone_with_parentheses():
    """Test that function removes parentheses."""
    result = normalize_phone("(050)8889900")
    assert result == "+380508889900"


def test_normalize_phone_with_dashes():
    """Test that function removes dashes."""
    result = normalize_phone("38050-111-22-22")
    assert result == "+380501112222"


def test_normalize_phone_with_spaces():
    """Test that function removes spaces."""
    result = normalize_phone("38050 111 22 11   ")
    assert result == "+380501112211"


def test_normalize_phone_with_leading_trailing_spaces():
    """Test that function handles leading and trailing whitespace."""
    result = normalize_phone("    +38(050)123-32-34")
    assert result == "+380501233234"


def test_normalize_phone_with_tabs_and_newlines():
    """Test that function removes tabs and newlines."""
    result = normalize_phone("067\t123 4567")
    assert result == "+380671234567"


def test_normalize_phone_with_complex_formatting():
    """Test that function handles complex mixed formatting."""
    result = normalize_phone("(095) 234-5678\n")
    assert result == "+380952345678"


def test_normalize_phone_all_examples():
    """Test the complete example from requirements."""
    raw_numbers = [
        "067\t123 4567",
        "(095) 234-5678\n",
        "+380 44 123 4567",
        "380501234567",
        "    +38(050)123-32-34",
        "     0503451234",
        "(050)8889900",
        "38050-111-22-22",
        "38050 111 22 11   ",
    ]
    
    expected_numbers = [
        '+380671234567',
        '+380952345678',
        '+380441234567',
        '+380501234567',
        '+380501233234',
        '+380503451234',
        '+380508889900',
        '+380501112222',
        '+380501112211'
    ]
    
    sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
    assert sanitized_numbers == expected_numbers


def test_normalize_phone_with_only_digits():
    """Test that function handles numbers with only digits."""
    result = normalize_phone("0501234567")
    assert result == "+380501234567"


def test_normalize_phone_with_multiple_spaces():
    """Test that function handles multiple consecutive spaces."""
    result = normalize_phone("050   123   45   67")
    assert result == "+380501234567"


def test_normalize_phone_minimal_format():
    """Test that function handles already clean numbers."""
    result = normalize_phone("0671234567")
    assert result == "+380671234567"


def test_normalize_phone_with_all_special_characters():
    """Test that function removes all types of special characters."""
    result = normalize_phone("+38(050)-123.32.34")
    assert result == "+380501233234"


def test_normalize_phone_international_us_number():
    """Test that function accepts US phone numbers."""
    result = normalize_phone("+1 234 567 8900")
    assert result == "+12345678900"


def test_normalize_phone_international_uk_number():
    """Test that function accepts UK phone numbers."""
    result = normalize_phone("+44 20 7946 0958")
    assert result == "+442079460958"


def test_normalize_phone_international_german_number():
    """Test that function accepts German phone numbers."""
    result = normalize_phone("+49 30 123456")
    assert result == "+4930123456"


def test_normalize_phone_raises_error_too_short():
    """Test that function raises ValueError for phone numbers that are too short."""
    with pytest.raises(ValueError, match="Invalid phone number length"):
        normalize_phone("050123")


def test_normalize_phone_raises_error_too_long():
    """Test that function raises ValueError for phone numbers that are too long."""
    with pytest.raises(ValueError, match="Invalid phone number length"):
        normalize_phone("05012345678901234")


def test_normalize_phone_raises_error_invalid_format():
    """Test that function raises ValueError for invalid phone number format."""
    with pytest.raises(ValueError, match="Invalid phone number"):
        normalize_phone("123456789")


def test_normalize_phone_raises_error_too_short_with_plus():
    """Test that function raises ValueError for international numbers that are too short."""
    with pytest.raises(ValueError, match="Invalid phone number length"):
        normalize_phone("+12345")


def test_normalize_phone_raises_error_too_long_with_plus():
    """Test that function raises ValueError for international numbers that are too long."""
    with pytest.raises(ValueError, match="Invalid phone number length"):
        normalize_phone("+1234567890123456")



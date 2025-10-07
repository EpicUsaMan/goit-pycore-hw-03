"""Tests for lottery_utils module."""

import pytest
from utils.lottery_utils import get_numbers_ticket


# Tests for normal/expected behavior
def test_get_numbers_ticket_returns_correct_quantity():
    """Test that the function returns the correct number of elements."""
    result = get_numbers_ticket(1, 49, 6)
    assert len(result) == 6


def test_get_numbers_ticket_returns_sorted_list():
    """Test that the returned list is sorted in ascending order."""
    result = get_numbers_ticket(1, 49, 6)
    assert result == sorted(result)


def test_get_numbers_ticket_returns_unique_numbers():
    """Test that all numbers in the result are unique."""
    result = get_numbers_ticket(1, 49, 6)
    assert len(result) == len(set(result))


def test_get_numbers_ticket_numbers_in_range():
    """Test that all numbers are within the specified range."""
    min_val, max_val = 1, 49
    result = get_numbers_ticket(min_val, max_val, 6)
    assert all(min_val <= num <= max_val for num in result)


def test_get_numbers_ticket_standard_lottery():
    """Test with standard lottery parameters (1 to 49, pick 6)."""
    result = get_numbers_ticket(1, 49, 6)
    assert len(result) == 6
    assert all(1 <= num <= 49 for num in result)
    assert result == sorted(result)


def test_get_numbers_ticket_different_range():
    """Test with different lottery range (1 to 36, pick 5)."""
    result = get_numbers_ticket(1, 36, 5)
    assert len(result) == 5
    assert all(1 <= num <= 36 for num in result)


def test_get_numbers_ticket_custom_range():
    """Test with custom range not starting from 1 (10 to 50, pick 8)."""
    result = get_numbers_ticket(10, 50, 8)
    assert len(result) == 8
    assert all(10 <= num <= 50 for num in result)


# Tests for edge cases
def test_get_numbers_ticket_single_number():
    """Test selecting a single number."""
    result = get_numbers_ticket(1, 100, 1)
    assert len(result) == 1
    assert 1 <= result[0] <= 100


def test_get_numbers_ticket_all_possible_numbers():
    """Test selecting all possible numbers in a small range."""
    result = get_numbers_ticket(1, 10, 10)
    assert len(result) == 10
    assert result == list(range(1, 11))


def test_get_numbers_ticket_large_range():
    """Test with maximum allowed range (1 to 1000)."""
    result = get_numbers_ticket(1, 1000, 50)
    assert len(result) == 50
    assert all(1 <= num <= 1000 for num in result)


def test_get_numbers_ticket_min_boundary():
    """Test with minimum boundary value (min = 1)."""
    result = get_numbers_ticket(1, 10, 5)
    assert len(result) == 5
    assert all(1 <= num <= 10 for num in result)


def test_get_numbers_ticket_max_boundary():
    """Test with maximum boundary value (max = 1000)."""
    result = get_numbers_ticket(990, 1000, 5)
    assert len(result) == 5
    assert all(990 <= num <= 1000 for num in result)


def test_get_numbers_ticket_randomness():
    """Test that function produces different results on multiple calls."""
    results = [get_numbers_ticket(1, 100, 10) for _ in range(10)]
    unique_results = [tuple(r) for r in results]
    assert len(set(unique_results)) > 1


# Tests for error handling and invalid parameters
def test_get_numbers_ticket_min_less_than_one():
    """Test that function raises ValueError when min < 1."""
    with pytest.raises(ValueError, match="'min' must be at least 1"):
        get_numbers_ticket(0, 49, 6)


def test_get_numbers_ticket_min_negative():
    """Test that function raises ValueError when min is negative."""
    with pytest.raises(ValueError, match="'min' must be at least 1"):
        get_numbers_ticket(-5, 49, 6)


def test_get_numbers_ticket_max_greater_than_1000():
    """Test that function raises ValueError when max > 1000."""
    with pytest.raises(ValueError, match="'max' must be at most 1000"):
        get_numbers_ticket(1, 1001, 6)


def test_get_numbers_ticket_max_much_greater_than_1000():
    """Test that function raises ValueError when max is much greater than 1000."""
    with pytest.raises(ValueError, match="'max' must be at most 1000"):
        get_numbers_ticket(1, 5000, 6)


def test_get_numbers_ticket_min_greater_than_max():
    """Test that function raises ValueError when min > max."""
    with pytest.raises(ValueError, match="'min' .* cannot be greater than 'max'"):
        get_numbers_ticket(50, 10, 6)


def test_get_numbers_ticket_quantity_zero():
    """Test that function raises ValueError when quantity is 0."""
    with pytest.raises(ValueError, match="'quantity' must be at least 1"):
        get_numbers_ticket(1, 49, 0)


def test_get_numbers_ticket_quantity_negative():
    """Test that function raises ValueError when quantity is negative."""
    with pytest.raises(ValueError, match="'quantity' must be at least 1"):
        get_numbers_ticket(1, 49, -5)


def test_get_numbers_ticket_quantity_too_large():
    """Test that function raises ValueError when quantity > available numbers."""
    with pytest.raises(ValueError, match="'quantity' .* cannot exceed the available numbers"):
        get_numbers_ticket(1, 10, 11)


def test_get_numbers_ticket_quantity_much_too_large():
    """Test that function raises ValueError when quantity is much larger than range."""
    with pytest.raises(ValueError, match="'quantity' .* cannot exceed the available numbers"):
        get_numbers_ticket(1, 10, 100)


def test_get_numbers_ticket_multiple_invalid_parameters():
    """Test with multiple invalid parameters at once."""
    with pytest.raises(ValueError):
        get_numbers_ticket(0, 1001, -5)


def test_get_numbers_ticket_boundary_valid():
    """Test valid boundary case: quantity equals available numbers."""
    result = get_numbers_ticket(1, 5, 5)
    assert result == [1, 2, 3, 4, 5]


def test_get_numbers_ticket_min_equals_max():
    """Test edge case where min equals max."""
    result = get_numbers_ticket(5, 5, 1)
    assert result == [5]


def test_get_numbers_ticket_min_equals_max_invalid_quantity():
    """Test edge case where min equals max but quantity > 1."""
    with pytest.raises(ValueError, match="'quantity' .* cannot exceed the available numbers"):
        get_numbers_ticket(5, 5, 2)

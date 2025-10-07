"""Utility functions for lottery number generation."""

import random


def get_numbers_ticket(min: int, max: int, quantity: int) -> list[int]:
    """
    Generate a set of unique random numbers for lottery tickets.
    
    This function generates a specified quantity of unique random numbers
    within a given range (min to max). The numbers are returned in sorted order.
    
    Args:
        min: Minimum possible number in the set (must be >= 1)
        max: Maximum possible number in the set (must be <= 1000)
        quantity: How many numbers to select (must be between min and max range)
        
    Returns:
        A sorted list of unique random integers.
        
    Raises:
        ValueError: If any of the parameters don't meet the constraints:
            - min must be at least 1
            - max must be at most 1000
            - min must be less than or equal to max
            - quantity must be between 1 and the available numbers (max - min + 1)
        
    Examples:
        >>> numbers = get_numbers_ticket(1, 49, 6)
        >>> len(numbers)
        6
        >>> all(1 <= n <= 49 for n in numbers)
        True
        >>> numbers == sorted(numbers)
        True
        >>> len(numbers) == len(set(numbers))  # All unique
        True
    """
    if min < 1:
        raise ValueError(f"Parameter 'min' must be at least 1, got {min}")
    
    if max > 1000:
        raise ValueError(f"Parameter 'max' must be at most 1000, got {max}")
    
    if min > max:
        raise ValueError(f"Parameter 'min' ({min}) cannot be greater than 'max' ({max})")
    
    available_numbers = max - min + 1
    if quantity < 1:
        raise ValueError(f"Parameter 'quantity' must be at least 1, got {quantity}")
    
    if quantity > available_numbers:
        raise ValueError(
            f"Parameter 'quantity' ({quantity}) cannot exceed the available numbers "
            f"in range [{min}, {max}] (available: {available_numbers})"
        )
    
    numbers = random.sample(range(min, max + 1), quantity)
    
    return sorted(numbers)

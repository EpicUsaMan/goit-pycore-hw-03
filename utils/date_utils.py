"""Utility functions for working with dates."""

from datetime import datetime


def get_days_from_today(date: str) -> int:
    """
    Calculate the number of days between a given date and the current date.
    
    Args:
        date: A string representing a date in the format 'YYYY-MM-DD' (e.g., '2020-10-09')
        
    Returns:
        An integer representing the number of days from the given date to today.
        Returns a negative number if the given date is later than today.
        
    Raises:
        ValueError: If the date string is not in the correct format
        
    Examples:
        >>> # If today is 2021-05-05
        >>> get_days_from_today("2021-10-09")
        -157
        >>> get_days_from_today("2021-01-01")
        124
    """
    try:
        given_date = datetime.strptime(date, '%Y-%m-%d').date()
        
        today = datetime.today().date()
        
        difference = (today - given_date).days
        
        return difference
        
    except ValueError as e:
        raise ValueError(f"Invalid date format. Expected 'YYYY-MM-DD', got '{date}'") from e
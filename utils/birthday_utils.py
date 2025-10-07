"""Utility functions for working with birthdays."""

from datetime import datetime, timedelta

def get_upcoming_birthdays(users: list[dict]) -> list[dict]:
    """
    Get list of users with birthdays in the next 7 days including today.
    
    If a birthday falls on a weekend (Saturday or Sunday), the congratulation
    date is moved to the next Monday.
    
    Args:
        users: A list of dictionaries where each dict contains:
            - name: User's name (string)
            - birthday: Birthday in format 'YYYY.MM.DD' (string)
            
    Returns:
        A list of dictionaries where each dict contains:
            - name: User's name (string)
            - congratulation_date: Date to congratulate in format 'YYYY.MM.DD' (string)
            
    Examples:
        >>> users = [
        ...     {"name": "John Doe", "birthday": "1985.01.23"},
        ...     {"name": "Jane Smith", "birthday": "1990.01.27"}
        ... ]
        >>> # If today is 2024.01.22
        >>> get_upcoming_birthdays(users)
        [{'name': 'John Doe', 'congratulation_date': '2024.01.23'}, 
         {'name': 'Jane Smith', 'congratulation_date': '2024.01.29'}]
    """
    today = datetime.today().date()
    upcoming = []
    
    for user in users:
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        
        birthday_this_year = birthday.replace(year=today.year)
        
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)
        
        days_until_birthday = (birthday_this_year - today).days
        
        if 0 <= days_until_birthday <= 7:
            congratulation_date = birthday_this_year
            
            weekday = congratulation_date.weekday()
            if weekday == 5:
                congratulation_date = congratulation_date + timedelta(days=2)
            elif weekday == 6:
                congratulation_date = congratulation_date + timedelta(days=1)
            
            upcoming.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })
    
    return upcoming



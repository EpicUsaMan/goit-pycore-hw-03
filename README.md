# Python Utilities - Homework 03
![Coverage](./badge.svg)

This project contains utility functions for working with dates and lottery number generation in Python.

## Python Version

Python 3.8 or higher required

## Project Structure

```
goit-pycore-hw-03/
├── README.md
├── requirements.txt
├── src/
├── utils/
│   ├── __init__.py
│   ├── birthday_utils.py
│   ├── date_utils.py
│   ├── lottery_utils.py
│   └── phone_utils.py
└── tests/
    ├── __init__.py
    ├── test_birthday_utils.py
    ├── test_date_utils.py
    ├── test_lottery_utils.py
    └── test_phone_utils.py
```

## Utilities

### date_utils

Utility functions for working with dates and calculating date differences.

#### Functions:

- `get_days_from_today(date: str) -> int` - Calculate the number of days between a given date and the current date.
  - **Parameters:**
    - `date`: A string representing a date in the format 'YYYY-MM-DD' (e.g., '2020-10-09')
  - **Returns:**
    - An integer representing the number of days from the given date to today
    - Positive number if the given date is in the past
    - Negative number if the given date is in the future
    - Zero if the given date is today
  - **Raises:**
    - `ValueError`: If the date string is not in the correct format
  - **Example:**
    ```python
    from utils.date_utils import get_days_from_today
    
    # If today is 2021-05-05
    result = get_days_from_today("2021-10-09")
    print(result)  # Output: -157 (date is 157 days in the future)
    
    result = get_days_from_today("2021-01-01")
    print(result)  # Output: 124 (date is 124 days in the past)
    ```

### birthday_utils

Utility functions for managing colleague birthdays and determining upcoming birthday celebrations.

#### Functions:

- `get_upcoming_birthdays(users: list[dict]) -> list[dict]` - Get a list of users with birthdays in the next 7 days (including today).
  - **Parameters:**
    - `users`: A list of dictionaries where each dict contains:
      - `name`: User's name (string)
      - `birthday`: Birthday in format 'YYYY.MM.DD' (string)
  - **Returns:**
    - A list of dictionaries where each dict contains:
      - `name`: User's name (string)
      - `congratulation_date`: Date to congratulate in format 'YYYY.MM.DD' (string)
  - **Behavior:**
    - Checks birthdays for the next 7 days including today
    - If a birthday falls on a weekend (Saturday or Sunday), the congratulation date is moved to the next Monday
    - Handles year boundaries (if birthday already passed this year, checks next year)
  - **Example:**
    ```python
    from utils.birthday_utils import get_upcoming_birthdays
    
    users = [
        {"name": "John Doe", "birthday": "1985.01.23"},
        {"name": "Jane Smith", "birthday": "1990.01.27"}
    ]
    
    # If today is 2024.01.22 (Monday)
    upcoming = get_upcoming_birthdays(users)
    print("Список привітань на цьому тижні:", upcoming)
    # Output: [
    #     {'name': 'John Doe', 'congratulation_date': '2024.01.23'},
    #     {'name': 'Jane Smith', 'congratulation_date': '2024.01.29'}
    # ]
    # Note: Jane's birthday (Jan 27) falls on Saturday, so it's moved to Monday (Jan 29)
    ```

### lottery_utils

Utility functions for generating random lottery numbers with validation and uniqueness guarantees.

#### Functions:

- `get_numbers_ticket(min: int, max: int, quantity: int) -> list[int]` - Generate a set of unique random numbers for lottery tickets.
  - **Parameters:**
    - `min`: Minimum possible number in the set (must be >= 1)
    - `max`: Maximum possible number in the set (must be <= 1000)
    - `quantity`: How many numbers to select (must be within the available range)
  - **Returns:**
    - A sorted list of unique random integers
  - **Raises:**
    - `ValueError`: If any parameter doesn't meet the constraints
  - **Validation:**
    - `min` must be at least 1
    - `max` must be at most 1000
    - `min` must be less than or equal to `max`
    - `quantity` must be between 1 and the available numbers (max - min + 1)
  - **Example:**
    ```python
    from utils.lottery_utils import get_numbers_ticket
    
    # Generate 6 numbers for a standard lottery (1 to 49)
    lottery_numbers = get_numbers_ticket(1, 49, 6)
    print("Your lottery numbers:", lottery_numbers)
    # Output example: Your lottery numbers: [4, 15, 23, 28, 37, 45]
    
    # Generate 5 numbers for a different lottery (1 to 36)
    numbers = get_numbers_ticket(1, 36, 5)
    print("Your numbers:", numbers)
    # Output example: Your numbers: [3, 12, 19, 27, 33]
    
    # Invalid parameters raise ValueError
    try:
        invalid = get_numbers_ticket(1, 1001, 6)  # max > 1000
    except ValueError as e:
        print(f"Error: {e}")
        # Output: Error: Parameter 'max' must be at most 1000, got 1001
    ```

### phone_utils

Utility functions for normalizing phone numbers for SMS marketing campaigns.

#### Functions:

- `normalize_phone(phone_number: str) -> str` - Normalize phone numbers to standard international format for SMS marketing.
  - **Parameters:**
    - `phone_number`: A string with a phone number in any format (with spaces, dashes, parentheses, etc.)
  - **Returns:**
    - A normalized phone number string in international format (e.g., '+380XXXXXXXXX', '+12345678900')
  - **Raises:**
    - `ValueError`: If the phone number format is invalid or length is out of valid range (8-15 characters)
  - **Behavior:**
    - Removes all characters except digits and '+'
    - Accepts international phone numbers from any country
    - If the number starts with '+', returns it as is (after cleaning and validation)
    - If the number starts with '380', adds '+' at the beginning
    - If the number starts with '0', adds '+38' (Ukraine country code)
    - Validates that the normalized number length is between 8 and 15 characters
    - Raises ValueError for invalid formats or lengths
  - **Example:**
    ```python
    from utils.phone_utils import normalize_phone
    
    # Various formats of Ukrainian phone numbers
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
    
    sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
    print("Normalized phone numbers for SMS marketing:", sanitized_numbers)
    # Output: Normalized phone numbers for SMS marketing: 
    # ['+380671234567', '+380952345678', '+380441234567', '+380501234567', 
    #  '+380501233234', '+380503451234', '+380508889900', '+380501112222', 
    #  '+380501112211']
    
    # International phone numbers are also supported
    normalize_phone("+1 234 567 8900")  # US: '+12345678900'
    normalize_phone("+44 20 7946 0958")  # UK: '+442079460958'
    normalize_phone("+49 30 123456")  # Germany: '+4930123456'
    
    # Invalid phone numbers raise ValueError
    try:
        normalize_phone("050123")  # Too short
    except ValueError as e:
        print(f"Error: {e}")
        # Output: Error: Invalid phone number length: expected 8-15 characters, got 9
    ```

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd goit-pycore-hw-03
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Import and use the utility functions in your Python code:

```python
from utils.date_utils import get_days_from_today
from utils.lottery_utils import get_numbers_ticket
from utils.phone_utils import normalize_phone

# Calculate days from a specific date
days = get_days_from_today("2020-10-09")
print(f"Days from 2020-10-09 to today: {days}")

# Generate lottery numbers
lottery_numbers = get_numbers_ticket(1, 49, 6)
print("Your lottery numbers:", lottery_numbers)

# Normalize phone numbers for SMS marketing
phone = normalize_phone("    +38(050)123-32-34")
print(f"Normalized phone: {phone}")
```

## Running Tests

The project uses pytest for testing. Make sure to install the test dependencies first.

### Run all tests:
```bash
pytest
```

### Run all tests with verbose output:
```bash
pytest -v
```

### Run specific test file:
```bash
pytest tests/test_date_utils.py
pytest tests/test_lottery_utils.py
pytest tests/test_phone_utils.py
```

### Run specific test function:
```bash
pytest tests/test_date_utils.py::test_get_days_from_today_with_past_date
pytest tests/test_lottery_utils.py::test_get_numbers_ticket_standard_lottery
pytest tests/test_phone_utils.py::test_normalize_phone_all_examples
```

### Run tests with coverage:
```bash
pytest --cov=utils --cov-report=html
```

## Test Coverage

### date_utils Tests
- Tests for dates in the past (positive results)
- Tests for dates in the future (negative results)
- Tests for today's date (zero result)
- Tests for invalid date formats (error handling)
- Tests for edge cases (leap years, year boundaries)
- Tests for extreme dates (far past and future)

### lottery_utils Tests
- Tests for normal behavior (correct quantity, sorted, unique)
- Tests for various lottery configurations (1-49, 1-36, custom ranges)
- Tests for edge cases (single number, all numbers, large ranges)
- Tests for boundary values (min=1, max=1000)
- Tests for randomness verification
- Tests for ValueError exceptions (min<1, max>1000, quantity out of range)
- Tests for multiple constraint violations with proper error messages

### phone_utils Tests
- Tests for numbers with international code and '+' prefix
- Tests for numbers with international code without '+' (380...)
- Tests for local 10-digit format (starting with 0)
- Tests for various special characters (parentheses, dashes, spaces)
- Tests for whitespace handling (leading, trailing, tabs, newlines)
- Tests for complete example from requirements (all test cases)
- Tests for edge cases and complex formatting scenarios
- Tests for international phone numbers (US, UK, Germany)
- Tests for ValueError with invalid phone number lengths (too short/too long)
- Tests for ValueError with invalid phone number formats

## Requirements

- Python 3.8+
- datetime (built-in module)
- random (built-in module)
- re (built-in module)
- pytest (for running tests)

## License

This project is created as part of the Neoversity homework assignment.

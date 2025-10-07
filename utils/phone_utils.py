"""Utility functions for working with phone numbers."""

import re


def normalize_phone(phone_number: str) -> str:
    """
    Normalize phone numbers to standard international format for SMS marketing.
    
    This function removes all characters except digits and '+', then ensures
    the phone number has the correct international format. For Ukrainian numbers
    without country code, it adds +38 prefix.
    
    Args:
        phone_number: A string with a phone number in any format
        
    Returns:
        A normalized phone number string in international format (e.g., '+380XXXXXXXXX')
        
    Raises:
        ValueError: If the phone number format is invalid or length is out of valid range
        
    Examples:
        >>> normalize_phone("    +38(050)123-32-34")
        '+380501233234'
        >>> normalize_phone("     0503451234")
        '+380503451234'
        >>> normalize_phone("(050)8889900")
        '+380508889900'
        >>> normalize_phone("38050-111-22-22")
        '+380501112222'
        >>> normalize_phone("+380 44 123 4567")
        '+380441234567'
        >>> normalize_phone("+1 234 567 8900")
        '+12345678900'
    """
    cleaned_number = re.sub(r'[^\d+]', '', phone_number)
    
    if cleaned_number.startswith('+'):
        normalized = cleaned_number
    elif cleaned_number.startswith('380'):
        normalized = '+' + cleaned_number
    elif cleaned_number.startswith('0'):
        normalized = '+38' + cleaned_number
    else:
        raise ValueError(f"Invalid phone number: {phone_number}")
    
    if len(normalized) < 10 or len(normalized) > 16:
        raise ValueError(f"Invalid phone number length: expected 10-16 characters, got {len(normalized)}")
    
    return normalized



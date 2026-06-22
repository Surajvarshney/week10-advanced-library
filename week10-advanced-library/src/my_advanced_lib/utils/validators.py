"""
Validation utilities for common data types
"""

import re
from typing import Any
from datetime import datetime
from my_advanced_lib.utils.exceptions import ValidationError

def validate_email(email: str) -> bool:
    """
    Validate email format.
    
    Example:
        validate_email('user@example.com')
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        raise ValidationError(f"Invalid email format: {email}")
    return True

def validate_phone(phone: str) -> bool:
    """
    Validate phone number format.
    
    Example:
        validate_phone('+91-1234567890')
    """
    pattern = r'^[\+\d\s\-()]{10,20}$'
    if not re.match(pattern, phone):
        raise ValidationError(f"Invalid phone format: {phone}")
    return True

def validate_age(age: int, min_age: int = 0, max_age: int = 150) -> bool:
    """
    Validate age is within acceptable range.
    
    Example:
        validate_age(25)
    """
    if not isinstance(age, int):
        raise ValidationError(f"Age must be an integer, got {type(age).__name__}")
    
    if age < min_age or age > max_age:
        raise ValidationError(f"Age must be between {min_age} and {max_age}")
    return True

def validate_string(value: str, min_length: int = 0, max_length: int = 1000) -> bool:
    """
    Validate string length.
    
    Example:
        validate_string('hello', min_length=2, max_length=10)
    """
    if not isinstance(value, str):
        raise ValidationError(f"Expected string, got {type(value).__name__}")
    
    if len(value) < min_length or len(value) > max_length:
        raise ValidationError(
            f"String length must be between {min_length} and {max_length}"
        )
    return True

def validate_date(date_str: str, date_format: str = '%Y-%m-%d') -> bool:
    """
    Validate date format.
    
    Example:
        validate_date('2024-01-01')
    """
    try:
        datetime.strptime(date_str, date_format)
        return True
    except ValueError:
        raise ValidationError(f"Invalid date format. Expected {date_format}")

def validate_range(value: Any, min_value: Any, max_value: Any) -> bool:
    """
    Validate value is within a range.
    
    Example:
        validate_range(5, 1, 10)
    """
    if not (min_value <= value <= max_value):
        raise ValidationError(f"Value must be between {min_value} and {max_value}")
    return True

def validate_uuid(uuid_str: str) -> bool:
    """
    Validate UUID format.
    
    Example:
        validate_uuid('123e4567-e89b-12d3-a456-426614174000')
    """
    import uuid
    try:
        uuid.UUID(uuid_str)
        return True
    except ValueError:
        raise ValidationError(f"Invalid UUID format: {uuid_str}")

def validate_url(url: str) -> bool:
    """
    Validate URL format.
    
    Example:
        validate_url('https://example.com')
    """
    pattern = re.compile(
        r'^https?://'
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'
        r'localhost|'
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'
        r'(?::\d+)?'
        r'(?:/?|[/?]\S+)$', re.IGNORECASE
    )
    if not pattern.match(url):
        raise ValidationError(f"Invalid URL format: {url}")
    return True
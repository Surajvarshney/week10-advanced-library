"""
Tests for generators module
"""

import pytest
from my_advanced_lib.core.generators import (
    fibonacci, prime_numbers, chunked, infinite_counter,
    read_file_lines, get_nested_values, filter_with_condition,
    transform_items
)

def test_fibonacci_generator():
    """Test fibonacci generator produces correct sequence"""
    result = list(fibonacci(10))
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    assert result == expected

def test_fibonacci_zero():
    """Test fibonacci with zero returns empty"""
    result = list(fibonacci(0))
    assert result == []

def test_prime_numbers_generator():
    """Test prime numbers generator"""
    result = list(prime_numbers(20))
    expected = [2, 3, 5, 7, 11, 13, 17, 19]
    assert result == expected

def test_prime_numbers_small():
    """Test prime numbers with small limit"""
    result = list(prime_numbers(2))
    assert result == [2]

def test_prime_numbers_zero():
    """Test prime numbers with zero"""
    result = list(prime_numbers(0))
    assert result == []

def test_chunked_generator():
    """Test chunked generator splits lists correctly"""
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    result = list(chunked(data, 3))
    expected = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert result == expected

def test_chunked_uneven():
    """Test chunked with uneven chunks"""
    data = [1, 2, 3, 4, 5]
    result = list(chunked(data, 2))
    expected = [[1, 2], [3, 4], [5]]
    assert result == expected

def test_infinite_counter():
    """Test infinite counter generator"""
    counter = infinite_counter(start=10, step=2)
    result = [next(counter) for _ in range(5)]
    expected = [10, 12, 14, 16, 18]
    assert result == expected

def test_get_nested_values():
    """Test nested values extraction"""
    data = {
        'user': {
            'address': {
                'city': 'Mumbai',
                'pincode': '400001'
            },
            'name': 'John'
        },
        'users': [
            {'user': {'name': 'Alice'}},
            {'user': {'name': 'Bob'}}
        ]
    }
    
    result = list(get_nested_values(data, 'user.address.city'))
    assert result == ['Mumbai']
    
    result = list(get_nested_values(data, 'user.name'))
    assert result == ['John']

def test_filter_with_condition():
    """Test filter with condition"""
    numbers = range(10)
    result = list(filter_with_condition(numbers, lambda x: x % 2 == 0))
    expected = [0, 2, 4, 6, 8]
    assert result == expected

def test_transform_items():
    """Test transform items generator"""
    numbers = range(5)
    result = list(transform_items(numbers, lambda x: x ** 2))
    expected = [0, 1, 4, 9, 16]
    assert result == expected
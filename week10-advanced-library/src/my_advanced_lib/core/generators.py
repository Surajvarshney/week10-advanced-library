"""
Custom generators demonstrating generator patterns
"""

from typing import Iterator, List, Any, Optional

def fibonacci(n: int) -> Iterator[int]:
    """
    Generate Fibonacci sequence up to n terms.
    
    Example:
        for num in fibonacci(10):
            print(num)
    """
    if n <= 0:
        return
    
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

def prime_numbers(limit: int) -> Iterator[int]:
    """
    Generate prime numbers up to a limit.
    
    Example:
        for prime in prime_numbers(100):
            print(prime)
    """
    if limit < 2:
        return
    
    primes = []
    for num in range(2, limit + 1):
        is_prime = True
        for prime in primes:
            if prime * prime > num:
                break
            if num % prime == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
            yield num

def chunked(iterable: List[Any], chunk_size: int) -> Iterator[List[Any]]:
    """
    Split an iterable into chunks of specified size.
    
    Example:
        for chunk in chunked([1,2,3,4,5], 2):
            print(chunk)  # [1,2], [3,4], [5]
    """
    for i in range(0, len(iterable), chunk_size):
        yield iterable[i:i + chunk_size]

def infinite_counter(start: int = 0, step: int = 1) -> Iterator[int]:
    """
    Generate an infinite counter.
    
    Example:
        counter = infinite_counter()
        for _ in range(10):
            print(next(counter))
    """
    current = start
    while True:
        yield current
        current += step

def read_file_lines(filepath: str) -> Iterator[str]:
    """
    Read file lines lazily (memory efficient).
    """
    with open(filepath, 'r', encoding='utf-8') as file:
        for line in file:
            yield line.rstrip('\n')

def get_nested_values(data: Any, path: str) -> Iterator[Any]:
    """
    Get nested dictionary values recursively.
    
    Example:
        for value in get_nested_values(data, 'user.address'):
            print(value)
    """
    if not path:
        yield data
        return
    
    parts = path.split('.', 1)
    key = parts[0]
    remaining = parts[1] if len(parts) > 1 else ''
    
    if isinstance(data, dict):
        if key in data:
            yield from get_nested_values(data[key], remaining)
    elif isinstance(data, list):
        for item in data:
            if isinstance(item, dict) and key in item:
                yield from get_nested_values(item[key], remaining)

def filter_with_condition(iterable: Iterator[Any], condition: callable) -> Iterator[Any]:
    """
    Filter elements based on a condition function.
    """
    for item in iterable:
        if condition(item):
            yield item

def transform_items(iterable: Iterator[Any], transform: callable) -> Iterator[Any]:
    """
    Transform each element using a transform function.
    """
    for item in iterable:
        yield transform(item)
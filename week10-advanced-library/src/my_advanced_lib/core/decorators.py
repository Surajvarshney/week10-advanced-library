"""
Custom decorators demonstrating advanced Python decorator patterns
"""

import functools
import time
from typing import Any, Callable, TypeVar, cast
from functools import wraps

F = TypeVar('F', bound=Callable[..., Any])

def timer(func: F) -> F:
    """
    Decorator to measure function execution time.
    
    Example:
        @timer
        def slow_function():
            time.sleep(1)
    """
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        print(f"{func.__name__} took {end_time - start_time:.4f} seconds")
        return result
    return cast(F, wrapper)

def retry(max_attempts: int = 3, delay: float = 1.0) -> Callable[[F], F]:
    """
    Decorator to retry function on failure.
    
    Args:
        max_attempts: Maximum number of retry attempts
        delay: Delay between retries in seconds
    """
    def decorator(func: F) -> F:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_exception = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        time.sleep(delay)
            raise last_exception or RuntimeError("All retry attempts failed")
        return cast(F, wrapper)
    return decorator

def singleton(cls: type) -> type:
    """
    Class decorator to create singleton classes.
    """
    instances = {}
    
    @wraps(cls)
    def get_instance(*args: Any, **kwargs: Any) -> Any:
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    
    return get_instance

def validate_args(*types: type) -> Callable[[F], F]:
    """
    Decorator to validate function argument types.
    """
    def decorator(func: F) -> F:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for i, (arg, expected_type) in enumerate(zip(args, types)):
                if not isinstance(arg, expected_type):
                    raise TypeError(
                        f"Argument {i} expected {expected_type.__name__}, got {type(arg).__name__}"
                    )
            return func(*args, **kwargs)
        return cast(F, wrapper)
    return decorator

def log_calls(func: F) -> F:
    """
    Decorator to log function calls with arguments.
    """
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return cast(F, wrapper)

def cache_result(func: F) -> F:
    """
    Decorator to cache function results (memoization).
    """
    cache = {}
    
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        key = (args, tuple(kwargs.items()))
        if key not in cache:
            cache[key] = func(*args, **kwargs)
        return cache[key]
    return cast(F, wrapper)

def deprecated(message: str = "This function is deprecated") -> Callable[[F], F]:
    """
    Decorator to mark functions as deprecated.
    """
    def decorator(func: F) -> F:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            import warnings
            warnings.warn(
                f"{func.__name__}: {message}",
                DeprecationWarning,
                stacklevel=2
            )
            return func(*args, **kwargs)
        return cast(F, wrapper)
    return decorator
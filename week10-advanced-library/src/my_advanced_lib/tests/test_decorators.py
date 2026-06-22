"""
Tests for decorators module
"""

import pytest
import time
from my_advanced_lib.core.decorators import timer, retry, singleton, validate_args, log_calls, cache_result, deprecated

def test_timer_decorator(capsys):
    """Test timer decorator measures execution time"""
    @timer
    def slow_function():
        time.sleep(0.1)
        return "done"
    
    result = slow_function()
    captured = capsys.readouterr()
    
    assert result == "done"
    assert "slow_function took" in captured.out
    assert "seconds" in captured.out

def test_retry_decorator_success():
    """Test retry decorator succeeds on first attempt"""
    call_count = 0
    
    @retry(max_attempts=3, delay=0.1)
    def unstable_function():
        nonlocal call_count
        call_count += 1
        return "success"
    
    result = unstable_function()
    assert result == "success"
    assert call_count == 1

def test_retry_decorator_retry():
    """Test retry decorator retries on failure"""
    call_count = 0
    
    @retry(max_attempts=3, delay=0.1)
    def failing_function():
        nonlocal call_count
        call_count += 1
        if call_count < 3:
            raise ValueError("Temporary failure")
        return "success"
    
    result = failing_function()
    assert result == "success"
    assert call_count == 3

def test_retry_decorator_failure():
    """Test retry decorator raises after max attempts"""
    @retry(max_attempts=2, delay=0.1)
    def always_fail():
        raise ValueError("Always fails")
    
    with pytest.raises(ValueError, match="Always fails"):
        always_fail()

def test_singleton_decorator():
    """Test singleton decorator creates only one instance"""
    @singleton
    class TestClass:
        def __init__(self):
            self.value = 0
    
    obj1 = TestClass()
    obj2 = TestClass()
    
    assert obj1 is obj2
    obj1.value = 42
    assert obj2.value == 42

def test_validate_args_decorator():
    """Test validate_args decorator checks argument types"""
    @validate_args(int, str)
    def process_data(age: int, name: str):
        return f"{name} is {age} years old"
    
    result = process_data(25, "John")
    assert result == "John is 25 years old"
    
    with pytest.raises(TypeError):
        process_data("25", "John")

def test_log_calls_decorator(capsys):
    """Test log_calls decorator logs function calls"""
    @log_calls
    def add(a, b):
        return a + b
    
    result = add(5, 3)
    captured = capsys.readouterr()
    
    assert result == 8
    assert "Calling add with args=(5, 3)" in captured.out
    assert "add returned 8" in captured.out

def test_cache_result_decorator():
    """Test cache_result decorator caches results"""
    call_count = 0
    
    @cache_result
    def expensive_function(n):
        nonlocal call_count
        call_count += 1
        return n * n
    
    result1 = expensive_function(5)
    result2 = expensive_function(5)
    result3 = expensive_function(10)
    
    assert result1 == 25
    assert result2 == 25
    assert result3 == 100
    assert call_count == 2

def test_deprecated_decorator():
    """Test deprecated decorator issues warning"""
    @deprecated("Use new_function instead")
    def old_function():
        return "old"
    
    with pytest.warns(DeprecationWarning, match="old_function: Use new_function instead"):
        result = old_function()
    
    assert result == "old"
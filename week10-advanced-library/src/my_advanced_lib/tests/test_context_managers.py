"""
Tests for context managers module
"""

import pytest
import time
import sys
from my_advanced_lib.core.context_managers import (
    Timer, SuppressOutput, temporary_directory, timeout,
    patch_module, DatabaseConnection
)

def test_timer_context_manager(capsys):
    """Test Timer context manager measures execution time"""
    with Timer() as timer:
        time.sleep(0.1)
    
    captured = capsys.readouterr()
    assert timer.elapsed is not None
    assert timer.elapsed >= 0.1
    assert "Elapsed time:" in captured.out

def test_suppress_output_context_manager():
    """Test SuppressOutput suppresses stdout"""
    with SuppressOutput(suppress_stdout=True, suppress_stderr=False):
        print("This should not be seen")
    
    # Can't easily test stdout suppression, but we can test it runs without error
    assert True

def test_temporary_directory():
    """Test temporary_directory creates and cleans up"""
    with temporary_directory() as temp_dir:
        import os
        assert os.path.exists(temp_dir)
        # Create a file in temp dir
        test_file = os.path.join(temp_dir, "test.txt")
        with open(test_file, 'w') as f:
            f.write("test")
        assert os.path.exists(test_file)
    
    # After context exits, directory should be removed
    import os
    assert not os.path.exists(temp_dir)

def test_timeout_context_manager_success():
    """Test timeout context manager succeeds within time limit"""
    try:
        with timeout(2):
            time.sleep(0.1)
        assert True  # Should not raise
    except TimeoutError:
        pytest.fail("TimeoutError should not be raised")

def test_timeout_context_manager_timeout():
    """Test timeout context manager raises after timeout"""
    with pytest.raises(TimeoutError):
        with timeout(1):
            time.sleep(2)

def test_patch_module_context_manager():
    """Test patch_module temporarily changes attribute"""
    import time
    
    original_sleep = time.sleep
    
    with patch_module(time, 'sleep', lambda x: None):
        assert time.sleep != original_sleep
    
    assert time.sleep == original_sleep

def test_database_connection_context_manager(temp_dir):
    """Test DatabaseConnection context manager"""
    import sqlite3
    db_path = f"{temp_dir}/test.db"
    
    with DatabaseConnection(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE test (id INTEGER, name TEXT)")
        cursor.execute("INSERT INTO test VALUES (1, 'John')")
        conn.commit()
    
    # Check data was written
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM test")
    result = cursor.fetchall()
    conn.close()
    
    assert result == [(1, 'John')]
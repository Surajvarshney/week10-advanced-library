"""
Custom context managers for resource management
"""

import time
import sys
from typing import Any, Optional, ContextManager
from contextlib import contextmanager

class Timer:
    """
    Context manager to measure code execution time.
    
    Example:
        with Timer() as timer:
            time.sleep(1)
        print(timer.elapsed)
    """
    def __init__(self) -> None:
        self.start_time: Optional[float] = None
        self.elapsed: Optional[float] = None
    
    def __enter__(self) -> 'Timer':
        self.start_time = time.perf_counter()
        return self
    
    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        if self.start_time is not None:
            self.elapsed = time.perf_counter() - self.start_time
        print(f"Elapsed time: {self.elapsed:.4f} seconds")

class FileLock:
    """
    Context manager for file locking.
    
    Example:
        with FileLock('data.lock'):
            # Critical section
            pass
    """
    def __init__(self, lock_file: str):
        self.lock_file = lock_file
        self.lock_acquired = False
    
    def __enter__(self) -> 'FileLock':
        import fcntl
        self.file = open(self.lock_file, 'w')
        try:
            fcntl.flock(self.file.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.lock_acquired = True
        except IOError:
            raise RuntimeError(f"Could not acquire lock on {self.lock_file}")
        return self
    
    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        if self.lock_acquired and hasattr(self, 'file'):
            import fcntl
            fcntl.flock(self.file.fileno(), fcntl.LOCK_UN)
            self.file.close()

class DatabaseConnection:
    """
    Context manager for database connections.
    
    Example:
        with DatabaseConnection('db.sqlite') as conn:
            cursor = conn.execute('SELECT * FROM users')
    """
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.connection = None
    
    def __enter__(self):
        import sqlite3
        self.connection = sqlite3.connect(self.db_path)
        return self.connection
    
    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        if self.connection:
            if exc_type:
                self.connection.rollback()
            else:
                self.connection.commit()
            self.connection.close()

class SuppressOutput:
    """
    Context manager to suppress stdout/stderr output.
    
    Example:
        with SuppressOutput():
            print("This won't be shown")
    """
    def __init__(self, suppress_stdout: bool = True, suppress_stderr: bool = True):
        self.suppress_stdout = suppress_stdout
        self.suppress_stderr = suppress_stderr
        self.stdout = sys.stdout
        self.stderr = sys.stderr
    
    def __enter__(self) -> 'SuppressOutput':
        if self.suppress_stdout:
            sys.stdout = open('nul' if sys.platform == 'win32' else '/dev/null', 'w')
        if self.suppress_stderr:
            sys.stderr = open('nul' if sys.platform == 'win32' else '/dev/null', 'w')
        return self
    
    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        if self.suppress_stdout:
            sys.stdout.close()
            sys.stdout = self.stdout
        if self.suppress_stderr:
            sys.stderr.close()
            sys.stderr = self.stderr

@contextmanager
def temporary_directory() -> ContextManager[str]:
    """
    Context manager for temporary directory creation.
    """
    import tempfile
    import shutil
    
    temp_dir = tempfile.mkdtemp()
    try:
        yield temp_dir
    finally:
        shutil.rmtree(temp_dir)

@contextmanager
def timeout(seconds: int) -> ContextManager[None]:
    """
    Context manager for timeout operations.
    """
    import signal
    
    def timeout_handler(signum: Any, frame: Any) -> None:
        raise TimeoutError(f"Operation timed out after {seconds} seconds")
    
    old_handler = signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(seconds)
    
    try:
        yield
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)

@contextmanager
def patch_module(module: Any, attribute: str, new_value: Any) -> ContextManager[Any]:
    """
    Context manager to temporarily patch a module attribute.
    """
    old_value = getattr(module, attribute)
    setattr(module, attribute, new_value)
    try:
        yield
    finally:
        setattr(module, attribute, old_value)
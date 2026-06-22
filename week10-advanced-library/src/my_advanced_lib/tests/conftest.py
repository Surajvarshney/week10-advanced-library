"""
Pytest configuration and fixtures
"""

import pytest
import tempfile
import shutil
from typing import Generator, Dict, Any

@pytest.fixture
def temp_dir() -> Generator[str, None, None]:
    """Create a temporary directory for testing"""
    dir_path = tempfile.mkdtemp()
    yield dir_path
    shutil.rmtree(dir_path)

@pytest.fixture
def sample_data() -> Dict[str, Any]:
    """Provide sample data for testing"""
    return {
        'user': {
            'id': 1,
            'username': 'testuser',
            'email': 'test@example.com',
            'age': 25,
            'phone': '+91-1234567890'
        },
        'task': {
            'id': 1,
            'title': 'Test Task',
            'description': 'This is a test task',
            'status': 'pending'
        }
    }

@pytest.fixture
def sample_users() -> list:
    """Provide sample users list"""
    return [
        {'id': 1, 'username': 'alice', 'email': 'alice@example.com', 'age': 30},
        {'id': 2, 'username': 'bob', 'email': 'bob@example.com', 'age': 25},
        {'id': 3, 'username': 'charlie', 'email': 'charlie@example.com', 'age': 35}
    ]

@pytest.fixture
def sample_tasks() -> list:
    """Provide sample tasks list"""
    return [
        {'id': 1, 'title': 'Task 1', 'status': 'pending', 'priority': 'high'},
        {'id': 2, 'title': 'Task 2', 'status': 'completed', 'priority': 'medium'},
        {'id': 3, 'title': 'Task 3', 'status': 'in_progress', 'priority': 'low'}
    ]
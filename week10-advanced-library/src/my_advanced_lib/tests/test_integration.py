"""
Integration tests for the library
"""

import pytest
from my_advanced_lib import (
    timer, retry, fibonacci, Timer, temporary_directory,
    validate_email, JSONSerializer, User, Task, Status,
    ValidationError
)

def test_decorator_with_generator_integration():
    """Test timer decorator with generator"""
    @timer
    def generate_fibonacci():
        return list(fibonacci(10))
    
    result = generate_fibonacci()
    assert result == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

def test_retry_with_context_manager_integration():
    """Test retry decorator with context manager"""
    call_count = 0
    
    @retry(max_attempts=3, delay=0.1)
    def flaky_operation():
        nonlocal call_count
        call_count += 1
        if call_count < 3:
            raise ValueError("Temporary failure")
        return "success"
    
    with Timer():
        result = flaky_operation()
    
    assert result == "success"
    assert call_count == 3

def test_validator_with_serializer_integration():
    """Test validators with serializers"""
    data = {
        'user': {
            'email': 'test@example.com',
            'age': 25
        }
    }
    
    # Validate email
    assert validate_email(data['user']['email']) == True
    
    # Serialize and deserialize
    json_str = JSONSerializer.serialize(data)
    deserialized = JSONSerializer.deserialize(json_str)
    
    assert deserialized == data

def test_types_with_serializer_integration():
    """Test data types with serializers"""
    user = User(
        id=1,
        username='testuser',
        email='test@example.com',
        age=25
    )
    
    # Convert to dict and serialize
    user_dict = user.to_dict()
    json_str = JSONSerializer.serialize(user_dict)
    deserialized = JSONSerializer.deserialize(json_str)
    
    assert deserialized['username'] == 'testuser'
    assert deserialized['email'] == 'test@example.com'

def test_context_manager_with_temporary_directory_integration():
    """Test temporary directory with file operations"""
    import os
    
    with temporary_directory() as temp_dir:
        # Create a file
        file_path = os.path.join(temp_dir, 'data.txt')
        with open(file_path, 'w') as f:
            f.write('test data')
        
        assert os.path.exists(file_path)
        
        # Read file using generator
        from my_advanced_lib.core.generators import read_file_lines
        lines = list(read_file_lines(file_path))
        assert lines == ['test data']

def test_validation_error_integration():
    """Test validation error handling"""
    with pytest.raises(ValidationError):
        validate_email('invalid-email')

def test_task_status_enum():
    """Test Task status enum"""
    task = Task(
        id=1,
        title='Test Task',
        status=Status.PENDING
    )
    
    assert task.status == Status.PENDING
    assert task.to_dict()['status'] == 'pending'
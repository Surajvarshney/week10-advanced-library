"""
Basic usage examples for my_advanced_lib
"""

from my_advanced_lib import (
    timer, retry, fibonacci, chunked, Timer, 
    validate_email, JSONSerializer, User, Status
)

def decorator_examples():
    """Demonstrate decorator usage"""
    print("=" * 50)
    print("DECORATOR EXAMPLES")
    print("=" * 50)
    
    @timer
    def slow_function():
        import time
        time.sleep(0.5)
        return "Done!"
    
    result = slow_function()
    print(f"Result: {result}\n")
    
    @retry(max_attempts=3, delay=0.2)
    def unstable_function():
        import random
        if random.random() < 0.5:
            raise ValueError("Random failure!")
        return "Success!"
    
    try:
        result = unstable_function()
        print(f"Retry example result: {result}\n")
    except Exception as e:
        print(f"All retries failed: {e}\n")

def generator_examples():
    """Demonstrate generator usage"""
    print("=" * 50)
    print("GENERATOR EXAMPLES")
    print("=" * 50)
    
    print("Fibonacci sequence (first 10 numbers):")
    for num in fibonacci(10):
        print(num, end=" ")
    print("\n")
    
    print("Chunked list (size 3):")
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    for chunk in chunked(data, 3):
        print(chunk)
    print()

def context_manager_examples():
    """Demonstrate context manager usage"""
    print("=" * 50)
    print("CONTEXT MANAGER EXAMPLES")
    print("=" * 50)
    
    with Timer() as timer:
        import time
        time.sleep(0.3)
    
    print(f"Code executed in {timer.elapsed:.4f} seconds\n")

def validator_examples():
    """Demonstrate validator usage"""
    print("=" * 50)
    print("VALIDATOR EXAMPLES")
    print("=" * 50)
    
    try:
        validate_email("test@example.com")
        print("✓ Email validation passed")
    except Exception as e:
        print(f"✗ Email validation failed: {e}")
    
    try:
        validate_email("invalid-email")
    except Exception as e:
        print(f"✗ Invalid email caught: {e}")
    print()

def serializer_examples():
    """Demonstrate serializer usage"""
    print("=" * 50)
    print("SERIALIZER EXAMPLES")
    print("=" * 50)
    
    data = {
        "name": "John Doe",
        "age": 30,
        "email": "john@example.com"
    }
    
    json_str = JSONSerializer.serialize(data)
    print(f"Serialized JSON:\n{json_str}\n")
    
    deserialized = JSONSerializer.deserialize(json_str)
    print(f"Deserialized data: {deserialized}\n")

def type_examples():
    """Demonstrate type usage"""
    print("=" * 50)
    print("TYPE EXAMPLES")
    print("=" * 50)
    
    user = User(
        id=1,
        username="alice",
        email="alice@example.com",
        age=28
    )
    
    print(f"User: {user.to_dict()}")
    print(f"Status enum: {Status.PENDING.value}")
    print()

if __name__ == "__main__":
    decorator_examples()
    generator_examples()
    context_manager_examples()
    validator_examples()
    serializer_examples()
    type_examples()
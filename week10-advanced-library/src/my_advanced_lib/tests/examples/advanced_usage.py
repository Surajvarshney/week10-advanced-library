"""
Advanced usage examples for my_advanced_lib
"""

from my_advanced_lib import (
    singleton, cache_result, infinite_counter, get_nested_values,
    timeout, patch_module, SingletonMeta, ValidationMeta,
    JSONSerializer, PickleSerializer, User, Task, Config, Result
)

def advanced_decorator_examples():
    """Demonstrate advanced decorator usage"""
    print("=" * 50)
    print("ADVANCED DECORATOR EXAMPLES")
    print("=" * 50)
    
    @singleton
    class DatabaseConnection:
        def __init__(self):
            self.connected = False
            print("Creating new database connection...")
        
        def connect(self):
            self.connected = True
            print("Connected to database")
    
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()
    
    print(f"db1 is db2: {db1 is db2}")
    db1.connect()
    print(f"db2.connected: {db2.connected}\n")
    
    @cache_result
    def expensive_computation(n: int) -> int:
        import time
        time.sleep(0.5)  # Simulate heavy computation
        return n ** n
    
    print("First call (computing)...")
    result1 = expensive_computation(5)
    print(f"Result: {result1}")
    
    print("Second call (from cache)...")
    result2 = expensive_computation(5)
    print(f"Result: {result2}\n")

def advanced_generator_examples():
    """Demonstrate advanced generator usage"""
    print("=" * 50)
    print("ADVANCED GENERATOR EXAMPLES")
    print("=" * 50)
    
    counter = infinite_counter(start=100, step=5)
    print("Infinite counter (first 5 values):")
    for _ in range(5):
        print(next(counter), end=" ")
    print("\n")
    
    data = {
        "company": {
            "name": "Tech Corp",
            "departments": [
                {"name": "Engineering", "employees": 50},
                {"name": "Sales", "employees": 30}
            ],
            "address": {
                "city": "San Francisco",
                "zip": "94105"
            }
        }
    }
    
    print("Extracting nested values:")
    for value in get_nested_values(data, "company.address.city"):
        print(f"City: {value}")
    
    for value in get_nested_values(data, "company.departments"):
        print(f"Department: {value}\n")

def advanced_context_manager_examples():
    """Demonstrate advanced context manager usage"""
    print("=" * 50)
    print("ADVANCED CONTEXT MANAGER EXAMPLES")
    print("=" * 50)
    
    try:
        with timeout(2):
            import time
            print("Running operation with 2 second timeout...")
            time.sleep(0.5)
            print("Operation completed successfully\n")
    except TimeoutError as e:
        print(f"Timeout error: {e}\n")
    
    import time
    original_sleep = time.sleep
    
    with patch_module(time, 'sleep', lambda x: print(f"Sleep would take {x} seconds")):
        print("Patching time.sleep:")
        time.sleep(1)
    
    print(f"Restored: {time.sleep == original_sleep}\n")

def metaclass_examples():
    """Demonstrate metaclass usage"""
    print("=" * 50)
    print("METACLASS EXAMPLES")
    print("=" * 50)
    
    class Config(metaclass=ValidationMeta):
        __validators__ = {
            'port': lambda x: isinstance(x, int) and 1 <= x <= 65535,
            'host': lambda x: isinstance(x, str) and len(x) > 0
        }
        
        def __init__(self, host, port):
            self.host = host
            self.port = port
    
    try:
        config = Config("localhost", 8080)
        print(f"✓ Valid config: host={config.host}, port={config.port}")
    except ValueError as e:
        print(f"✗ Validation failed: {e}")
    
    try:
        config = Config("", 99999)  # Invalid
    except ValueError as e:
        print(f"✗ Invalid config caught: {e}\n")

def serializer_comparison():
    """Compare different serializers"""
    print("=" * 50)
    print("SERIALIZER COMPARISON")
    print("=" * 50)
    
    data = {
        "user": {
            "id": 1,
            "name": "John Doe",
            "email": "john@example.com"
        },
        "tasks": [
            {"id": 1, "title": "Task 1", "status": "pending"},
            {"id": 2, "title": "Task 2", "status": "completed"}
        ]
    }
    
    json_str = JSONSerializer.serialize(data)
    print(f"JSON size: {len(json_str)} bytes")
    
    pickle_data = PickleSerializer.serialize(data)
    print(f"Pickle size: {len(pickle_data)} bytes\n")

def type_system_examples():
    """Demonstrate type system usage"""
    print("=" * 50)
    print("TYPE SYSTEM EXAMPLES")
    print("=" * 50)
    
    user = User(
        id=1,
        username="admin",
        email="admin@system.com",
        age=30
    )
    print(f"User: {user.to_dict()}")
    
    task = Task(
        id=1,
        title="Complete documentation",
        user_id=1
    )
    print(f"Task: {task.to_dict()}")
    
    result = Result(
        success=True,
        data={"user": user.to_dict()},
        message="Operation completed"
    )
    print(f"Result: {result.to_dict()}")
    
    config = Config(
        debug=True,
        log_level="DEBUG",
        database_url="sqlite:///app.db"
    )
    print(f"Config: {config.to_dict()}\n")

if __name__ == "__main__":
    advanced_decorator_examples()
    advanced_generator_examples()
    advanced_context_manager_examples()
    metaclass_examples()
    serializer_comparison()
    type_system_examples()
"""
Performance comparison examples
"""

import time
from my_advanced_lib import timer, cache_result, Timer, fibonacci, prime_numbers

def compare_fibonacci_methods():
    """Compare different Fibonacci implementations"""
    print("=" * 50)
    print("FIBONACCI PERFORMANCE COMPARISON")
    print("=" * 50)
    
    def fib_recursive(n):
        if n <= 1:
            return n
        return fib_recursive(n-1) + fib_recursive(n-2)
    
    def fib_iterative(n):
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return a
    
    @cache_result
    def fib_cached(n):
        if n <= 1:
            return n
        return fib_cached(n-1) + fib_cached(n-2)
    
    n = 30
    
    with Timer() as t1:
        fib_recursive(n)
    print(f"Recursive Fibonacci({n}): {t1.elapsed:.4f} seconds")
    
    with Timer() as t2:
        fib_iterative(n)
    print(f"Iterative Fibonacci({n}): {t2.elapsed:.4f} seconds")
    
    with Timer() as t3:
        fib_cached(n)
    print(f"Cached Fibonacci({n}): {t3.elapsed:.4f} seconds\n")

def compare_generator_vs_list():
    """Compare generator vs list performance"""
    print("=" * 50)
    print("GENERATOR VS LIST PERFORMANCE")
    print("=" * 50)
    
    def list_fibonacci(n):
        result = []
        a, b = 0, 1
        for _ in range(n):
            result.append(a)
            a, b = b, a + b
        return result
    
    n = 100000
    
    with Timer() as t1:
        list_fibonacci(n)
    print(f"List Fibonacci({n}): {t1.elapsed:.4f} seconds (Memory heavy)")
    
    with Timer() as t2:
        list(fibonacci(n))
    print(f"Generator Fibonacci({n}): {t2.elapsed:.4f} seconds (Memory efficient)\n")

def compare_serializers():
    """Compare different serializers performance"""
    print("=" * 50)
    print("SERIALIZER PERFORMANCE COMPARISON")
    print("=" * 50)
    
    from my_advanced_lib import JSONSerializer, PickleSerializer
    
    data = {
        "users": [{"id": i, "name": f"User{i}", "email": f"user{i}@example.com"} 
                  for i in range(1000)]
    }
    
    with Timer() as t1:
        json_data = JSONSerializer.serialize(data)
    print(f"JSON serialization: {t1.elapsed:.4f} seconds, Size: {len(json_data)} bytes")
    
    with Timer() as t2:
        pickle_data = PickleSerializer.serialize(data)
    print(f"Pickle serialization: {t2.elapsed:.4f} seconds, Size: {len(pickle_data)} bytes")
    
    with Timer() as t3:
        JSONSerializer.deserialize(json_data)
    print(f"JSON deserialization: {t3.elapsed:.4f} seconds")
    
    with Timer() as t4:
        PickleSerializer.deserialize(pickle_data)
    print(f"Pickle deserialization: {t4.elapsed:.4f} seconds\n")

def compare_prime_generation():
    """Compare different prime generation methods"""
    print("=" * 50)
    print("PRIME GENERATION PERFORMANCE")
    print("=" * 50)
    
    def generate_primes_sieve(limit):
        sieve = [True] * (limit + 1)
        sieve[0] = sieve[1] = False
        for i in range(2, int(limit ** 0.5) + 1):
            if sieve[i]:
                for j in range(i * i, limit + 1, i):
                    sieve[j] = False
        return [i for i in range(2, limit + 1) if sieve[i]]
    
    limit = 100000
    
    with Timer() as t1:
        list(prime_numbers(limit))
    print(f"Generator primes({limit}): {t1.elapsed:.4f} seconds")
    
    with Timer() as t2:
        generate_primes_sieve(limit)
    print(f"Sieve primes({limit}): {t2.elapsed:.4f} seconds\n")

if __name__ == "__main__":
    compare_fibonacci_methods()
    compare_generator_vs_list()
    compare_serializers()
    compare_prime_generation()
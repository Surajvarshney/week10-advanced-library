"""
My Advanced Library - Demonstrating advanced Python concepts
"""

from my_advanced_lib.core.decorators import timer, retry, singleton, validate_args, log_calls, cache_result, deprecated
from my_advanced_lib.core.generators import fibonacci, prime_numbers, chunked, infinite_counter, read_file_lines, get_nested_values, filter_with_condition, transform_items
from my_advanced_lib.core.context_managers import Timer, FileLock, DatabaseConnection, SuppressOutput, temporary_directory, timeout, patch_module
from my_advanced_lib.core.metaclasses import SingletonMeta, InterfaceMeta, AutoPropertyMeta, ValidationMeta, RegistryMeta, abstract_method
from my_advanced_lib.utils.validators import validate_email, validate_phone, validate_age, validate_string, validate_date, validate_range, validate_uuid, validate_url
from my_advanced_lib.utils.serializers import JSONSerializer, PickleSerializer, YAMLSerializer
from my_advanced_lib.utils.exceptions import ValidationError, SerializationError, ResourceError, ConfigurationError, TimeoutError
from my_advanced_lib.utils.types import User, Task, Result, Config, Status, JSON

__version__ = "0.1.0"

__all__ = [
    # Decorators
    "timer", "retry", "singleton", "validate_args", "log_calls", "cache_result", "deprecated",
    # Generators
    "fibonacci", "prime_numbers", "chunked", "infinite_counter", "read_file_lines", 
    "get_nested_values", "filter_with_condition", "transform_items",
    # Context Managers
    "Timer", "FileLock", "DatabaseConnection", "SuppressOutput", "temporary_directory", 
    "timeout", "patch_module",
    # Metaclasses
    "SingletonMeta", "InterfaceMeta", "AutoPropertyMeta", "ValidationMeta", "RegistryMeta", 
    "abstract_method",
    # Validators
    "validate_email", "validate_phone", "validate_age", "validate_string", "validate_date", 
    "validate_range", "validate_uuid", "validate_url",
    # Serializers
    "JSONSerializer", "PickleSerializer", "YAMLSerializer",
    # Exceptions
    "ValidationError", "SerializationError", "ResourceError", "ConfigurationError", "TimeoutError",
    # Types
    "User", "Task", "Result", "Config", "Status", "JSON"
]
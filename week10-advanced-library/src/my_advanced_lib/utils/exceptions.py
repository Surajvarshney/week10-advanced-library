"""
Custom exceptions for the library
"""

class AdvancedLibError(Exception):
    """Base exception for the library"""
    pass

class ValidationError(AdvancedLibError):
    """Raised when validation fails"""
    pass

class SerializationError(AdvancedLibError):
    """Raised when serialization/deserialization fails"""
    pass

class ResourceError(AdvancedLibError):
    """Raised when resource management fails"""
    pass

class ConfigurationError(AdvancedLibError):
    """Raised when configuration is invalid"""
    pass

class TimeoutError(AdvancedLibError):
    """Raised when operation times out"""
    pass
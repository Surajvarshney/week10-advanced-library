"""
Custom metaclasses for advanced class creation patterns
"""

from typing import Any, Dict, Set, Type, Callable

class SingletonMeta(type):
    """
    Metaclass for creating singleton classes.
    
    Example:
        class Database(metaclass=SingletonMeta):
            pass
        
        db1 = Database()
        db2 = Database()
        assert db1 is db2
    """
    _instances: Dict[Type, Any] = {}
    
    def __call__(cls, *args: Any, **kwargs: Any) -> Any:
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]

class InterfaceMeta(type):
    """
    Metaclass for interface-like validation.
    Ensures all abstract methods are implemented.
    """
    def __new__(cls, name: str, bases: tuple, attrs: Dict[str, Any]) -> type:
        abstract_methods = cls._get_abstract_methods(bases)
        
        for method in abstract_methods:
            if method not in attrs:
                raise TypeError(
                    f"Class {name} must implement abstract method '{method}'"
                )
        
        return super().__new__(cls, name, bases, attrs)
    
    @staticmethod
    def _get_abstract_methods(bases: tuple) -> Set[str]:
        abstract_methods = set()
        for base in bases:
            if hasattr(base, '_abstract_methods'):
                abstract_methods.update(base._abstract_methods)
            for attr in dir(base):
                if not attr.startswith('_'):
                    method = getattr(base, attr)
                    if callable(method) and hasattr(method, '_abstract'):
                        abstract_methods.add(attr)
        return abstract_methods

class AutoPropertyMeta(type):
    """
    Metaclass that automatically creates property getters/setters.
    """
    def __new__(cls, name: str, bases: tuple, attrs: Dict[str, Any]) -> type:
        properties = attrs.get('__properties__', [])
        
        for prop in properties:
            private_name = f"_{prop}"
            attrs[prop] = property(
                lambda self, p=private_name: getattr(self, p, None),
                lambda self, value, p=private_name: setattr(self, p, value)
            )
        
        return super().__new__(cls, name, bases, attrs)

class ValidationMeta(type):
    """
    Metaclass that validates class attributes.
    """
    def __new__(cls, name: str, bases: tuple, attrs: Dict[str, Any]) -> type:
        validators = attrs.get('__validators__', {})
        
        def validate(self: Any, attr: str, value: Any) -> None:
            if attr in validators:
                if not validators[attr](value):
                    raise ValueError(f"Invalid value for {attr}: {value}")
            super(type(self), self).__setattr__(attr, value)
        
        attrs['__setattr__'] = validate
        return super().__new__(cls, name, bases, attrs)

def abstract_method(func: Callable) -> Callable:
    """
    Decorator to mark methods as abstract.
    """
    func._abstract = True
    return func

class RegistryMeta(type):
    """
    Metaclass that automatically registers classes.
    """
    _registry: Dict[str, Type] = {}
    
    def __new__(cls, name: str, bases: tuple, attrs: Dict[str, Any]) -> type:
        registry_name = attrs.get('__registry_name__', name.lower())
        new_class = super().__new__(cls, name, bases, attrs)
        
        if registry_name != 'base':
            cls._registry[registry_name] = new_class
        
        return new_class
    
    @classmethod
    def get_registry(cls) -> Dict[str, Type]:
        return cls._registry
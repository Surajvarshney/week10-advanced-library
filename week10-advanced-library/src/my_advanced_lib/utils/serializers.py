"""
Serialization utilities for different formats
"""

import json
import pickle
from typing import Any, Dict
from my_advanced_lib.utils.exceptions import SerializationError

class JSONSerializer:
    """JSON serializer/deserializer"""
    
    @staticmethod
    def serialize(data: Any) -> str:
        """Serialize data to JSON string"""
        try:
            return json.dumps(data, indent=2, default=str)
        except Exception as e:
            raise SerializationError(f"Failed to serialize to JSON: {e}")
    
    @staticmethod
    def deserialize(data: str) -> Any:
        """Deserialize JSON string to Python object"""
        try:
            return json.loads(data)
        except Exception as e:
            raise SerializationError(f"Failed to deserialize from JSON: {e}")

class PickleSerializer:
    """Pickle serializer/deserializer"""
    
    @staticmethod
    def serialize(data: Any) -> bytes:
        """Serialize data to pickle bytes"""
        try:
            return pickle.dumps(data)
        except Exception as e:
            raise SerializationError(f"Failed to serialize to pickle: {e}")
    
    @staticmethod
    def deserialize(data: bytes) -> Any:
        """Deserialize pickle bytes to Python object"""
        try:
            return pickle.loads(data)
        except Exception as e:
            raise SerializationError(f"Failed to deserialize from pickle: {e}")

class YAMLSerializer:
    """YAML serializer/deserializer"""
    
    @staticmethod
    def serialize(data: Any) -> str:
        """Serialize data to YAML string"""
        try:
            import yaml
            return yaml.dump(data, default_flow_style=False)
        except ImportError:
            raise SerializationError("PyYAML is not installed. Install with: pip install pyyaml")
        except Exception as e:
            raise SerializationError(f"Failed to serialize to YAML: {e}")
    
    @staticmethod
    def deserialize(data: str) -> Any:
        """Deserialize YAML string to Python object"""
        try:
            import yaml
            return yaml.safe_load(data)
        except ImportError:
            raise SerializationError("PyYAML is not installed. Install with: pip install pyyaml")
        except Exception as e:
            raise SerializationError(f"Failed to deserialize from YAML: {e}")
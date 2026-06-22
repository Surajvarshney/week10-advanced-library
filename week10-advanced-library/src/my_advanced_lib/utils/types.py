"""
Type definitions for the library
"""

from typing import Optional, List, Dict, Any, Union
from dataclasses import dataclass
from enum import Enum

class Status(Enum):
    """Status enum for tasks"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"

@dataclass
class User:
    """User data type"""
    id: int
    username: str
    email: str
    age: Optional[int] = None
    phone: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert User to dictionary"""
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'age': self.age,
            'phone': self.phone
        }

@dataclass
class Task:
    """Task data type"""
    id: int
    title: str
    description: Optional[str] = None
    status: Status = Status.PENDING
    user_id: Optional[int] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert Task to dictionary"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'status': self.status.value,
            'user_id': self.user_id
        }

@dataclass
class Result:
    """Result data type for operations"""
    success: bool
    data: Optional[Any] = None
    error: Optional[str] = None
    message: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert Result to dictionary"""
        return {
            'success': self.success,
            'data': self.data,
            'error': self.error,
            'message': self.message
        }

@dataclass
class Config:
    """Configuration data type"""
    debug: bool = False
    log_level: str = "INFO"
    database_url: Optional[str] = None
    api_key: Optional[str] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert Config to dictionary"""
        return {
            'debug': self.debug,
            'log_level': self.log_level,
            'database_url': self.database_url,
            'api_key': '***' if self.api_key else None
        }

# Type aliases
JSON = Dict[str, Any]
DataFrame = Any  # Placeholder for pandas DataFrame
"""
Core managers.
"""

from .base import BaseManager
from .soft_delete import (
    AllObjectsManager,
    SoftDeleteManager,
)

__all__ = [
    "BaseManager",
    "SoftDeleteManager",
    "AllObjectsManager",
]

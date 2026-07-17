"""
Base permission classes.

SmartChild Product.

Defines the base interface for all project permissions.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class BasePermission(ABC):
    """
    Base permission interface.

    All project permission classes should inherit from this class.
    """

    message: str = "Permission denied."

    @abstractmethod
    def has_permission(self, user: Any, obj: Any | None = None) -> bool:
        """
        Check whether the user has permission.

        Args:
            user: Current user.
            obj: Optional target object.

        Returns:
            True if access is allowed, otherwise False.
        """
        raise NotImplementedError

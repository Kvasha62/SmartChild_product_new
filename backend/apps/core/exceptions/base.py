"""
Base exceptions.

SmartChild Product.
"""

from __future__ import annotations


class CoreError(Exception):
    """
    Base exception for the entire project.
    """


class ValidationError(CoreError):
    """
    Business validation error.
    """


class ObjectNotFoundError(CoreError):
    """
    Requested object does not exist.
    """


class PermissionDeniedError(CoreError):
    """
    Permission denied.
    """


class ConflictError(CoreError):
    """
    Resource conflict.
    """

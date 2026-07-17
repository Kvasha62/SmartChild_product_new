"""
Soft delete manager.

SmartChild Product.
"""

from __future__ import annotations

from apps.core.querysets import SoftDeleteQuerySet

from .base import BaseManager


class SoftDeleteManager(BaseManager.from_queryset(SoftDeleteQuerySet)):
    """
    Default manager for soft deleted models.

    Returns only active objects.
    """

    def get_queryset(self):
        return super().get_queryset().alive()


class AllObjectsManager(BaseManager.from_queryset(SoftDeleteQuerySet)):
    """
    Manager returning all objects,
    including soft deleted ones.
    """

    pass

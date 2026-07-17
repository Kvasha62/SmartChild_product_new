"""
Soft delete QuerySet.

SmartChild Product.
"""

from __future__ import annotations

from django.utils import timezone

from .base import BaseQuerySet


class SoftDeleteQuerySet(BaseQuerySet):
    """
    QuerySet for soft deleted models.
    """

    def alive(self):
        return self.filter(deleted_at__isnull=True)

    def deleted(self):
        return self.filter(deleted_at__isnull=False)

    def with_deleted(self):
        return self.all()

    def hard_delete(self):
        return super().delete()

    def soft_delete(self):
        return self.update(deleted_at=timezone.now())

    def restore(self):
        return self.update(deleted_at=None)

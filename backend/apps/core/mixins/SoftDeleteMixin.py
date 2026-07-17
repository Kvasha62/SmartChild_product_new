"""
Soft delete model mixin.

SmartChild Product

Provides soft deletion support.
"""

from __future__ import annotations

from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from apps.core.managers import (
    AllObjectsManager,
    SoftDeleteManager,
)


class SoftDeleteModel(models.Model):
    """
    Abstract mixin providing soft deletion support.

    Responsibilities
    ----------------
    • deleted_at

    Soft deletion managers and querysets are implemented
    separately.
    """

    objects = SoftDeleteManager()
    all_objects = AllObjectsManager()

    deleted_at = models.DateTimeField(
        verbose_name=_("Deleted at"),
        null=True,
        blank=True,
        db_index=True,
        help_text=_("Timestamp when the object was soft deleted."),
    )

    class Meta:
        abstract = True

    @property
    def is_deleted(self) -> bool:
        """
        Return True if the object is soft deleted.
        """
        return self.deleted_at is not None

    def soft_delete(self) -> None:
        """
        Mark object as deleted.
        """
        if self.deleted_at is None:
            self.deleted_at = timezone.now()
            self.save(update_fields=["deleted_at"])

    def restore(self) -> None:
        """
        Restore previously deleted object.
        """
        if self.deleted_at is not None:
            self.deleted_at = None
            self.save(update_fields=["deleted_at"])

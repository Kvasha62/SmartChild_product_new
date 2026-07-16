"""
Базовые модели SmartChild Product.
"""

import uuid

from django.db import models

from .managers import AllObjectsManager, SoftDeleteManager


class TimeStampedModel(models.Model):
    """
    Добавляет даты создания и изменения.
    """

    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        abstract = True


class UUIDModel(models.Model):
    """
    Добавляет UUID.
    """

    uuid = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
    )

    class Meta:
        abstract = True


class SoftDeleteModel(models.Model):
    """
    Базовая модель с мягким удалением.
    """

    is_deleted = models.BooleanField(
        default=False,
        db_index=True,
    )

    objects = SoftDeleteManager()
    all_objects = AllObjectsManager()

    class Meta:
        abstract = True

    def soft_delete(self):
        self.is_deleted = True
        self.save(update_fields=["is_deleted"])

    def restore(self):
        self.is_deleted = False
        self.save(update_fields=["is_deleted"])


class BaseModel(
    UUIDModel,
    TimeStampedModel,
    SoftDeleteModel,
):
    """
    Общая базовая модель проекта.
    """

    class Meta:
        abstract = True
"""
Менеджеры моделей проекта.
"""

from django.db import models

from .querysets import SoftDeleteQuerySet


class SoftDeleteManager(models.Manager):
    """
    Менеджер, возвращающий только активные записи.
    """

    def get_queryset(self):
        return SoftDeleteQuerySet(self.model, using=self._db).active()


class AllObjectsManager(models.Manager):
    """
    Менеджер, возвращающий все записи.
    """

    def get_queryset(self):
        return SoftDeleteQuerySet(self.model, using=self._db)
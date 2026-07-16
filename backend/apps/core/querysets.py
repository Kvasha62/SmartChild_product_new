"""
Кастомные QuerySet для проекта SmartChild.
"""

from django.db import models


class SoftDeleteQuerySet(models.QuerySet):
    """
    QuerySet с поддержкой мягкого удаления.
    """

    def active(self):
        """
        Только активные записи.
        """
        return self.filter(is_deleted=False)

    def deleted(self):
        """
        Только удаленные записи.
        """
        return self.filter(is_deleted=True)

    def soft_delete(self):
        """
        Помечает записи как удаленные.
        """
        return self.update(is_deleted=True)

    def restore(self):
        """
        Восстанавливает записи.
        """
        return self.update(is_deleted=False)
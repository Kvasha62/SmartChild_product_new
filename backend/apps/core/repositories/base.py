"""
Base repository.

SmartChild Product.

Write access layer.
"""

from __future__ import annotations

from django.db import models


class BaseRepository:
    """
    Base repository.

    Encapsulates write operations.
    """

    model: type[models.Model] | None = None

    @classmethod
    def create(cls, **kwargs):
        if cls.model is None:
            raise NotImplementedError("Repository model is not defined.")

        return cls.model.objects.create(**kwargs)

    @classmethod
    def update(cls, instance, **kwargs):
        """
        Update object.
        """
        for key, value in kwargs.items():
            setattr(instance, key, value)

        instance.save()

        return instance

    @classmethod
    def delete(cls, instance):
        """
        Delete object.
        """
        instance.delete()

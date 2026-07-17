"""
Base selector.

SmartChild Product.

Read-only access layer.
"""

from __future__ import annotations

from django.db import models


class BaseSelector:
    """
    Base selector.

    Read-only database operations.

    Child selectors should define:

        model = Article
    """

    model: type[models.Model] | None = None

    @classmethod
    def queryset(cls):
        """
        Return default queryset.
        """
        if cls.model is None:
            raise NotImplementedError("Selector model is not defined.")

        return cls.model.objects.all()

    @classmethod
    def get(cls, **filters):
        """
        Return single object.
        """
        return cls.queryset().get(**filters)

    @classmethod
    def filter(cls, **filters):
        """
        Return filtered queryset.
        """
        return cls.queryset().filter(**filters)

    @classmethod
    def all(cls):
        """
        Return all objects.
        """
        return cls.queryset()

    @classmethod
    def exists(cls, **filters):
        """
        Check object existence.
        """
        return cls.queryset().filter(**filters).exists()

    @classmethod
    def count(cls):
        """
        Return object count.
        """
        return cls.queryset().count()

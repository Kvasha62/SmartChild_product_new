"""
Base manager.

SmartChild Product.

Base manager used by all project models.
"""

from __future__ import annotations

from django.db import models

from apps.core.querysets import BaseQuerySet


class BaseManager(models.Manager.from_queryset(BaseQuerySet)):
    """
    Base manager.

    Provides the project's default manager.

    Business logic must not be placed here.
    """

    use_in_migrations = True

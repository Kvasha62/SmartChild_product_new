"""
Base QuerySet.

SmartChild Product.

Provides a common base QuerySet for all project models.
"""

from __future__ import annotations

from django.db import models


class BaseQuerySet(models.QuerySet):
    """
    Base QuerySet.

    All project querysets should inherit from this class.

    Common functionality may be added here in the future.
    """

    pass

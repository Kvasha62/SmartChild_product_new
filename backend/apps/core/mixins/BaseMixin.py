"""
Base model.

SmartChild Product

Base abstract model inherited by every persistent model.
Contains only universal fields shared by all database models.
"""

from __future__ import annotations

from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _


class BaseModel(models.Model):
    """
    Base abstract model.

    Responsibilities
    ----------------
    • created_at
    • updated_at

    The primary key is provided globally through
    DEFAULT_AUTO_FIELD in Django settings.
    """

    created_at = models.DateTimeField(
        verbose_name=_("Created at"),
        default=timezone.now,
        editable=False,
        db_index=True,
        help_text=_("Object creation date."),
    )

    updated_at = models.DateTimeField(
        verbose_name=_("Updated at"),
        auto_now=True,
        db_index=True,
        help_text=_("Last modification date."),
    )

    class Meta:
        abstract = True

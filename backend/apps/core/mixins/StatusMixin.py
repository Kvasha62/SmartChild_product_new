"""
Status model mixin.

SmartChild Product

Adds object status support.
"""

from __future__ import annotations

from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.choices import Status


class StatusModel(models.Model):
    """
    Abstract mixin that adds object status.

    Responsibilities
    ----------------
    • status

    Business logic related to publication should be implemented
    in PublishModel and related services.
    """

    status = models.CharField(
        verbose_name=_("Status"),
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT,
        db_index=True,
        help_text=_("Current object status."),
    )

    class Meta:
        abstract = True

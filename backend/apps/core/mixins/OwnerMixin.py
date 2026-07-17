"""
Owner model mixin.

SmartChild Product

Provides ownership support for models.
"""

from __future__ import annotations

from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _


class OwnerModel(models.Model):
    """
    Adds an owner (creator) to a model.

    Responsibilities
    ----------------
    • owner

    Stores the user responsible for creating the object.
    """

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name=_("Owner"),
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="%(app_label)s_%(class)s_objects",
        help_text=_("User who owns this object."),
    )

    class Meta:
        abstract = True

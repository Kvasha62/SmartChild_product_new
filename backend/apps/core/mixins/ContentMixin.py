"""
Content model mixin.

SmartChild Product

Provides textual content support.
"""

from __future__ import annotations

from django.db import models
from django.utils.translation import gettext_lazy as _


class ContentModel(models.Model):
    """
    Abstract mixin that adds textual content.

    Responsibilities
    ----------------
    • content

    This mixin stores only the main content.
    Formatting, sanitizing and rendering are handled elsewhere.
    """

    content = models.TextField(
        verbose_name=_("Content"),
        blank=True,
        default="",
        help_text=_("Main textual content."),
    )

    class Meta:
        abstract = True

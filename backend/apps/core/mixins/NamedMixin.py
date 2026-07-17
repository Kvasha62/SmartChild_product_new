"""
Named model mixin.

SmartChild Product

Provides a human-readable title for a model.
"""

from __future__ import annotations

from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.constants import TITLE_MAX_LENGTH


class NamedModel(models.Model):
    """
    Abstract mixin that adds a human-readable title.

    Responsibilities
    ----------------
    • title

    This mixin intentionally contains only the title field.
    Any additional functionality (slug, SEO, content, etc.)
    should be implemented in dedicated mixins.
    """

    title = models.CharField(
        verbose_name=_("Title"),
        max_length=TITLE_MAX_LENGTH,
        db_index=True,
        help_text=_("Human-readable object title."),
    )

    class Meta:
        abstract = True

    def __str__(self) -> str:
        """
        Return object title.
        """
        return self.title

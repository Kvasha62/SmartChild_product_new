"""
Slug model mixin.

SmartChild Product

Provides a unique URL slug for models.
"""

from __future__ import annotations

from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.constants import SLUG_MAX_LENGTH
from apps.core.validators.slug import validate_slug


class SlugModel(models.Model):
    """
    Abstract mixin that adds a unique URL slug.

    Responsibilities
    ----------------
    • slug

    Automatic slug generation is performed by SlugService.
    This mixin stores only the field.
    """

    slug = models.SlugField(
        verbose_name=_("Slug"),
        max_length=SLUG_MAX_LENGTH,
        unique=True,
        db_index=True,
        validators=[validate_slug],
        help_text=_("Unique URL identifier."),
    )

    class Meta:
        abstract = True

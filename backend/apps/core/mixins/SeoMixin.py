"""
SEO model mixin.

SmartChild Product

Provides SEO metadata for models.
"""

from __future__ import annotations

from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.constants import (
    SEO_DESCRIPTION_MAX_LENGTH,
    SEO_TITLE_MAX_LENGTH,
)


class SEOModel(models.Model):
    """
    Abstract mixin providing SEO metadata.

    Responsibilities
    ----------------
    • seo_title
    • seo_description

    Social metadata (OpenGraph, Twitter Cards, Schema.org, etc.)
    should be implemented at the CMS layer.
    """

    seo_title = models.CharField(
        verbose_name=_("SEO title"),
        max_length=SEO_TITLE_MAX_LENGTH,
        blank=True,
        default="",
        help_text=_("Custom HTML <title> value."),
    )

    seo_description = models.CharField(
        verbose_name=_("SEO description"),
        max_length=SEO_DESCRIPTION_MAX_LENGTH,
        blank=True,
        default="",
        help_text=_("Meta description for search engines."),
    )

    class Meta:
        abstract = True

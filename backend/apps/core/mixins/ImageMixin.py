"""
Image model mixin.

SmartChild Product

Provides image support for models.
"""

from __future__ import annotations

from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.constants import IMAGE_UPLOAD_PATH
from apps.core.validators.image import validate_image


class ImageModel(models.Model):
    """
    Abstract mixin that adds an image.

    Responsibilities
    ----------------
    • image
    • image_alt

    Image processing (resize, thumbnails, optimization, WebP, etc.)
    is intentionally NOT implemented here.
    """

    image = models.ImageField(
        verbose_name=_("Image"),
        upload_to=IMAGE_UPLOAD_PATH,
        blank=True,
        null=True,
        validators=[validate_image],
        help_text=_("Primary image."),
    )

    image_alt = models.CharField(
        verbose_name=_("Alternative text"),
        max_length=255,
        blank=True,
        default="",
        help_text=_("Alternative text for accessibility and SEO."),
    )

    class Meta:
        abstract = True

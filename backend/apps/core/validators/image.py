"""
Image validators.

SmartChild Product.
"""

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

ALLOWED_IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
}


def validate_image(image) -> None:
    """
    Validate uploaded image.
    """
    if image is None:
        return

    name = image.name.lower()

    if not any(name.endswith(ext) for ext in ALLOWED_IMAGE_EXTENSIONS):
        raise ValidationError(_("Unsupported image format."))

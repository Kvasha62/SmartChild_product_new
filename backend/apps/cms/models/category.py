"""
Category model.

SmartChild Product
"""

from django.db import models

from apps.core.models import NamedModel


class Category(NamedModel):
    """
    Категория статей.
    """

    sort_order = models.PositiveIntegerField(
        "Sort order",
        default=0,
        db_index=True,
    )

    class Meta:
        ordering = ("sort_order", "title")

        verbose_name = "Category"
        verbose_name_plural = "Categories"

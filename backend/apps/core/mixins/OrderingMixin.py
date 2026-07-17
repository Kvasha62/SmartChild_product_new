"""
Ordering model mixin.

SmartChild Product

Provides manual ordering support for models.
"""

from __future__ import annotations

from django.db import models
from django.utils.translation import gettext_lazy as _


class OrderingModel(models.Model):
    """
    Abstract mixin that adds manual ordering.

    Responsibilities
    ----------------
    • order

    Allows objects to be sorted manually.
    """

    order = models.PositiveSmallIntegerField(
        verbose_name=_("Order"),
        default=0,
        db_index=True,
        help_text=_("Manual ordering position."),
    )

    class Meta:
        abstract = True
        ordering = ("order",)

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}(pk={self.pk}, order={self.order})>"

"""
Tag model.
"""

from django.db import models

from apps.core.models import BaseModel


class Tag(BaseModel):
    """
    Тег статьи.
    """

    title = models.CharField(
        "Title",
        max_length=100,
        unique=True,
        db_index=True,
    )

    class Meta:
        ordering = ("title",)

        verbose_name = "Tag"
        verbose_name_plural = "Tags"

    def __str__(self) -> str:
        return self.title

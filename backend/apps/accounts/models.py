"""
Модели приложения Accounts.

SmartChild Product
"""

from django.contrib.auth.models import AbstractUser
from django.db import models

from .choices import UserRole
from .managers import CustomUserManager


class User(AbstractUser):
    """
    Пользователь платформы SmartChild.
    """

    email = models.EmailField(
        "Email",
        unique=True,
    )

    role = models.CharField(
        "Role",
        max_length=20,
        choices=UserRole.choices,
        default=UserRole.STUDENT,
    )

    is_verified = models.BooleanField(
        "Verified",
        default=False,
    )

    created_at = models.DateTimeField(
        "Created",
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        "Updated",
        auto_now=True,
    )

    objects = CustomUserManager()

    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"
        ordering = ("username",)
        indexes = [
            models.Index(fields=["email"]),
            models.Index(fields=["role"]),
        ]

    def __str__(self) -> str:
        return self.username

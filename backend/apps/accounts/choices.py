"""
Перечисления приложения Accounts.
"""

from django.db.models import TextChoices


class UserRole(TextChoices):
    """
    Роли пользователей платформы.
    """

    STUDENT = "student", "Student"

    PARENT = "parent", "Parent"

    TEACHER = "teacher", "Teacher"

    EDITOR = "editor", "Editor"

    MODERATOR = "moderator", "Moderator"

    ADMIN = "admin", "Administrator"

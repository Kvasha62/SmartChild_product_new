"""
Core application configuration.

SmartChild Product
"""

from django.apps import AppConfig


class CoreConfig(AppConfig):
    """
    Конфигурация приложения Core.

    Core содержит техническое ядро проекта:
    - базовые модели;
    - миксины;
    - общие сервисы;
    - утилиты;
    - системные проверки.
    """

    default_auto_field = "django.db.models.BigAutoField"

    name = "apps.core"

    verbose_name = "Core"

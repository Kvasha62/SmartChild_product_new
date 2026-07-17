"""
Accounts application configuration.

SmartChild Product
"""

from django.apps import AppConfig


class AccountsConfig(AppConfig):
    """
    Конфигурация приложения Accounts.
    """

    default_auto_field = "django.db.models.BigAutoField"

    name = "apps.accounts"

    verbose_name = "Accounts"

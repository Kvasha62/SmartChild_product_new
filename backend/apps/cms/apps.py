"""
CMS application configuration.

SmartChild Product
"""

from django.apps import AppConfig


class CMSConfig(AppConfig):
    """
    Конфигурация приложения CMS.
    """

    default_auto_field = "django.db.models.BigAutoField"

    name = "apps.cms"

    verbose_name = "CMS"

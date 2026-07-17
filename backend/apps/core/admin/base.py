"""
Base admin.

SmartChild Product.
"""

from django.contrib import admin


class BaseAdmin(admin.ModelAdmin):
    """
    Base ModelAdmin for the project.
    """

    save_on_top = True

    list_per_page = 50

    ordering = ("-id",)

    actions_on_top = True

    actions_on_bottom = True

    empty_value_display = "—"

    date_hierarchy = None

    search_help_text = "Введите поисковый запрос."

"""
Admin inlines.

SmartChild Product.
"""

from django.contrib import admin


class BaseInline(admin.TabularInline):
    extra = 0

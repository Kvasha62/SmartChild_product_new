"""
Admin actions.

SmartChild Product.
"""

from django.contrib import messages


def mark_as_active(modeladmin, request, queryset):
    updated = queryset.update(is_active=True)

    modeladmin.message_user(
        request,
        f"{updated} object(s) activated.",
        messages.SUCCESS,
    )


mark_as_active.short_description = "Activate selected objects"

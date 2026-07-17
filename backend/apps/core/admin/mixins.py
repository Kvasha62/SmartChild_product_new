"""
Admin mixins.

SmartChild Product.
"""


class ReadOnlyFieldsMixin:
    readonly_fields = (
        "created_at",
        "updated_at",
    )


class TimestampAdminMixin:
    list_display = (
        "created_at",
        "updated_at",
    )


class SlugAdminMixin:
    prepopulated_fields = {
        "slug": ("title",),
    }

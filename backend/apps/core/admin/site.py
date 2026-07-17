"""
Admin site configuration.

SmartChild Product.
"""

from django.contrib.admin import AdminSite


class SmartChildAdminSite(AdminSite):
    site_header = "SmartChild"

    site_title = "SmartChild"

    index_title = "Administration"

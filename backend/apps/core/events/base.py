"""
Domain events.

SmartChild Product.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from django.utils import timezone


@dataclass(slots=True)
class DomainEvent:
    """
    Base domain event.
    """

    occurred_at: datetime = timezone.now()

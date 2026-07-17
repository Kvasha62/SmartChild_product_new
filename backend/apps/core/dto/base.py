"""
Base DTO.

SmartChild Product.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class BaseDTO:
    """
    Base Data Transfer Object.

    Marker class for all DTOs.
    """

    pass

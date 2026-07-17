"""
Project choices.

Contains only enums and Django Choices classes.

Nothing from models, mixins, managers or services
may be imported here.
"""

from .status import Status

__all__ = [
    "Status",
]

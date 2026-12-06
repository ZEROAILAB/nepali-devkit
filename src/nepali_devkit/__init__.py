"""Utilities for Nepali-language software."""

from .digits import to_ascii_digits, to_nepali_digits
from .unicode import contains_devanagari, normalize_nepali_text

__version__ = "0.1.0"

__all__ = [
    "to_ascii_digits",
    "to_nepali_digits",
    "contains_devanagari",
    "normalize_nepali_text",
]

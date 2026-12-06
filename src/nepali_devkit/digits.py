"""Conversion utilities for Nepali and ASCII digits."""

NEPALI_DIGITS = "०१२३४५६७८९"
ASCII_DIGITS = "0123456789"

_TO_NEPALI = str.maketrans(ASCII_DIGITS, NEPALI_DIGITS)
_TO_ASCII = str.maketrans(NEPALI_DIGITS, ASCII_DIGITS)


def to_nepali_digits(text: str) -> str:
    """Convert ASCII digits to Devanagari digits."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return text.translate(_TO_NEPALI)


def to_ascii_digits(text: str) -> str:
    """Convert Devanagari digits to ASCII digits."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return text.translate(_TO_ASCII)

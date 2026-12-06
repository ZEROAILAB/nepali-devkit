"""Unicode utilities for Nepali-language text."""

import unicodedata

VALID_NORMALIZATION_FORMS = {"NFC", "NFD", "NFKC", "NFKD"}


def normalize_nepali_text(text: str, form: str = "NFC") -> str:
    """Normalize text using a standard Unicode normalization form."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    if form not in VALID_NORMALIZATION_FORMS:
        raise ValueError(
            "form must be one of NFC, NFD, NFKC, or NFKD"
        )

    return unicodedata.normalize(form, text)


def contains_devanagari(text: str) -> bool:
    """Check whether text contains a character in U+0900–U+097F.

    This detects characters in the Devanagari Unicode block.
    It does not identify the language as Nepali.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    return any("\u0900" <= char <= "\u097f" for char in text)

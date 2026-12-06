import unittest

from nepali_devkit.unicode import (
    contains_devanagari,
    normalize_nepali_text,
)


class TestUnicodeUtilities(unittest.TestCase):

    def test_detects_devanagari(self):
        self.assertTrue(contains_devanagari("नमस्ते"))

    def test_rejects_latin_only_text(self):
        self.assertFalse(contains_devanagari("Hello Nepal"))

    def test_detects_devanagari_inside_mixed_text(self):
        self.assertTrue(contains_devanagari("Hello नमस्ते"))

    def test_normalization(self):
        text = "नेपाल"
        self.assertEqual(normalize_nepali_text(text), text)

    def test_invalid_normalization_form(self):
        with self.assertRaises(ValueError):
            normalize_nepali_text("नेपाल", "INVALID")


if __name__ == "__main__":
    unittest.main()

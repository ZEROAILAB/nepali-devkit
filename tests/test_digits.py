import unittest

from nepali_devkit.digits import to_ascii_digits, to_nepali_digits


class TestDigitConversion(unittest.TestCase):

    def test_ascii_to_nepali(self):
        self.assertEqual(to_nepali_digits("2083"), "२०८३")

    def test_nepali_to_ascii(self):
        self.assertEqual(to_ascii_digits("२०८३"), "2083")

    def test_preserves_punctuation(self):
        self.assertEqual(
            to_nepali_digits("NPR 1,250.50"),
            "NPR १,२५०.५०"
        )

    def test_round_trip(self):
        original = "Nepal 2026/12"
        self.assertEqual(
            to_ascii_digits(to_nepali_digits(original)),
            original
        )

    def test_rejects_non_string(self):
        with self.assertRaises(TypeError):
            to_nepali_digits(123)


if __name__ == "__main__":
    unittest.main()

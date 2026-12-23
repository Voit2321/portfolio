"""Запуск тестів:  python -m unittest"""
import unittest

from contrast import check, contrast_ratio, hex_to_rgb


class ContrastTests(unittest.TestCase):
    def test_black_on_white_is_maximum(self):
        self.assertAlmostEqual(contrast_ratio("#000000", "#ffffff"), 21)

    def test_same_colors_are_minimum(self):
        self.assertAlmostEqual(contrast_ratio("#336699", "#336699"), 1)

    def test_order_does_not_matter(self):
        self.assertEqual(contrast_ratio("#123456", "#fff"), contrast_ratio("#fff", "#123456"))

    def test_short_format(self):
        self.assertEqual(hex_to_rgb("#fff"), (255, 255, 255))

    def test_wrong_color(self):
        with self.assertRaises(ValueError):
            hex_to_rgb("червоний")

    def test_border_value(self):
        self.assertTrue(check(4.5)["AA, звичайний текст (4.5)"])
        self.assertFalse(check(4.49)["AA, звичайний текст (4.5)"])


if __name__ == "__main__":
    unittest.main()

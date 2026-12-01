import unittest
from grades import summarize


class GradeInputTests(unittest.TestCase):
    def test_single(self):
        self.assertEqual(summarize("7"), (7, False))

    def test_several(self):
        self.assertEqual(summarize(" 4  8 "), (6, True))

    def test_empty(self):
        with self.assertRaises(ValueError):
            summarize("  ")

    def test_invalid(self):
        for value in ["8 x", "nan", "inf", "11", "-1"]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                summarize(value)

    def test_scale_limits(self):
        self.assertEqual(summarize("0 10", 5), (5, False))

    def test_invalid_word_explains_how_to_enter_grades(self):
        with self.assertRaisesRegex(ValueError, "^Введите оценки числами через пробел$"):
            summarize("8 пять")

    def test_decimal_grade(self):
        self.assertEqual(summarize("6.5 7"), (6.75, True))

    def test_invalid_threshold(self):
        for threshold in [-1, 11, float("nan")]:
            with self.subTest(threshold=threshold), self.assertRaises(ValueError):
                summarize("8", threshold)

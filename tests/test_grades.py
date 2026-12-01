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

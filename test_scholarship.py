import unittest
from scholarship import scholarship


class ThresholdTests(unittest.TestCase):
    def test_tiers(self):
        for score, expected in [(0, 0), (6.99, 0), (7, 100), (8.99, 100), (9, 200), (10, 200)]:
            with self.subTest(score=score):
                self.assertEqual(scholarship(score), expected)

    def test_invalid(self):
        for score in (-0.1, 10.1, float("nan")):
            with self.assertRaises(ValueError):
                scholarship(score)

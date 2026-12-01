import unittest
import main


class GradesTests(unittest.TestCase):
    def test_add_boundaries(self):
        grades = []
        self.assertIs(main.add_grade(grades, 0), grades)
        main.add_grade(grades, 10)
        self.assertEqual(grades, [0, 10])

    def test_reject_outside_scale(self):
        grades = [5]
        for x in [-0.1, 10.1]:
            with self.assertRaises(ValueError):
                main.add_grade(grades, x)
        self.assertEqual(grades, [5])

    def test_statistics(self):
        grades = [3, 4, 8]
        self.assertEqual(main.average(grades), 5)
        self.assertEqual(main.min_grade(grades), 3)
        self.assertEqual(main.max_grade(grades), 8)
        self.assertEqual(main.count_below(grades, 4), 1)

    def test_empty(self):
        for function in [main.average, main.max_grade, main.min_grade]:
            with self.assertRaises(ValueError):
                function([])
        self.assertEqual(main.count_below([], 4), 0)

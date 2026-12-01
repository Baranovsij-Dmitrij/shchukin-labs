import unittest
import main


class PasswordTests(unittest.TestCase):
    def test_length(self):
        self.assertTrue(main.is_long_enough("a" * 8))
        self.assertFalse(main.is_long_enough("a" * 7))

    def test_custom_length(self):
        self.assertTrue(main.is_long_enough("abc", 3))

    def test_digit(self):
        self.assertTrue(main.has_digit("abc0"))
        self.assertFalse(main.has_digit("abc"))

    def test_cases(self):
        self.assertTrue(main.has_upper_and_lower("Яя"))
        self.assertFalse(main.has_upper_and_lower("123"))
        self.assertFalse(main.has_upper_and_lower("ONLYUPPER"))

    def test_strength(self):
        self.assertTrue(main.is_strong("Test1234"))
        for password in ["", "Test123", "test1234", "TEST1234", "TestWord"]:
            self.assertFalse(main.is_strong(password))

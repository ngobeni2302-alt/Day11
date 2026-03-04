import unittest
from io import StringIO
import sys
import practice_set   # make sure your file is named practice_set.py


class TestPracticeSet(unittest.TestCase):

    # ----------------------------
    # Helper for capturing prints
    # ----------------------------
    def capture_output(self, func, *args):
        captured = StringIO()
        sys.stdout = captured
        func(*args)
        sys.stdout = sys.__stdout__
        return captured.getvalue().strip().split("\n")


    # ============================================================
    # Question 1 Tests
    # ============================================================

    def test_pseudo_range_start_end(self):
        output = self.capture_output(practice_set.pseudo_range_start_end, 3, 6)
        self.assertEqual(output, ["3", "4", "5", "6"])

    def test_pseudo_range_even_only(self):
        output = self.capture_output(practice_set.pseudo_range_even_only, 6)
        self.assertEqual(output, ["2", "4", "6"])


    # ============================================================
    # Question 2 Tests
    # ============================================================

    def test_sum_is_divisible_by_five_true(self):
        # 1+2+3+4+5 = 15
        self.assertTrue(practice_set.sum_is_divisible_by_five(5))

    def test_sum_is_divisible_by_five_false(self):
        self.assertFalse(practice_set.sum_is_divisible_by_five(4))

    def test_sum_is_greater_than_100_true(self):
        self.assertTrue(practice_set.sum_is_greater_than_100(20))

    def test_sum_is_greater_than_100_false(self):
        self.assertFalse(practice_set.sum_is_greater_than_100(10))


    # ============================================================
    # Question 3 Tests
    # ============================================================

    def test_countdown_odd(self):
        output = self.capture_output(practice_set.countdown_odd, 7)
        self.assertEqual(output, ["7", "5", "3", "1"])

    def test_countdown_by_two(self):
        output = self.capture_output(practice_set.countdown_by_two, 6)
        self.assertEqual(output, ["6", "4", "2", "0"])


    # ============================================================
    # Question 4 Tests
    # ============================================================

    def test_check_username_invalid_empty(self):
        self.assertEqual(practice_set.check_username(""), "Invalid")

    def test_check_username_invalid_space(self):
        self.assertEqual(practice_set.check_username("john doe"), "Invalid")

    def test_check_username_too_short(self):
        self.assertEqual(practice_set.check_username("abc"), "Too Short")

    def test_check_username_valid(self):
        self.assertEqual(practice_set.check_username("john123"), "Valid")

    def test_check_pin_invalid_letters(self):
        self.assertEqual(practice_set.check_pin("12a4"), "Invalid")

    def test_check_pin_invalid_length(self):
        self.assertEqual(practice_set.check_pin("123"), "Invalid")

    def test_check_pin_valid(self):
        self.assertEqual(practice_set.check_pin("1234"), "Valid")


    # ============================================================
    # Question 5 Tests
    # ============================================================

    def test_reverse_letters(self):
        result = practice_set.reverse_letters("Hello world")
        self.assertEqual(result, "dlrow olleH")

    def test_reverse_each_word(self):
        result = practice_set.reverse_each_word("Hello world")
        self.assertEqual(result, "olleH dlrow")


    # ============================================================
    # Meta Tests (Test the Tests)
    # ============================================================

    def test_functions_exist(self):
        functions = [
            "pseudo_range_start_end",
            "pseudo_range_even_only",
            "sum_is_divisible_by_five",
            "sum_is_greater_than_100",
            "countdown_odd",
            "countdown_by_two",
            "check_username",
            "check_pin",
            "reverse_letters",
            "reverse_each_word",
        ]

        for func in functions:
            self.assertTrue(callable(getattr(practice_set, func, None)))


if __name__ == "__main__":
    unittest.main()
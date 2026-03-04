# Day11
"Overall Syntax Test"
"""
PRACTICE SET
2 Similar Questions For Each Original Question
DO NOT WRITE ANSWERS ABOVE THE FUNCTION DEFINITIONS.
Implement your solutions inside each function.
"""


# ============================================================
# Question 1 Type – Loop Printing
# ============================================================

def pseudo_range_start_end(start: int, end: int):
    """
    Print numbers from start to end (inclusive),
    each on a new line.

    Example:
    start=3, end=6
    Output:
    3
    4
    5
    6
    """
    pass


def pseudo_range_even_only(n: int):
    """
    Print numbers from 1 to n (inclusive),
    but ONLY print even numbers.

    Example:
    n=6
    Output:
    2
    4
    6
    """
    pass


# ============================================================
# Question 2 Type – Sum + Boolean Return
# ============================================================

def sum_is_divisible_by_five(n: int) -> bool:
    """
    Compute the sum of numbers from 1 to n.

    Return True if the total is divisible by 5.
    Otherwise return False.
    """
    pass


def sum_is_greater_than_100(n: int) -> bool:
    """
    Compute the sum of numbers from 1 to n.

    Return True if the total is greater than 100.
    Otherwise return False.
    """
    pass


# ============================================================
# Question 3 Type – Countdown Loops
# ============================================================

def countdown_odd(n: int):
    """
    Print all odd numbers from n down to 1 (inclusive).
    Each number on its own line.

    Example:
    n=7
    Output:
    7
    5
    3
    1
    """
    pass


def countdown_by_two(n: int):
    """
    Print numbers from n down to 0,
    decreasing by 2 each iteration.

    Each number on its own line.

    Example:
    n=6
    Output:
    6
    4
    2
    0
    """
    pass


# ============================================================
# Question 4 Type – Validation Logic
# ============================================================

def check_username(username: str) -> str:
    """
    Rules:

    - If empty → "Invalid"
    - If contains spaces → "Invalid"
    - If length < 4 → "Too Short"
    - Otherwise → "Valid"
    """
    pass


def check_pin(pin: str) -> str:
    """
    Rules:

    - Must contain only digits
    - Must be exactly 4 characters long
    - If either condition fails → "Invalid"
    - Otherwise → "Valid"
    """
    pass


# ============================================================
# Question 5 Type – String Reversal
# ============================================================

def reverse_letters(sentence: str) -> str:
    """
    Reverse ALL letters in the sentence.
    (Do NOT reverse word order separately.)

    Example:
    "Hello world"
    → "dlrow olleH"
    """
    pass


def reverse_each_word(sentence: str) -> str:
    """
    Keep word order the same,
    but reverse letters inside each word.

    Example:
    "Hello world"
    → "olleH dlrow"
    """
    pass
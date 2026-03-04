def pseudo_range_start_end(start: int, end: int):
    """
    Print numbers from start to end (inclusive),
    each on a new line.
    """
    for i in range(start, end + 1):
        print(i)

def pseudo_range_even_only(n: int):
    """
    Print numbers from 1 to n (inclusive),
    but ONLY print even numbers.
    """
    for i in range(1, n + 1):
        if i % 2 == 0:
            print(i)

def sum_is_divisible_by_five(n: int) -> bool:
    """
    Compute the sum of numbers from 1 to n.

    Return True if the total is divisible by 5.
    Otherwise return False.
    """
    total = 0
    for i in range(1, n):
        total += i
    if total % 5 == 0:
        return True
    else:
        return False

def sum_is_greater_than_100(n: int) -> bool:
    """
    Compute the sum of numbers from 1 to n.

    Return True if the total is greater than 100.
    Otherwise return False.
    """
    total = 0
    for i in range(1, n):
        total += i
    if total >= 100:
        return True
    else:
        return False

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
    for i in range(n, 0, -1):
        if i % 2 != 0:
            print(i) 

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
    for i in range(n, -1, -2):
        print(i)

def check_username(username: str) -> str:
    """
    Rules:

    - If empty → "Invalid"
    - If contains spaces → "Invalid"
    - If length < 4 → "Too Short"
    - Otherwise → "Valid"
    """
    for i in username:
        if i.isspace():
            return "Invalid"
    if len(username) == 0:
        return "Invalid"
    elif len(username) < 4:
        return "Too Short"
    else:
        return "Valid"

def check_pin(pin: str) -> str:
    """
    Rules:

    - Must contain only digits
    - Must be exactly 4 characters long
    - If either condition fails → "Invalid"
    - Otherwise → "Valid"
    """
    if len(pin) == 4 and pin.isdigit():
        return "Valid"
    else:
        return "Invalid"
    
def reverse_letters(sentence: str) -> str:
    """
    Reverse ALL letters in the sentence.
    (Do NOT reverse word order separately.)

    Example:
    "Hello world"
    → "dlrow olleH"
    """
    return sentence[::-1]

def reverse_each_word(sentence: str) -> str:
    """
    Keep word order the same,
    but reverse letters inside each word.

    Example:
    "Hello world"
    → "olleH dlrow"
    """
    words = sentence.split()
    reversed_words = [word[::-1] for word in words]
    return " ".join(reversed_words)

def reverse_string(s: str) -> str:
    """
    Reverses the given string.
    """
    return s[::-1]


def count_vowels(s: str) -> int:
    """
    Counts the number of vowels in the provided string.
    """
    vowels = {"a", "e", "i", "o", "u"}
    return sum(1 for char in s.lower() if char in vowels)


def truncate_string(s: str) -> str:
    """
    Truncates a string to a maximum length of 10, appending '...' 
    if the string was shortened.
    """
    if len(s) <= 10:
        return s
    
    return s[:7] + "..."


def evaluate_expression(expression: str) -> str:
    """
    Evaluates a mathematical expression from a string and returns the string result.
    """
    return str(eval(expression))

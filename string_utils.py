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
    return sum(1 for char in s if char in vowels)


def truncate_string(s: str, length: int) -> str:
    """
    Truncates a string to a specified maximum length, appending '...' 
    if the string was shortened.
    """
    if len(s) <= length:
        return s
    
    return s[:length - 3] + "..."

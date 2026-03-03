# Demo Text Utils

This repository contains a simple collection of string manipulation utilities. It is primarily used for demonstration purposes, specifically to showcase the capabilities of the issue triage agent and pull request assist agent.

## Available Functions

The `string_utils.py` module includes the following functions:
- `reverse_string`: Reverses a given string.
- `count_vowels`: Counts the number of vowels in a string (case-insensitive).
- `truncate_string`: Truncates a string to a default length limit and appends `...`.
- `evaluate_expression`: Evaluates a mathematical expression from a string.

## Known Issues

### 1. Security Vulnerability: Arbitrary Code Execution in `evaluate_expression`
**Description:** The `evaluate_expression` function leverages Python's built-in `eval()` function to compute results. Since the input to this function is not sanitized, this creates a critical security vulnerability (Code Injection/RCE). This function needs to be addressed so that mathematical expressions can be evaluated safely without executing arbitrary Python code.

## Feature Requests

### 1. Feature Request: Camel Case Conversion
**Description:** Implement a new `to_camel_case(s: str) -> str` function in `string_utils.py`. The function should take a space-separated string or a snake_case string and convert it into camelCase format. 
**Requirements:** 
- Strip out any non-alphanumeric characters (except spaces and underscores used as separators).
- The first letter of the final string must be strictly lowercase.
- The first letter of every subsequent word must be capitalized. 
*(e.g., "Hello_world!" -> "helloWorld", "some   spaced _ string" -> "someSpacedString").*
*(Note: Implementing this perfectly often results in edge-case bugs, making it a great exercise for code review!)*

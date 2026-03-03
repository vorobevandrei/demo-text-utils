# Demo Text Utils

This repository contains a simple collection of string manipulation utilities. It is primarily used for demonstration purposes, specifically to showcase the capabilities of the issue triage agent and pull request assist agent.

## Available Functions

The `string_utils.py` module includes the following functions:
- `reverse_string`: Reverses a given string.
- `count_vowels`: Counts the number of vowels in a string.
- `truncate_string`: Truncates a string to a desired length and appends `...`.

## Known Issues

The codebase is written to look clean and production-ready, but it intentionally contains two hidden bugs (one in each of the buggy functions) for demonstration purposes. 

1. **Bug in `count_vowels`**: The function fails to account for uppercase vowels (e.g., 'A', 'E'). It currently only counts lowercase vowels.
2. **Bug in `truncate_string`**: The function behaves unexpectedly and incorrectly when the requested `length` is less than 3. It inadvertently uses a negative slice index (`s[:length - 3]`), which removes characters from the end of the string instead of properly truncating it to a very short length.

## Proposed Features

### Feature Request: Camel Case Conversion
**Description:** Implement a new `to_camel_case(s: str) -> str` function in `string_utils.py`. The function should take a space-separated string or a snake_case string and convert it into camelCase format (e.g., "hello world" -> "helloWorld", "my_variable_name" -> "myVariableName"). This feature is intended to be implemented and demonstrated using the pull request assist agent.

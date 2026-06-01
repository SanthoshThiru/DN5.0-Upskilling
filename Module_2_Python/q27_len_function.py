# Q27 - Len Function
# Objective: Use len() inside a function with basic validation and structured output
# Task: Get the length of a given string

def get_string_length(text: str) -> int:
    """Return the length of the given string after validation."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")
    if not text:
        raise ValueError("Input string cannot be empty.")

    return len(text)

text = "Hello, Python!"

length = get_string_length(text)
print(f"String : '{text}'")
print(f"Length : {length}")

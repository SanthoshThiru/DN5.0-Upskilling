# Q25 - Parameters
# Objective: Pass arguments into a function with validation and structured output
# Task: Create a function that adds two numbers and prints the result

def add(a: float, b: float) -> float:
    """Return the sum of two numbers after validation."""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both inputs must be numeric values.")

    return a + b

result = add(5, 3)
print(f"add(5, 3) = {result}")

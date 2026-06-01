# Q26 - Multiple Parameters
# Objective: Handle multiple arguments in a function with validation and formatted output
# Task: Calculate the area of a rectangle using length and width

def area(length: float, width: float) -> float:
    """Return the area of a rectangle."""
    if not isinstance(length, (int, float)) or not isinstance(width, (int, float)):
        raise TypeError("Length and width must be numeric values.")
    if length <= 0 or width <= 0:
        raise ValueError("Length and width must be positive numbers.")

    return length * width

result = area(5, 3)
print(f"Length       : 5")
print(f"Width        : 3")
print(f"area(5, 3)   = {result} sq. units")

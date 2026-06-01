# Q5 - Multiple Assignment
# Objective: Use multiple assignment with validation, function, and formatted output
# Task: Unpack (x, y) coordinates and display them

def display_coordinates(coordinates: tuple) -> None:
    """Unpack and display (x, y) coordinates."""
    if not isinstance(coordinates, (tuple, list)) or len(coordinates) != 2:
        raise ValueError("Input must be a tuple or list with exactly 2 elements.")

    x, y = coordinates  # Multiple assignment

    if not all(isinstance(v, (int, float)) for v in (x, y)):
        raise TypeError("Both coordinates must be numeric values.")

    print(f"Coordinates → X: {x}, Y: {y}")
    print(f"Point represented as: ({x}, {y})")

# Driver code
coords = (10.5, -3.2)
display_coordinates(coords)

# Q35 - Create Tuple
# Objective: Use an immutable tuple with a function and basic validation
# Task: Store fixed coordinates and display them

def display_coordinates(coords: tuple) -> None:
    """Validate and display fixed (x, y) coordinates from a tuple."""
    if not isinstance(coords, tuple) or len(coords) != 2:
        raise ValueError("Coordinates must be a tuple with exactly 2 values.")
    if not all(isinstance(v, (int, float)) for v in coords):
        raise TypeError("Both coordinate values must be numeric.")

    x, y = coords
    print(f"Coordinates : ({x}, {y})")
    print(f"X-axis      : {x}")
    print(f"Y-axis      : {y}")
    print(f"(Tuples are immutable — these values cannot be changed)")

coordinates = (25.5, -10.3)
display_coordinates(coordinates)

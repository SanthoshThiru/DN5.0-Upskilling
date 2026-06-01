# Q23 - Import Standard Module
# Objective: Use the math module inside a function with validation and formatted output
# Task: Calculate the area of a circle using math.pi and a given radius

import math

def calculate_circle_area(radius: float) -> float:
    """Calculate and return the area of a circle."""
    if not isinstance(radius, (int, float)) or radius <= 0:
        raise ValueError("Radius must be a positive number.")

    area = math.pi * radius ** 2
    return area

radius = 7.0

area = calculate_circle_area(radius)
print(f"Radius    : {radius}")
print(f"Pi (math) : {math.pi:.6f}")
print(f"Area      : {area:.2f} sq. units")

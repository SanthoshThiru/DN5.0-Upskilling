# Q24 - All Import
# Objective: Use "from module import *" and demonstrate a few utility functions
# Task: Import everything from math and demonstrate sqrt, pow, and pi

from math import *

def demonstrate_math_functions(number: float) -> None:
    """Demonstrate various math functions on a given number."""
    if not isinstance(number, (int, float)) or number < 0:
        raise ValueError("Input must be a non-negative number.")

    square_root = sqrt(number)
    power_of_two = pow(number, 2)
    circle_area  = pi * number ** 2

    print(f"Number          : {number}")
    print(f"Square Root     : {square_root:.4f}")
    print(f"Power of 2      : {power_of_two:.2f}")
    print(f"Pi              : {pi:.6f}")
    print(f"Circle Area (r) : {circle_area:.2f}")
    print(f"Floor           : {floor(number)}")
    print(f"Ceiling         : {ceil(number)}")

demonstrate_math_functions(25.0)

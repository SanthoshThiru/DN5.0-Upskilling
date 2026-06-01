# Q13 - If-Else
# Objective: Two-way decision using functions, validation, and formatted output
# Task: Check if a number is even or odd

def check_even_odd(num: int) -> None:
    """Determine and print whether the number is Even or Odd."""
    if not isinstance(num, int):
        raise TypeError("Input must be an integer.")

    if num % 2 == 0:
        result = "Even"
    else:
        result = "Odd"

    print(f"Number : {num}")
    print(f"Result : {result}")

# Variable
num = 8
check_even_odd(num)

# Q6 - Modulo Operator
# Objective: Use the modulo operator with function, validation, and clean output
# Task: Check if a number is even or odd using %

def check_even_odd(number: int) -> str:
    """Return 'Even' or 'Odd' based on the number."""
    if not isinstance(number, int):
        raise TypeError("Input must be an integer.")

    remainder = number % 2
    return "Even" if remainder == 0 else "Odd"

# Variable
number = 17

result = check_even_odd(number)
print(f"Number   : {number}")
print(f"Remainder: {number % 2}")
print(f"Result   : {result}")

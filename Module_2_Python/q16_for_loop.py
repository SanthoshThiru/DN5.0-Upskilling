# Q16 - For Loop Basics
# Objective: Iterate a fixed number of times with function, validation, and formatted output
# Task: Print numbers from 1 to 5 using range()

def print_numbers(count: int) -> None:
    """Print numbers from 1 to count using a for loop."""
    if not isinstance(count, int) or count <= 0:
        raise ValueError("Count must be a positive integer.")

    print(f"Printing numbers from 1 to {count}:")
    for i in range(1, count + 1):
        print(f"  {i}")

print_numbers(5)

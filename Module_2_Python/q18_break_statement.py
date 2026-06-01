# Q18 - Break Statement
# Objective: Use break to exit a loop early with function, validation, and clean output
# Task: Find and print the first even number in a given range

def find_first_even(range_size: int) -> None:
    """Find and print the first even number in range(range_size)."""
    if not isinstance(range_size, int) or range_size <= 0:
        raise ValueError("Range size must be a positive integer.")

    print(f"Searching for the first even number in range(0, {range_size}):")
    for i in range(range_size):
        if i % 2 == 0 and i != 0:
            print(f"  First even number found: {i}")
            break
    else:
        print("  No even number found in the given range.")

find_first_even(10)

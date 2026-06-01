# Q19 - Continue Statement
# Objective: Use continue to skip even numbers with function, validation, and formatted output
# Task: Sum only the odd numbers in a given range

def sum_odd_numbers(range_limit: int) -> None:
    """Sum only odd numbers in range(range_limit) using continue."""
    if not isinstance(range_limit, int) or range_limit <= 0:
        raise ValueError("Range limit must be a positive integer.")

    total = 0
    odd_numbers = []

    for i in range(range_limit):
        if i % 2 == 0:
            continue        # Skip even numbers
        total += i
        odd_numbers.append(i)

    print(f"Range         : 0 to {range_limit - 1}")
    print(f"Odd Numbers   : {odd_numbers}")
    print(f"Sum of Odds   : {total}")

sum_odd_numbers(10)

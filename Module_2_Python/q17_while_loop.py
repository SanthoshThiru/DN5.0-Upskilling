# Q17 - While Loop
# Objective: Use a condition-based loop with validation, function, and formatted output
# Task: Countdown from 5 to 1 using a while loop

def countdown(start: int) -> None:
    """Countdown from start to 1 using a while loop."""
    if not isinstance(start, int) or start <= 0:
        raise ValueError("Start value must be a positive integer.")

    count = start
    print(f"Countdown starting from {start}:")
    while count > 0:
        print(f"  {count}")
        count -= 1
    print("Go!")

countdown(5)

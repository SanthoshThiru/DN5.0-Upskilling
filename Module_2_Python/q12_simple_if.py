# Q12 - Simple If
# Objective: Basic conditional with function, validation, and user interaction
# Task: Check if a student passes based on marks

def check_pass_fail(marks: int) -> None:
    """Print Pass or Fail based on marks out of 100."""
    if not isinstance(marks, (int, float)):
        raise TypeError("Marks must be a numeric value.")
    if not (0 <= marks <= 100):
        raise ValueError("Marks must be between 0 and 100.")

    if marks >= 50:
        print(f"Marks: {marks} → Result: Pass ✓")
    else:
        print(f"Marks: {marks} → Result: Fail ✗")

# Variable
marks = 75
check_pass_fail(marks)

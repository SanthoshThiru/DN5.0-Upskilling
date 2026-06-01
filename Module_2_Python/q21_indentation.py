# Q21 - Consistent Indentation
# Objective: Demonstrate clean 4-space indentation using nested if inside a function
# Task: Print "Nested" when both conditions are True

def check_nested_conditions(condition_a: bool, condition_b: bool) -> None:
    """Print 'Nested' only when both conditions are True."""
    if condition_a:
        if condition_b:
            print("Nested")

# Both conditions are True
check_nested_conditions(True, True)
print("Function executed successfully.")

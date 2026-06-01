# Q10 - Numeric Input
# Objective: Convert user input to a number with validation, function, and formatted output
# Task: Ask user for age, validate, convert to integer, and print next year's age

def get_next_year_age() -> None:
    """Read user's age, validate it, and print next year's age."""
    raw = input("Enter your age: ").strip()

    if not raw.isdigit():
        print("Error: Please enter a valid positive integer for age.")
        return

    age = int(raw)

    if age <= 0 or age > 120:
        print("Error: Age must be between 1 and 120.")
        return

    print(f"Current age     : {age}")
    print(f"Next year you'll be {age + 1}")

get_next_year_age()

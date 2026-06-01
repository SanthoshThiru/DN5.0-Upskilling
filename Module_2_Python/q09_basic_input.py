# Q9 - Basic Input
# Objective: Read and validate user input using a function and formatted output
# Task: Get the user's name and greet them

def greet_user() -> None:
    """Read user's name, validate it, and print a greeting."""
    name = input("Enter your name: ").strip()

    if not name:
        print("Error: Name cannot be empty.")
        return

    print(f"Hello, {name}! Welcome aboard!")

greet_user()

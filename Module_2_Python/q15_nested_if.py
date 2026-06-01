# Q15 - Nested If
# Objective: Use nested conditions with a function, basic validation, and formatted output
# Task: Validate username and password using nested if statements

def validate_login(username: str, password: str) -> None:
    """Authenticate user using nested if conditions."""
    # Validate blank inputs
    if not username.strip():
        print("Error: Username cannot be blank.")
        return

    if not password.strip():
        print("Error: Password cannot be blank.")
        return

    # Credentials
    correct_user = "admin"
    correct_pwd  = "pass123"

    if username == correct_user:
        if password == correct_pwd:
            print("Login successful! Welcome, admin.")
        else:
            print("Error: Incorrect password.")
    else:
        print("Error: Username not found.")

# Variables
user = "admin"
pwd  = "pass123"

validate_login(user, pwd)

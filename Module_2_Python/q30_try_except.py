# Q30 - Basic Try-Except
# Objective: Catch simple runtime errors using try-except with a function and clear output
# Task: Safely divide two numbers and handle division-by-zero errors

def safe_divide(a: float, b: float) -> None:
    """Divide a by b, handling ZeroDivisionError gracefully."""
    try:
        result = a / b
        print(f"{a} ÷ {b} = {result:.4f}")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

safe_divide(10, 3)
safe_divide(5, 0)

# Q22 - Comment Usage
# Objective: Show proper documentation using meaningful comments and a function
# Task: Add explanatory comments and print the total salary

def calculate_total_salary(base: float, bonus: float) -> float:
    """
    Calculate total salary.
    
    Parameters:
        base  (float): Base salary of the employee.
        bonus (float): Bonus amount for the month.

    Returns:
        float: Total salary (base + bonus).
    """
    # Validate that both values are positive numbers
    if base <= 0 or bonus < 0:
        raise ValueError("Base salary must be positive; bonus must be non-negative.")

    # Calculate total compensation
    total = base + bonus

    return total

# Define base salary and bonus
base_salary = 60000.0
bonus_amount = 15000.0

# Calculate and display result
total_salary = calculate_total_salary(base_salary, bonus_amount)
print(f"Base Salary  : ₹{base_salary:,.2f}")
print(f"Bonus        : ₹{bonus_amount:,.2f}")
print(f"Total Salary : ₹{total_salary:,.2f}")

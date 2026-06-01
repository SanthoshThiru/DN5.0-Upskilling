# Q32 - Append to List
# Objective: Add a single item to a list using a function with validation
# Task: Add a new expense to an existing expenses list

def add_expense(expenses: list, amount: float) -> list:
    """Validate and append a new expense to the expenses list."""
    if not isinstance(expenses, list):
        raise TypeError("Expenses must be a list.")
    if not isinstance(amount, (int, float)) or amount <= 0:
        raise ValueError("Expense amount must be a positive number.")

    expenses.append(amount)
    return expenses

expenses = [500, 1200, 350]
print(f"Before: {expenses}")

expenses = add_expense(expenses, 800)
print(f"After : {expenses}")
print(f"Total Expenses: ₹{sum(expenses)}")

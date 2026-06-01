# Q33 - Update Dictionary
# Objective: Perform bulk dictionary updates using a function with basic validation
# Task: Merge employee details from two dictionaries

def merge_employee_data(base: dict, updates: dict) -> dict:
    """Merge updates into the base employee dictionary."""
    if not isinstance(base, dict) or not isinstance(updates, dict):
        raise TypeError("Both inputs must be dictionaries.")
    if not base:
        raise ValueError("Base dictionary cannot be empty.")

    base.update(updates)
    return base

employee = {"name": "Alice", "department": "Engineering", "salary": 70000}
additional_info = {"email": "alice@company.com", "salary": 75000, "location": "New York"}

merged = merge_employee_data(employee, additional_info)
print("Updated Employee Data:")
for key, value in merged.items():
    print(f"  {key:<12}: {value}")

# Q34 - Nested Dictionary
# Objective: Work with nested dictionaries using a function and basic validation
# Task: Store department-wise employee data and retrieve a specific employee's salary

def get_employee_salary(data: dict, department: str, emp_name: str) -> None:
    """Retrieve and print an employee's salary from nested dictionary."""
    if not isinstance(data, dict):
        raise TypeError("Data must be a dictionary.")
    if department not in data:
        raise KeyError(f"Department '{department}' not found.")
    if emp_name not in data[department]:
        raise KeyError(f"Employee '{emp_name}' not found in '{department}'.")

    salary = data[department][emp_name]["salary"]
    print(f"Department : {department}")
    print(f"Employee   : {emp_name}")
    print(f"Salary     : ₹{salary:,}")

# Nested dictionary
departments = {
    "Engineering": {
        "Alice": {"salary": 90000, "role": "Senior Dev"},
        "Bob":   {"salary": 75000, "role": "Junior Dev"},
    },
    "Marketing": {
        "Carol": {"salary": 65000, "role": "Manager"},
    }
}

get_employee_salary(departments, "Engineering", "Alice")

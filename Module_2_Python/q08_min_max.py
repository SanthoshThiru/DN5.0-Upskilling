# Q8 - Min/Max Functions
# Objective: Use built-in min() and max() with validation, function, and structured output
# Task: Find the highest and lowest salary in a list

def find_salary_range(salaries: list) -> dict:
    """Return minimum and maximum salaries from a list."""
    if not isinstance(salaries, list) or len(salaries) == 0:
        raise ValueError("Input must be a non-empty list.")
    if not all(isinstance(s, (int, float)) and s > 0 for s in salaries):
        raise ValueError("All salaries must be positive numbers.")

    return {
        "min_salary": min(salaries),
        "max_salary": max(salaries)
    }

# Salary list
salaries = [50000, 75000, 62000, 95000]

result = find_salary_range(salaries)
print(f"Salary List   : {salaries}")
print(f"Lowest Salary : ₹{result['min_salary']:,}")
print(f"Highest Salary: ₹{result['max_salary']:,}")

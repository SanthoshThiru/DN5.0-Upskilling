# Q4 - Float Precision
# Objective: Handle floating-point arithmetic with functions, validation, and formatted output
# Task: Calculate net salary after tax and print with 2 decimals

def calculate_net_salary(salary: float, tax_rate: float) -> float:
    """Calculate net salary after deducting tax."""
    if not isinstance(salary, (int, float)) or salary <= 0:
        raise ValueError("Salary must be a positive number.")
    if not isinstance(tax_rate, (int, float)) or not (0 < tax_rate < 1):
        raise ValueError("Tax rate must be a decimal between 0 and 1 (e.g., 0.18 for 18%).")

    tax_amount = salary * tax_rate
    net_salary = salary - tax_amount
    return net_salary

# Variables
salary = 75000.5
tax_rate = 0.18

net = calculate_net_salary(salary, tax_rate)
print(f"Gross Salary : ₹{salary:,.2f}")
print(f"Tax Rate     : {tax_rate * 100:.0f}%")
print(f"Tax Deducted : ₹{salary * tax_rate:,.2f}")
print(f"Net Salary   : ₹{net:,.2f}")

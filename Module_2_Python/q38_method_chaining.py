# Q38 - Method Chaining
# Objective: Demonstrate method chaining by returning self from methods
# Task: Set salary, apply raise, and display final salary using method chaining

class Employee:
    def __init__(self, name: str):
        if not name.strip():
            raise ValueError("Employee name cannot be empty.")
        self.name   = name
        self.salary = 0.0

    def set_salary(self, amount: float):
        """Set base salary and return self for chaining."""
        if amount <= 0:
            raise ValueError("Salary must be positive.")
        self.salary = amount
        return self

    def apply_raise(self, percent: float):
        """Apply a percentage raise and return self for chaining."""
        if percent <= 0:
            raise ValueError("Raise percentage must be positive.")
        self.salary += self.salary * (percent / 100)
        return self

    def display(self):
        """Print the current salary and return self for chaining."""
        print(f"Employee : {self.name}")
        print(f"Salary   : ₹{self.salary:,.2f}")
        return self

# Method chaining
Employee("Alice Johnson").set_salary(70000).apply_raise(10).display()

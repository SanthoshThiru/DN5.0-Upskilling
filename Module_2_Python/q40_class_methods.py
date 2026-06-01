# Q40 - Class Methods
# Objective: Use a class method as a factory to create objects from a formatted string
# Task: Create an Employee object from a string like "Shubh,75000"

class Employee:
    def __init__(self, name: str, salary: int):
        self.name   = name
        self.salary = salary

    @classmethod
    def from_string(cls, emp_string: str):
        """Factory method: parse 'Name,Salary' string and return an Employee object."""
        if not emp_string or "," not in emp_string:
            raise ValueError("Input must be in the format 'Name,Salary'.")

        parts = emp_string.split(",")
        name   = parts[0].strip()
        salary = int(parts[1].strip())

        if not name:
            raise ValueError("Name cannot be empty.")
        if salary <= 0:
            raise ValueError("Salary must be a positive number.")

        return cls(name, salary)

    def __str__(self) -> str:
        return f"Employee: {self.name} | Salary: ₹{self.salary:,}"

emp = Employee.from_string("Shubh,75000")
print(emp)

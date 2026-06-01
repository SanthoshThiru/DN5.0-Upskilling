# Q37 - Multiple Instances (OOP)
# Objective: Create multiple objects from a class and access their attributes
# Task: Create an employee roster using multiple instances of a class

class Employee:
    def __init__(self, emp_id: int, name: str, department: str, salary: float):
        self.emp_id     = emp_id
        self.name       = name
        self.department = department
        self.salary     = salary

    def display_info(self) -> None:
        """Print employee details."""
        print(f"  [{self.emp_id}] {self.name:<15} | {self.department:<15} | ₹{self.salary:,}")

# Create multiple instances
emp1 = Employee(101, "Alice Johnson", "Engineering",  90000)
emp2 = Employee(102, "Bob Smith",     "Marketing",    65000)
emp3 = Employee(103, "Charlie Lee",   "Data Science", 80000)

# Employee roster
roster = [emp1, emp2, emp3]
print("Employee Roster:")
print(f"  {'ID':<5} {'Name':<15} | {'Department':<15} | Salary")
print("  " + "-" * 50)
for emp in roster:
    emp.display_info()

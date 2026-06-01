# Q39 - Polymorphism
# Objective: Demonstrate polymorphism using method overriding
# Task: Show different behaviors of work() for different employee types

class Employee:
    def __init__(self, name: str):
        self.name = name

    def work(self) -> str:
        return f"{self.name} is working."

class Developer(Employee):
    def work(self) -> str:
        return f"{self.name} is writing code."

class Designer(Employee):
    def work(self) -> str:
        return f"{self.name} is designing UI/UX."

class Manager(Employee):
    def work(self) -> str:
        return f"{self.name} is managing the team."

# Store different objects in a list
employees = [
    Developer("Alice"),
    Designer("Bob"),
    Manager("Carol"),
]

print("Polymorphism Demo:")
for emp in employees:
    print(f"  {emp.work()}")   # Same method call, different behaviour

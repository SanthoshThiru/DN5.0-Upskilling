# Q7 - Floor Division
# Objective: Perform integer division with function, validation, and formatted output
# Task: Split a total bill equally among people

def split_bill(total_bill: float, people: int) -> int:
    """Calculate each person's share using floor division."""
    if not isinstance(total_bill, (int, float)) or total_bill <= 0:
        raise ValueError("Total bill must be a positive number.")
    if not isinstance(people, int) or people <= 0:
        raise ValueError("Number of people must be a positive integer.")

    share = total_bill // people
    return int(share)

# Variables
total_bill = 1250
people = 4

share = split_bill(total_bill, people)
print(f"Total Bill      : ₹{total_bill}")
print(f"Number of People: {people}")
print(f"Each Person Pays: ₹{share}")
print(f"Remaining Amount: ₹{int(total_bill % people)}")

# Q11 - Float Input
# Objective: Handle decimal input with validation, function, and formatted output
# Task: Convert weight from kilograms to pounds

def convert_kg_to_lbs() -> None:
    """Read weight in kg, validate, convert to pounds, and print result."""
    raw = input("Enter weight in kilograms: ").strip()

    try:
        kg = float(raw)
    except ValueError:
        print("Error: Please enter a valid decimal number.")
        return

    if kg <= 0:
        print("Error: Weight must be a positive number.")
        return

    lbs = kg * 2.20462

    print(f"Weight in Kilograms: {kg:.2f} kg")
    print(f"Weight in Pounds   : {lbs:.2f} lbs")

convert_kg_to_lbs()

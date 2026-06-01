# Q31 - Create List
# Objective: Initialize a list with basic validation, a function, and clean output
# Task: Create a shopping cart list and display the items

def display_cart(cart: list) -> None:
    """Validate and display shopping cart items."""
    if not isinstance(cart, list) or len(cart) == 0:
        raise ValueError("Cart must be a non-empty list.")
    if not all(isinstance(item, (int, float)) and item > 0 for item in cart):
        raise ValueError("All cart items must be positive numbers.")

    print("🛒 Shopping Cart:")
    for idx, item in enumerate(cart, start=1):
        print(f"  Item {idx}: ₹{item}")
    print(f"  Total: ₹{sum(cart)}")

# Initialize list
cart = [100, 250, 75]
display_cart(cart)

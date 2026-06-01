# Q3 - VS Code Setup
# Objective: Configure Python in VS Code and verify IntelliSense
# Instructions:
#   1. Install VS Code from https://code.visualstudio.com/
#   2. Install the "Python" extension by Microsoft from the Extensions panel
#   3. Open this file in VS Code - IntelliSense will activate automatically
#   4. Run with Ctrl+F5

def greet(name: str) -> str:
    """Return a greeting string. IntelliSense will show this docstring."""
    return f"Hello, {name}! VS Code + Python is working correctly."

name = "Developer"
message = greet(name)
print(message)
print("VS Code Python setup is complete!")

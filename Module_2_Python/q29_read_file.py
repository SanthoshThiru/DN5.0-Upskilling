# Q29 - Read from File
# Objective: Read text from a file using a function with basic error handling
# Task: Open a text file and display its contents

def read_file(filename: str) -> None:
    """Read and print the full content of a text file."""
    if not filename.strip():
        raise ValueError("Filename cannot be empty.")

    try:
        with open(filename, "r") as file:
            content = file.read()
        print(f"--- Contents of '{filename}' ---")
        print(content)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")

read_file("greeting.txt")

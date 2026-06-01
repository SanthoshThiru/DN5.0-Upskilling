# Q28 - Write to File
# Objective: Create and write to a text file using a function and clean structure
# Task: Save a greeting message into a text file

def write_greeting(filename: str, message: str) -> None:
    """Write a greeting message to a text file."""
    if not filename.strip():
        raise ValueError("Filename cannot be empty.")
    if not message.strip():
        raise ValueError("Message cannot be empty.")

    with open(filename, "w") as file:
        file.write(message)

    print(f"Message written to '{filename}' successfully.")

write_greeting("greeting.txt", "Hello World")

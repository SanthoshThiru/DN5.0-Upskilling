# Q14 - If-Elif-Else
# Objective: Multi-way decision using functions, validation, and structured output
# Task: Assign a grade based on the score

def assign_grade(score: int) -> str:
    """Return grade A, B, C, D, or F based on the score."""
    if not isinstance(score, (int, float)):
        raise TypeError("Score must be a numeric value.")
    if not (0 <= score <= 100):
        raise ValueError("Score must be between 0 and 100.")

    if score >= 90:
        grade, label = "A", "Excellent"
    elif score >= 75:
        grade, label = "B", "Good"
    elif score >= 60:
        grade, label = "C", "Average"
    elif score >= 50:
        grade, label = "D", "Below Average"
    else:
        grade, label = "F", "Fail"

    return grade, label

# Variable
score = 88

grade, label = assign_grade(score)
print(f"Score  : {score}")
print(f"Grade  : {grade}")
print(f"Remark : {label}")

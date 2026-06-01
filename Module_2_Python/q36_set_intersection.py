# Q36 - Set Intersection
# Objective: Find common elements between two sets using a function and basic validation
# Task: Identify common skills between two skill sets

def find_common_skills(skills_a: set, skills_b: set) -> set:
    """Return the intersection of two skill sets."""
    if not isinstance(skills_a, set) or not isinstance(skills_b, set):
        raise TypeError("Both inputs must be sets.")
    if not skills_a or not skills_b:
        raise ValueError("Skill sets must not be empty.")

    return skills_a & skills_b

dev_skills = {"Python", "JavaScript", "SQL", "Git", "Docker"}
analyst_skills = {"SQL", "Python", "Excel", "Tableau", "R"}

common = find_common_skills(dev_skills, analyst_skills)
print(f"Developer Skills  : {dev_skills}")
print(f"Analyst Skills    : {analyst_skills}")
print(f"Common Skills     : {common}")

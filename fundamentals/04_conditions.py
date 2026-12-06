"""
04 - Conditions (if / elif / else)
----------------------------------
Make decisions in code based on True/False checks.
Run: python 04_conditions.py
"""

marks = 82
if marks >= 90:
    grade = "A+"
elif marks >= 75:
    grade = "A"
elif marks >= 50:
    grade = "B"
else:
    grade = "Fail"

print(f"Marks: {marks} -> Grade: {grade}")

has_ticket = True
age = 19
if has_ticket and age >= 18:
    print("Entry allowed!")
else:
    print("Entry denied.")

status = "Adult" if age >= 18 else "Minor"
print("Status:", status)

allowed_users = ["admin", "siva", "divya"]
current_user = "siva"
if current_user in allowed_users:
    print(f"Welcome back, {current_user}!")

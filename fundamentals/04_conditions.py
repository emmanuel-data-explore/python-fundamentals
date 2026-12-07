"""
============================================================
DEVFORGE | Building Skills. Forging Solutions.
Topic 04 : Conditions (if / elif / else)
Run      : python fundamentals/04_conditions.py
============================================================

Conditions let your program make decisions.
- if   : checks the first rule
- elif : ("else if") checks another rule if the first was False
- else : runs when none of the rules above were True
Note: Always indent (4 spaces) the code inside if / elif / else!
"""

# --- Example 1: Simple if / else ---
age = 20                                # Set age to 20

if age >= 18:                           # Check if age is 18 or more
    print("You can vote!")              # Runs because 20 >= 18 is True
else:
    print("You are too young to vote.") # Skipped because 'if' was True


# --- Example 2: if / elif / else (Multiple choices) ---
marks = 78                              # Set marks to 78

if marks >= 90:                         # Is 78 >= 90? False -> skip
    print("\nGrade: A+")
elif marks >= 70:                       # Is 78 >= 70? True -> run this!
    print("\nGrade: A")
elif marks >= 50:                       # Skipped because elif above already ran
    print("\nGrade: B")
else:
    print("\nResult: Fail")


# --- Example 3: Checking two rules with 'and' ---
has_ticket = True                       # User has a ticket
is_adult = True                         # User is an adult

if has_ticket and is_adult:             # Both must be True for 'and' to pass
    print("\nMovie entry allowed!")
else:
    print("\nMovie entry denied.")


"""
Sample Output:
--------------
You can vote!

Grade: A

Movie entry allowed!

Practice Task:
--------------
Create a variable temperature = 35.
- If temperature > 30, print "It is hot!"
- Elif temperature >= 20, print "Nice weather!"
- Else, print "It is cold!"
"""

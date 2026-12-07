"""
============================================================
DEVFORGE | Building Skills. Forging Solutions.
Topic 09 : Modules and Packages
Run      : python fundamentals/09_modules_and_packages.py
============================================================

- Module  : Any .py file you can reuse in another file using 'import'.
- Package : A folder containing multiple modules together.
Python has built-in modules (like math, random) AND you can import your own!
"""

# --- Example 1: Built-in 'math' module ---
import math                             # Load Python's built-in math tools

print("Square root of 25:", math.sqrt(25))  # math.sqrt() finds square root (5.0)
print("Value of Pi      :", math.pi)        # math.pi gives 3.14159...


# --- Example 2: Importing one specific tool ('from ... import ...') ---
from random import randint              # Import only 'randint' from 'random'

lucky_number = randint(1, 10)           # Pick a random number between 1 and 10
print("\nLucky number:", lucky_number)


# --- Example 3: Importing your own .py file (helper_tools.py) ---
import helper_tools                     # Loads helper_tools.py in the same folder

message = helper_tools.say_hello("Learner")  # Call function inside helper_tools
print("\n" + message)
print("Brand:", helper_tools.BRAND_NAME)     # Access variable inside helper_tools


"""
Sample Output:
--------------
Square root of 25: 5.0
Value of Pi      : 3.141592653589793

Lucky number: 7   (varies each run!)

Hey Learner, welcome from helper_tools.py!
Brand: DEVFORGE

Practice Task:
--------------
Import 'date' from 'datetime' (from datetime import date)
and print today's date using date.today()!
"""

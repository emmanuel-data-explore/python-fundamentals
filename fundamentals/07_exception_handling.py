"""
============================================================
DEVFORGE | Building Skills. Forging Solutions.
Topic 07 : Exception Handling (try / except)
Run      : python fundamentals/07_exception_handling.py
============================================================

Sometimes errors happen (like dividing by 0 or bad text).
- try     : try running this code
- except  : if an error happens, don't crash! Run this backup code instead
- finally : always runs at the end (error or not)
"""

# --- Example 1: Catching a Divide-by-Zero Error ---
try:                                    # Start protected block
    answer = 10 / 0                     # Dividing by 0 causes ZeroDivisionError
    print(answer)                       # Skipped because line above failed
except ZeroDivisionError:               # Catches that specific error
    print("Error: Cannot divide by zero!")  # Friendly message instead of crash


# --- Example 2: Catching a Bad Number Conversion ---
user_text = "abc"                       # Letters cannot become a number

try:
    number = int(user_text)             # Fails with ValueError
    print("Number is:", number)         # Skipped
except ValueError:                      # Catches ValueError
    print("\nError: 'abc' is not a valid number!")


# --- Example 3: Using 'finally' ---
print("\n--- With finally ---")
try:
    result = 10 / 2                     # This works cleanly (5.0)
    print("Result:", result)
except ZeroDivisionError:
    print("Error!")                     # Skipped because there was no error
finally:
    print("Finished checking division.")  # Always runs!


"""
Sample Output:
--------------
Error: Cannot divide by zero!

Error: 'abc' is not a valid number!

--- With finally ---
Result: 5.0
Finished checking division.

Practice Task:
--------------
Write a try / except block that tries int("hello").
If ValueError happens, print "Please enter digits only!".
"""

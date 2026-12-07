"""
============================================================
DEVFORGE | Building Skills. Forging Solutions.
Topic 06 : Functions
Run      : python fundamentals/06_functions.py
============================================================

A Function is a reusable block of code.
- Use 'def' to create (define) a function.
- You can pass inputs (parameters) into it.
- Use 'return' to send an answer back.
"""

# --- Example 1: Simple Function (no inputs) ---
def say_hello():                        # Define a function named 'say_hello'
    print("Welcome to DEVFORGE!")       # Code inside the function

say_hello()                             # Call (run) the function
say_hello()                             # Call it again - no need to rewrite!


# --- Example 2: Function with an Input ---
def greet_user(name):                   # 'name' is the input (parameter)
    print("Hello,", name)               # Uses whatever name is passed in

print()                                 # Prints a blank line
greet_user("Surya")                     # Passes "Surya" as 'name'
greet_user("Nila")                      # Passes "Nila" as 'name'


# --- Example 3: Function that Returns an Answer ---
def add_numbers(a, b):                  # Takes two numbers: a and b
    total = a + b                       # Adds them together
    return total                        # Sends the answer back

answer = add_numbers(10, 5)             # Calls function and saves returned 15
print("\nSum is:", answer)              # Prints: Sum is: 15


"""
Sample Output:
--------------
Welcome to DEVFORGE!
Welcome to DEVFORGE!

Hello, Surya
Hello, Nila

Sum is: 15

Practice Task:
--------------
Write a function called square(num) that returns num * num.
Call it with 6 and print the result!
"""

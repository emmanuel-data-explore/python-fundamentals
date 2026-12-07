"""
============================================================
DEVFORGE | Building Skills. Forging Solutions.
Topic 02 : Strings and Numbers
Run      : python fundamentals/02_strings_and_numbers.py
============================================================

Strings = text inside quotes ("hello" or 'hello').
Numbers = whole numbers (int) and decimal numbers (float) for math.
"""

# --- Example 1: Simple String Operations ---
city = "chennai"                    # Store lowercase text in 'city'
print("Original :", city)           # Prints: chennai
print("UPPERCASE:", city.upper())   # .upper() turns all letters into CAPITALS
print("Title    :", city.title())   # .title() makes the first letter capital
print("Length   :", len(city))      # len() counts how many letters are in 'city' (7)


# --- Example 2: Simple Math with Numbers ---
apples = 5                          # Quantity of apples
price_each = 20                     # Price of one apple
total_cost = apples * price_each    # '*' multiplies 5 by 20 -> 100
print("\nTotal cost:", total_cost)  # Prints: Total cost: 100

a = 10
b = 3
print("Add     :", a + b)           # 10 + 3 = 13
print("Subtract:", a - b)           # 10 - 3 = 7
print("Divide  :", a / b)           # 10 / 3 = 3.3333...


# --- Example 3: Mixing Strings and Numbers with f-strings ---
student = "Meena"                   # Text variable
marks = 92                          # Number variable
# Put 'f' before the quotes, then place variables inside { }
print(f"\n{student} scored {marks} marks!")  # Prints: Meena scored 92 marks!


"""
Sample Output:
--------------
Original : chennai
UPPERCASE: CHENNAI
Title    : Chennai
Length   : 7

Total cost: 100
Add     : 13
Subtract: 7
Divide  : 3.3333333333333335

Meena scored 92 marks!

Practice Task:
--------------
Store your name in 'my_name' and your birth year in 'birth_year'.
Calculate your age (2026 - birth_year) and print it using an f-string!
"""

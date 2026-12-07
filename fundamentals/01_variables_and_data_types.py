"""
============================================================
DEVFORGE | Building Skills. Forging Solutions.
Topic 01 : Variables and Data Types
Run      : python fundamentals/01_variables_and_data_types.py
============================================================

What is a Variable?
- Think of a variable like a labeled box that stores a value.
What is a Data Type?
- It tells Python what kind of value is inside the box:
  str   -> text (words inside quotes)
  int   -> whole numbers (no decimal)
  float -> decimal numbers
  bool  -> True or False
"""

# --- Example 1: Creating and printing variables ---
name = "Arjun"          # 'name' is a box storing text (str)
age = 21                # 'age' is a box storing a whole number (int)
height = 5.8            # 'height' is a box storing a decimal number (float)
is_student = True       # 'is_student' stores True or False (bool)

print("Name:", name)            # Prints: Name: Arjun
print("Age:", age)              # Prints: Age: 21
print("Height:", height)        # Prints: Height: 5.8
print("Student?:", is_student)  # Prints: Student?: True


# --- Example 2: Checking the Data Type with type() ---
print("\n--- Checking Data Types ---")  # '\n' adds a blank line before the text
print(type(name))                       # Shows <class 'str'>
print(type(age))                        # Shows <class 'int'>
print(type(height))                     # Shows <class 'float'>
print(type(is_student))                 # Shows <class 'bool'>


# --- Example 3: Converting text to a number (Type Casting) ---
price_text = "100"              # Quotes make "100" text (str), not a number
price_number = int(price_text)  # int() converts "100" into the number 100
total = price_number + 50       # Now we can do math: 100 + 50 = 150
print("\nTotal price:", total)  # Prints: Total price: 150


"""
Sample Output:
--------------
Name: Arjun
Age: 21
Height: 5.8
Student?: True

--- Checking Data Types ---
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>

Total price: 150

Practice Task:
--------------
Create 3 variables for your favorite movie:
1. movie_name (text)
2. release_year (whole number)
3. rating (decimal number)
Print all 3 variables!
"""

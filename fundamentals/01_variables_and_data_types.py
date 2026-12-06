"""
01 - Variables and Data Types
-----------------------------
Think of a variable like a labeled box that stores a value.
Run: python 01_variables_and_data_types.py
"""

# 1. Basic Data Types
name = "Arjun"          # str   -> text
age = 21                # int   -> whole number
cgpa = 8.75             # float -> decimal number
is_learning = True      # bool  -> True or False
nothing_here = None     # NoneType -> empty / no value

print("--- Basic Types ---")
print("Name:", name, "| Type:", type(name).__name__)
print("Age:", age, "| Type:", type(age).__name__)
print("CGPA:", cgpa, "| Type:", type(cgpa).__name__)
print("Learning?:", is_learning, "| Type:", type(is_learning).__name__)
print("Empty:", nothing_here, "| Type:", type(nothing_here).__name__)

# 2. Type Conversion (Casting)
price_text = "199"
price_number = int(price_text)      # "199" -> 199
discount = float("19.5")            # "19.5" -> 19.5
final_price = price_number - discount

print("\n--- Type Conversion ---")
print(f"Original: '{price_text}' -> Final after discount: {final_price}")

# 3. Multiple Assignment & Swapping
x, y = 10, 20
x, y = y, x
print(f"\nSwapped values: x={x}, y={y}")

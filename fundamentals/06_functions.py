"""
06 - Functions
--------------
Reusable blocks of code: give input -> get output.
Run: python 06_functions.py
"""

def greet(name="Developer"):
    return f"Hello, {name}! Ready to build?"

print(greet("Vikram"))
print(greet())

def calculate_bill(amount, tax_percent=5):
    tax = amount * (tax_percent / 100)
    total = amount + tax
    return round(total, 2)

print("\nBill total:", calculate_bill(500))
print("Bill with 18% GST:", calculate_bill(500, tax_percent=18))

def add_all(*numbers):
    return sum(numbers)

print("\nSum of many:", add_all(10, 20, 30, 40))

double = lambda x: x * 2
print("Double of 7:", double(7))

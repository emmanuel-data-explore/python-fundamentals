"""
07 - Exception Handling
-----------------------
Handle errors gracefully so your program doesn't crash!
Run: python 07_exception_handling.py
"""

def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero!"
    except TypeError:
        return "Error: Please provide numbers only!"
    else:
        return f"Result: {result}"
    finally:
        print(f"  [Checked division: {a} / {b}]")

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide(10, "hi"))

def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative!")
    return f"Age set to {age}"

try:
    print(set_age(-5))
except ValueError as err:
    print("Caught custom error:", err)

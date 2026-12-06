"""
02 - Strings and Numbers
------------------------
Strings = text. Numbers = int & float.
Run: python 02_strings_and_numbers.py
"""

# --- STRINGS ---
msg = "  Hello, Python Developer!  "

print("--- String Tricks ---")
print("Clean spaces :", msg.strip())
print("UPPERCASE    :", msg.strip().upper())
print("lowercase    :", msg.strip().lower())
print("Replace word :", msg.strip().replace("Python", "DEVFORGE"))
print("Split words  :", msg.strip().split(" "))

word = "DEVFORGE"
print("First 3 chars:", word[:3])
print("Last 5 chars :", word[3:])
print("Reversed     :", word[::-1])

user = "Karthik"
score = 95.678
print(f"\nPlayer {user} scored {score:.1f} marks!")

# --- NUMBERS & MATH ---
a, b = 10, 3
print("\n--- Number Operations ---")
print("Add        :", a + b)
print("Subtract   :", a - b)
print("Multiply   :", a * b)
print("Divide     :", a / b)
print("Floor Div  :", a // b)
print("Remainder  :", a % b)
print("Power      :", a ** b)
print("Round      :", round(3.14159, 2))

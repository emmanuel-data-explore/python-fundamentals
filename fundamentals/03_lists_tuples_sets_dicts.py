"""
============================================================
DEVFORGE | Building Skills. Forging Solutions.
Topic 03 : Lists, Tuples, Sets, and Dictionaries
Run      : python fundamentals/03_lists_tuples_sets_dicts.py
============================================================

Python has 4 built-in ways to store multiple items together:
1. List       [ ] -> Ordered, can be changed, allows duplicates
2. Tuple      ( ) -> Ordered, CANNOT be changed (locked)
3. Set        { } -> Unordered, NO duplicates allowed
4. Dictionary {k: v} -> Key and Value pairs (like a phone contact)
"""

# --- Example 1: List [ ] (Like a shopping list) ---
fruits = ["apple", "banana", "mango"]  # Create a list with 3 items
fruits.append("orange")                # .append() adds "orange" to the end
print("List :", fruits)                # Prints all 4 fruits
print("First:", fruits[0])             # [0] gets the 1st item (Python starts at 0)


# --- Example 2: Tuple ( ) (Locked values that never change) ---
birthday = (15, "August", 2004)        # Create a tuple using round brackets
print("\nTuple:", birthday)            # Prints: (15, 'August', 2004)
print("Month:", birthday[1])           # [1] gets the 2nd item: August


# --- Example 3: Set { } (Automatically removes duplicates) ---
numbers = {1, 2, 2, 3, 3, 3}           # Notice 2 and 3 are repeated
print("\nSet (no duplicates):", numbers)  # Prints: {1, 2, 3}


# --- Example 4: Dictionary {key: value} (Like a contact card) ---
contact = {
    "name": "Priya",                   # Key "name" -> Value "Priya"
    "phone": "9876543210"              # Key "phone" -> Value "9876543210"
}
contact["city"] = "Madurai"            # Add a new key "city" with value "Madurai"
print("\nDictionary:", contact)        # Prints the whole dictionary
print("Name:", contact["name"])        # Look up value using its key "name"


"""
Sample Output:
--------------
List : ['apple', 'banana', 'mango', 'orange']
First: apple

Tuple: (15, 'August', 2004)
Month: August

Set (no duplicates): {1, 2, 3}

Dictionary: {'name': 'Priya', 'phone': '9876543210', 'city': 'Madurai'}
Name: Priya

Practice Task:
--------------
Create a dictionary called 'book' with keys "title", "author", and "pages".
Print only the "title", then add a new key "price" and print the dictionary.
"""

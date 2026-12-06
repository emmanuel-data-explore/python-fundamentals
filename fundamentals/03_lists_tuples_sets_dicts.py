"""
03 - Lists, Tuples, Sets, and Dictionaries
------------------------------------------
Python's 4 built-in data containers.
Run: python 03_lists_tuples_sets_dicts.py
"""

# 1. LIST -> Ordered, changeable, allows duplicates [ ]
fruits = ["apple", "banana", "mango"]
fruits.append("orange")
fruits[1] = "grapes"
print("List :", fruits, "| First:", fruits[0])

# 2. TUPLE -> Ordered, CANNOT be changed (locked) ( )
coordinates = (13.08, 80.27)
print("Tuple:", coordinates, "| Lat:", coordinates[0])

# 3. SET -> Unordered, NO duplicates { }
tags = {"python", "ai", "python", "web", "ai"}
tags.add("fastapi")
print("Set  :", tags)

# 4. DICTIONARY -> Key : Value pairs {key: value}
student = {
    "name": "Priya",
    "role": "Backend Dev",
    "skills": ["Python", "SQL"]
}
student["level"] = "Pro"
print("Dict :", student)
print("Name :", student["name"])
print("Safe :", student.get("phone", "Not provided"))

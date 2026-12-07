"""
============================================================
DEVFORGE | Building Skills. Forging Solutions.
Topic 10 : Object-Oriented Programming (OOP)
Run      : python fundamentals/10_object_oriented_programming.py
============================================================

OOP organizes code around real-world things:
- Class  : A blueprint or template (example: Car blueprint)
- Object : A real thing built from that blueprint (example: My Car)
- __init__: Runs automatically when a new object is created to set its data
- self   : Refers to the current object itself
"""

# --- Example 1: Creating a Simple Class and Object ---
class Dog:                              # Blueprint named 'Dog'
    def __init__(self, name):           # Runs when we create a Dog
        self.name = name                # Save 'name' inside this dog object

    def bark(self):                     # A method (action) the dog can do
        print(self.name, "says Woof!")  # Uses this dog's own name

my_dog = Dog("Bruno")                   # Create a real Dog object named Bruno
my_dog.bark()                           # Call the bark() action on Bruno


# --- Example 2: Creating Multiple Objects from One Class ---
class Student:                          # Blueprint named 'Student'
    def __init__(self, name, marks):    # Each student has a name and marks
        self.name = name                # Store name
        self.marks = marks              # Store marks

    def show_info(self):                # Method to display student details
        print(f"Student: {self.name} | Marks: {self.marks}")

s1 = Student("Kavin", 88)               # Create 1st student object
s2 = Student("Riya", 95)                # Create 2nd student object

print()
s1.show_info()                          # Prints Kavin's info
s2.show_info()                          # Prints Riya's info


"""
Sample Output:
--------------
Bruno says Woof!

Student: Kavin | Marks: 88
Student: Riya | Marks: 95

Practice Task:
--------------
Create a class Phone with __init__(self, brand, price) and a method
show_phone(self) that prints the brand and price. Create 1 Phone and call it!
"""

# Topic 10: Object-Oriented Programming (OOP)

> **DEVFORGE** — *Building Skills. Forging Solutions.*

## 1. Simple Explanation
Object-Oriented Programming (OOP) is a way to organize code around **real-world things** instead of just loose variables and functions.
- **Class**: A **blueprint** or template (for example, a house blueprint).
- **Object**: A **real thing** built from that blueprint (for example, House #1 and House #2).
- **Attributes**: Data inside the object (like `color`, `name`).
- **Methods**: Functions inside the object (things it can *do*, like `bark()` or `drive()`).

---

## 2. Real-World Example
Think of a **Car Blueprint** (`class Car`):
- Every car has a `brand` and `speed` (attributes), and can `drive()` (method).
- From that one blueprint, you can create many real cars (objects): a red Tata Nexon, a white Swift, etc.

---

## 3. Simple Python Programs

### Program 1: Your First Class and Object
```python
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(self.name, "says Woof!")

my_dog = Dog("Bruno")
my_dog.bark()
```
**Line-by-Line Explanation:**
- Line 1: `class Dog:` creates a blueprint named `Dog`.
- Line 2–3: `__init__` runs automatically when a new Dog is created; `self.name = name` saves the dog's name inside this object.
- Line 5–6: `bark(self)` is a method (action) that prints the dog's name and `"says Woof!"`.
- Line 8: `my_dog = Dog("Bruno")` creates a real `Dog` object named `"Bruno"`.
- Line 9: `my_dog.bark()` calls the `bark` action on `my_dog`.

**Expected Output:**
```text
Bruno says Woof!
```

---

### Program 2: Creating Multiple Objects from One Class
```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

s1 = Student("Kavin", 88)
s2 = Student("Riya", 95)
print(s1.name, s1.marks)
print(s2.name, s2.marks)
```
**Line-by-Line Explanation:**
- Line 1–4: Defines a `Student` blueprint with `name` and `marks`.
- Line 6: Creates student `s1` (`Kavin`, `88`).
- Line 7: Creates student `s2` (`Riya`, `95`).
- Line 8–9: Prints each student's data separately.

**Expected Output:**
```text
Kavin 88
Riya 95
```

---

## 4. Practice Exercise
Create a `class Phone` with `__init__(self, brand, price)` and a method `show_info(self)` that prints `"Brand: <brand>, Price: <price>"`. Create one `Phone` object and call `show_info()`.

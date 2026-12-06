# Topic 09: Modules and Packages

> **DEVFORGE** — *Building Skills. Forging Solutions.*

## 1. Simple Explanation
- A **Module** is simply any `.py` file containing Python code (functions, variables) that you can reuse in another file using `import`.
- A **Package** is a folder containing multiple modules together.
Python already comes with many built-in modules (like `math` and `random`), and you can also import your own `.py` files!

---

## 2. Real-World Example
Think of a **toolbox**:
- Instead of building a hammer or screwdriver from scratch every time you fix something, you open your toolbox (`import math`) and use the tool you need (`math.sqrt(25)`).

---

## 3. Simple Python Programs

### Program 1: Using the Built-in `math` Module
```python
import math
print(math.sqrt(25))
print(math.pi)
```
**Line-by-Line Explanation:**
- Line 1: `import math` loads Python's built-in math toolkit.
- Line 2: `math.sqrt(25)` calculates the square root of `25` (`5.0`).
- Line 3: `math.pi` gives the value of Pi (`3.14159...`).

**Expected Output:**
```text
5.0
3.141592653589793
```

---

### Program 2: Importing One Specific Tool (`from ... import ...`)
```python
from random import randint
lucky = randint(1, 10)
print("Lucky number:", lucky)
```
**Line-by-Line Explanation:**
- Line 1: Imports only the `randint` function from the `random` module.
- Line 2: `randint(1, 10)` picks a random whole number between `1` and `10`.
- Line 3: Prints the random number.

**Expected Output:**
```text
Lucky number: 7   (your number may vary!)
```

---

### Program 3: Importing Your Own File (`helper_tools.py`)
Suppose `helper_tools.py` has:
```python
def greet(name):
    return f"Hi {name}!"
```
In your main file:
```python
import helper_tools
print(helper_tools.greet("DEVFORGE"))
```
**Line-by-Line Explanation:**
- Line 1: Loads your own file `helper_tools.py` (in the same folder).
- Line 2: Calls the `greet` function inside `helper_tools` and prints the result.

**Expected Output:**
```text
Hi DEVFORGE!
```

---

## 4. Practice Exercise
Import the `datetime` module (`from datetime import date`) and print today's date using `date.today()`.

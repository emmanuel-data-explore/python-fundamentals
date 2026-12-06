# Topic 01: Variables and Data Types

> **DEVFORGE** — *Building Skills. Forging Solutions.*

## 1. Simple Explanation
Imagine you have empty boxes in your room. You put a **label** on a box (for example, `age`) and put something inside it (for example, `20`).
- In Python, that labeled box is called a **Variable**.
- What you put inside the box (a word, a whole number, a decimal number, or True/False) is called a **Data Type**.

The 4 main data types for beginners:
1. **`str` (String)**: Text inside quotes, like `"Arjun"` or `'Hello'`.
2. **`int` (Integer)**: Whole numbers without decimals, like `20` or `-5`.
3. **`float` (Float)**: Numbers with a decimal point, like `9.5` or `99.99`.
4. **`bool` (Boolean)**: Only two choices: `True` or `False` (always starts with a capital letter).

---

## 2. Real-World Example
Think about your **student ID card**:
- Your **Name** is text (`str`) -> `"Karthik"`
- Your **Roll Number** is a whole number (`int`) -> `104`
- Your **Height in feet** is a decimal (`float`) -> `5.8`
- **Is your card active?** is yes/no (`bool`) -> `True`

---

## 3. Simple Python Programs

### Program 1: Storing and Printing Variables
```python
name = "Asha"
age = 19
print(name)
print(age)
```
**Line-by-Line Explanation:**
- Line 1: `name = "Asha"` creates a box named `name` and puts the text `"Asha"` inside it.
- Line 2: `age = 19` creates a box named `age` and puts the whole number `19` inside it.
- Line 3: `print(name)` shows what is inside `name` on the screen.
- Line 4: `print(age)` shows what is inside `age` on the screen.

**Expected Output:**
```text
Asha
19
```

---

### Program 2: Checking Data Types with `type()`
```python
price = 49.50
in_stock = True
print(type(price))
print(type(in_stock))
```
**Line-by-Line Explanation:**
- Line 1: `price = 49.50` stores a decimal number (`float`).
- Line 2: `in_stock = True` stores a yes/no value (`bool`).
- Line 3: `type(price)` asks Python "what kind of data is `price`?", and `print(...)` displays it.
- Line 4: `type(in_stock)` asks Python the data type of `in_stock` and prints it.

**Expected Output:**
```text
<class 'float'>
<class 'bool'>
```

---

### Program 3: Changing a Variable's Value
```python
score = 10
print("Start:", score)
score = 25
print("Now:", score)
```
**Line-by-Line Explanation:**
- Line 1: `score = 10` sets `score` to `10`.
- Line 2: `print("Start:", score)` prints the label `"Start:"` followed by `10`.
- Line 3: `score = 25` replaces the old value (`10`) with a new value (`25`).
- Line 4: `print("Now:", score)` prints `"Now:"` followed by `25`.

**Expected Output:**
```text
Start: 10
Now: 25
```

---

## 4. Practice Exercise
Create 3 variables for your favorite movie:
1. `movie_name` (text)
2. `release_year` (whole number)
3. `rating` (decimal number, e.g. `8.5`)

Print all three variables and their types using `print()` and `type()`.

# Topic 02: Strings and Numbers

> **DEVFORGE** — *Building Skills. Forging Solutions.*

## 1. Simple Explanation
- **Strings** are pieces of text wrapped in quotes (`"hello"` or `'hello'`). You can make them uppercase, lowercase, join them together, or count their letters.
- **Numbers** let Python act like a super-fast calculator: you can add (`+`), subtract (`-`), multiply (`*`), and divide (`/`).

---

## 2. Real-World Example
On an **online shopping checkout page**:
- Your **Name** (`"ravi kumar"`) is a string that the website cleans up to `"Ravi Kumar"`.
- Your **Item price** (`250`) and **Quantity** (`3`) are numbers multiplied together to get `750`.

---

## 3. Simple Python Programs

### Program 1: Basic String Tricks
```python
city = "chennai"
print(city.upper())
print(len(city))
```
**Line-by-Line Explanation:**
- Line 1: `city = "chennai"` saves the text `"chennai"` in `city`.
- Line 2: `city.upper()` converts all letters to CAPITAL letters, and `print(...)` shows it.
- Line 3: `len(city)` counts how many characters are in `"chennai"` (`7`).

**Expected Output:**
```text
CHENNAI
7
```

---

### Program 2: Simple Math with Numbers
```python
apples = 5
price_each = 20
total = apples * price_each
print("Total cost:", total)
```
**Line-by-Line Explanation:**
- Line 1: `apples = 5` stores `5`.
- Line 2: `price_each = 20` stores `20`.
- Line 3: `total = apples * price_each` multiplies `5` by `20` and stores `100` in `total`.
- Line 4: `print("Total cost:", total)` displays the message and `100`.

**Expected Output:**
```text
Total cost: 100
```

---

### Program 3: Mixing Strings and Numbers with f-strings
```python
name = "Meena"
marks = 92
print(f"{name} scored {marks} marks!")
```
**Line-by-Line Explanation:**
- Line 1: `name = "Meena"` stores the name.
- Line 2: `marks = 92` stores the number.
- Line 3: `f"..."` is an **f-string** (formatted string). Putting `{name}` and `{marks}` inside `{}` drops their values straight into the sentence.

**Expected Output:**
```text
Meena scored 92 marks!
```

---

## 4. Practice Exercise
Store your `first_name` in one variable and your `birth_year` in another. Calculate your approximate age (`2026 - birth_year`) and print a sentence using an f-string like: `"Hello <name>, you are around <age> years old."`

# Topic 07: Exception Handling (`try` / `except`)

> **DEVFORGE** — *Building Skills. Forging Solutions.*

## 1. Simple Explanation
Sometimes a program runs into a mistake (called an **Exception** or error), like dividing by `0` or typing letters when a number was expected.
Without protection, your whole program **crashes**.
With `try` and `except`, you tell Python:
- **`try`**: "Try running this code."
- **`except`**: "If an error happens, don't crash — run this backup message instead!"

---

## 2. Real-World Example
Think of a **safety net under a trapeze artist**:
- Normally they swing across (`try`).
- If they slip (an error happens), the safety net (`except`) catches them safely instead of letting them fall.

---

## 3. Simple Python Programs

### Program 1: Preventing a Divide-by-Zero Crash
```python
try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("Oops! You cannot divide by zero.")
```
**Line-by-Line Explanation:**
- Line 1: `try:` starts the protected block.
- Line 2: `10 / 0` causes a `ZeroDivisionError`.
- Line 3: Skipped immediately because Line 2 failed.
- Line 4: `except ZeroDivisionError:` catches that specific error.
- Line 5: Prints a friendly message instead of crashing.

**Expected Output:**
```text
Oops! You cannot divide by zero.
```

---

### Program 2: Handling Bad Number Conversion
```python
text = "abc"
try:
    number = int(text)
    print("Number is:", number)
except ValueError:
    print("That is not a valid number!")
```
**Line-by-Line Explanation:**
- Line 1: `text` holds `"abc"`.
- Line 2–3: `int("abc")` fails with a `ValueError` because `"abc"` cannot become an integer.
- Line 5–6: `except ValueError:` catches it and prints `"That is not a valid number!"`.

**Expected Output:**
```text
That is not a valid number!
```

---

### Program 3: Using `finally` (Always Runs)
```python
try:
    print("Opening connection...")
    x = 10 / 2
    print("Result:", x)
except ZeroDivisionError:
    print("Error!")
finally:
    print("Closing connection.")
```
**Line-by-Line Explanation:**
- Line 1–4: Runs cleanly (`10 / 2` = `5.0`).
- Line 5–6: Skipped because there was no error.
- Line 7–8: `finally:` **always** runs at the end, whether there was an error or not.

**Expected Output:**
```text
Opening connection...
Result: 5.0
Closing connection.
```

---

## 4. Practice Exercise
Write a `try / except` block that tries to convert `"hello"` into an `int` using `int("hello")`. If it fails with `ValueError`, print `"Please enter digits only!"`.

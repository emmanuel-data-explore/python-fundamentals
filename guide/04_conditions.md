# Topic 04: Conditions (`if`, `elif`, `else`)

> **DEVFORGE** — *Building Skills. Forging Solutions.*

## 1. Simple Explanation
Conditions let your program **make decisions**.
- `if` checks the first rule.
- `elif` ("else if") checks another rule if the first one was False.
- `else` runs when none of the rules above were True.

Important: Python uses **indentation** (4 spaces at the start of a line) to know which code belongs inside the `if`.

---

## 2. Real-World Example
Think of a **traffic light**:
- `if` light is `"green"` -> Go!
- `elif` light is `"yellow"` -> Slow down!
- `else` -> Stop!

---

## 3. Simple Python Programs

### Program 1: Simple `if / else`
```python
age = 20
if age >= 18:
    print("You can vote!")
else:
    print("Too young to vote.")
```
**Line-by-Line Explanation:**
- Line 1: Sets `age` to `20`.
- Line 2: Checks if `age` is greater than or equal to `18`. (`20 >= 18` is True!)
- Line 3: Indented line runs because the `if` check was True.
- Line 4–5: Skipped because the `if` block already ran.

**Expected Output:**
```text
You can vote!
```

---

### Program 2: Using `if / elif / else`
```python
score = 78
if score >= 90:
    print("Grade A+")
elif score >= 70:
    print("Grade A")
else:
    print("Keep practicing!")
```
**Line-by-Line Explanation:**
- Line 1: Sets `score` to `78`.
- Line 2: Checks `78 >= 90` -> False, so it skips Line 3.
- Line 4: Checks `78 >= 70` -> True!
- Line 5: Prints `"Grade A"` and skips `else`.

**Expected Output:**
```text
Grade A
```

---

### Program 3: Checking Two Things with `and`
```python
has_id = True
is_member = False
if has_id and is_member:
    print("VIP Access")
else:
    print("Guest Access")
```
**Line-by-Line Explanation:**
- Line 1–2: Sets two boolean (`True`/`False`) variables.
- Line 3: `and` means **both** must be `True`. Since `is_member` is `False`, the whole check is `False`.
- Line 5–6: Runs the `else` block and prints `"Guest Access"`.

**Expected Output:**
```text
Guest Access
```

---

## 4. Practice Exercise
Write a program with a variable `temperature = 35`.
- If `temperature > 30`, print `"It is hot!"`
- Else if `temperature >= 20`, print `"Nice weather!"`
- Else, print `"It is cold!"`

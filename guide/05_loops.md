# Topic 05: Loops (`for` and `while`)

> **DEVFORGE** — *Building Skills. Forging Solutions.*

## 1. Simple Explanation
A **Loop** repeats a block of code automatically so you don't have to copy-paste it 100 times.
- **`for` loop**: Use when you know what you want to repeat over (like every item in a list, or numbers `1` to `5`).
- **`while` loop**: Use when you want to keep repeating **as long as** a condition is `True`.

---

## 2. Real-World Example
- **`for` loop**: Calling out attendance for every student in a class list, one by one.
- **`while` loop**: Pouring water into a glass *while* the glass is not full yet.

---

## 3. Simple Python Programs

### Program 1: Looping Over a List (`for`)
```python
fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print("I like", fruit)
```
**Line-by-Line Explanation:**
- Line 1: Creates a list of 3 fruits.
- Line 2: Picks one item at a time from `fruits` and temporarily calls it `fruit`.
- Line 3: Prints `"I like"` with the current `fruit`. Runs 3 times total.

**Expected Output:**
```text
I like apple
I like banana
I like mango
```

---

### Program 2: Counting with `range()`
```python
for num in range(1, 4):
    print("Step:", num)
```
**Line-by-Line Explanation:**
- Line 1: `range(1, 4)` generates `1, 2, 3` (it stops *before* the end number `4`).
- Line 2: Prints `"Step:"` and the current number each time.

**Expected Output:**
```text
Step: 1
Step: 2
Step: 3
```

---

### Program 3: `while` Loop
```python
count = 1
while count <= 3:
    print("Count is", count)
    count = count + 1
```
**Line-by-Line Explanation:**
- Line 1: Starts `count` at `1`.
- Line 2: Keeps looping as long as `count <= 3` is True.
- Line 3: Prints the current `count`.
- Line 4: Adds `1` to `count` so the loop eventually stops at `4` (without this line, it would loop forever!).

**Expected Output:**
```text
Count is 1
Count is 2
Count is 3
```

---

## 4. Practice Exercise
Use a `for` loop and `range(1, 6)` to print the numbers `1` to `5`, each multiplied by `2` (so it prints `2, 4, 6, 8, 10`).

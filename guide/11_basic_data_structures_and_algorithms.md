# Topic 11: Basic Data Structures and Algorithms

> **DEVFORGE** — *Building Skills. Forging Solutions.*

## 1. Simple Explanation
- **Data Structure**: A smart way to store and organize data so it's easy to use (like a Stack or Queue).
- **Algorithm**: A clear, step-by-step recipe to solve a problem (like searching for a name or sorting numbers from smallest to largest).

Two beginner data structures:
1. **Stack (LIFO — Last In, First Out)**: Like a stack of plates — the last plate you put on top is the first one you take off.
2. **Queue (FIFO — First In, First Out)**: Like a ticket line — the first person in line is served first.

---

## 2. Real-World Example
- **Stack**: The **Undo (`Ctrl+Z`)** button in an editor — it undoes your *most recent* action first.
- **Queue**: A **printer queue** — the first document sent to print is printed first.
- **Algorithm (Searching)**: Looking up a word in a dictionary by opening the middle page instead of checking page 1, 2, 3...

---

## 3. Simple Python Programs

### Program 1: Stack (Last In, First Out)
```python
stack = []
stack.append("Page 1")
stack.append("Page 2")
last = stack.pop()
print("Removed:", last)
print("Left:", stack)
```
**Line-by-Line Explanation:**
- Line 1: Creates an empty list to act as a stack.
- Line 2–3: `.append()` pushes `"Page 1"` then `"Page 2"` onto the top.
- Line 4: `.pop()` removes and returns the **top** item (`"Page 2"`).
- Line 5–6: Shows what was removed and what remains.

**Expected Output:**
```text
Removed: Page 2
Left: ['Page 1']
```

---

### Program 2: Linear Search (Finding an Item)
```python
nums = [12, 45, 7, 23]
target = 7
for index, value in enumerate(nums):
    if value == target:
        print("Found at index:", index)
```
**Line-by-Line Explanation:**
- Line 1: A list of 4 numbers.
- Line 2: We want to find `7`.
- Line 3: `enumerate(nums)` gives both the position (`index`) and the number (`value`).
- Line 4–5: Checks if `value` equals `7`; when it matches at position `2`, it prints `"Found at index: 2"`.

**Expected Output:**
```text
Found at index: 2
```

---

### Program 3: Sorting Numbers Easily
```python
scores = [50, 10, 40, 20]
scores.sort()
print("Sorted:", scores)
```
**Line-by-Line Explanation:**
- Line 1: An unsorted list of numbers.
- Line 2: `.sort()` arranges the list from smallest to largest.
- Line 3: Prints the sorted list.

**Expected Output:**
```text
Sorted: [10, 20, 40, 50]
```

---

## 4. Practice Exercise
Create a list `tasks = []`. Add `"Task A"`, `"Task B"`, `"Task C"` using `.append()`. Then remove the **first** item (`tasks.pop(0)`) like a Queue and print both the removed item and the remaining list.

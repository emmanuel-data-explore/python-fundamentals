# Topic 03: Lists, Tuples, Sets, and Dictionaries

> **DEVFORGE** — *Building Skills. Forging Solutions.*

## 1. Simple Explanation
Instead of creating 10 separate variables for 10 items, Python gives you 4 containers:
1. **List `[ ]`**: An ordered list you **can change** (like a to-do list).
2. **Tuple `( )`**: An ordered list you **cannot change** (locked values, like GPS coordinates).
3. **Set `{ }`**: A bag of items with **no duplicates** (repeats are removed automatically).
4. **Dictionary `{key: value}`**: A pair of label + value (like a phone contact: `"Name": "Phone Number"`).

---

## 2. Real-World Example
- **List**: Your shopping cart `["milk", "bread", "eggs"]` — you can add or remove items.
- **Tuple**: Your birthday `(15, "August", 2004)` — it never changes.
- **Set**: Unique tags on an Instagram post `{"python", "coding"}`.
- **Dictionary**: A contact card `{"name": "Arun", "phone": "9876543210"}`.

---

## 3. Simple Python Programs

### Program 1: Working with a List
```python
colors = ["red", "blue"]
colors.append("green")
print(colors)
print(colors[0])
```
**Line-by-Line Explanation:**
- Line 1: Creates a list `colors` with 2 items.
- Line 2: `.append("green")` adds `"green"` to the end of the list.
- Line 3: Prints the whole list.
- Line 4: `colors[0]` gets the **first** item (Python starts counting at `0`, not `1`!).

**Expected Output:**
```text
['red', 'blue', 'green']
red
```

---

### Program 2: Tuple and Set
```python
point = (10, 20)
numbers = {1, 2, 2, 3}
print("Tuple:", point)
print("Set:", numbers)
```
**Line-by-Line Explanation:**
- Line 1: `point = (10, 20)` creates a locked tuple with two numbers.
- Line 2: `numbers = {1, 2, 2, 3}` creates a set. Notice `2` appears twice.
- Line 3: Prints the tuple `(10, 20)`.
- Line 4: Prints the set `{1, 2, 3}` — Python automatically removes the duplicate `2`.

**Expected Output:**
```text
Tuple: (10, 20)
Set: {1, 2, 3}
```

---

### Program 3: Using a Dictionary
```python
user = {"name": "Deepa", "city": "Madurai"}
print(user["name"])
user["role"] = "Student"
print(user)
```
**Line-by-Line Explanation:**
- Line 1: Creates a dictionary with keys `"name"` and `"city"`.
- Line 2: `user["name"]` looks up the value for `"name"` (`"Deepa"`).
- Line 3: Adds a new key `"role"` with value `"Student"`.
- Line 4: Prints the updated dictionary.

**Expected Output:**
```text
Deepa
{'name': 'Deepa', 'city': 'Madurai', 'role': 'Student'}
```

---

## 4. Practice Exercise
Create a dictionary called `book` with keys `"title"`, `"author"`, and `"pages"`. Print only the `"title"`, then add a new key `"rating"` and print the whole dictionary.

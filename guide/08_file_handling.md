# Topic 08: File Handling

> **DEVFORGE** — *Building Skills. Forging Solutions.*

## 1. Simple Explanation
Normally, when a Python program finishes, everything in its variables disappears.
**File Handling** lets your program save data to a file on your computer (like `.txt`) and read it back later.
We use `with open(filename, mode) as file:`:
- `"w"` = **Write** (creates a new file or overwrites an existing one)
- `"a"` = **Append** (adds new lines to the end without erasing old ones)
- `"r"` = **Read** (opens the file to read its text)

---

## 2. Real-World Example
Think of a **personal diary**:
- Opening it to write today's entry is `"a"` (append).
- Reading yesterday's entry is `"r"` (read).
- Buying a brand new notebook and writing page 1 is `"w"` (write).

---

## 3. Simple Python Programs

### Program 1: Writing to a File
```python
with open("note.txt", "w") as f:
    f.write("Hello DEVFORGE!\n")
    f.write("Learning Python is fun.")
```
**Line-by-Line Explanation:**
- Line 1: Opens (or creates) `note.txt` in write (`"w"`) mode and calls it `f`. `with` automatically closes the file when done.
- Line 2: Writes `"Hello DEVFORGE!"` plus a newline (`\n`).
- Line 3: Writes `"Learning Python is fun."` on the next line.

**Expected Output:**
*(Nothing prints on screen, but `note.txt` is created with those 2 lines.)*

---

### Program 2: Reading from a File
```python
with open("note.txt", "r") as f:
    content = f.read()
print(content)
```
**Line-by-Line Explanation:**
- Line 1: Opens `note.txt` in read (`"r"`) mode.
- Line 2: `f.read()` reads all the text from the file into the variable `content`.
- Line 3: Prints the text on the screen.

**Expected Output:**
```text
Hello DEVFORGE!
Learning Python is fun.
```

---

### Program 3: Appending a New Line
```python
with open("note.txt", "a") as f:
    f.write("\nDay 1 complete!")
```
**Line-by-Line Explanation:**
- Line 1: Opens `note.txt` in append (`"a"`) mode so existing text is kept safe.
- Line 2: Adds `Day 1 complete!` on a new line at the bottom of the file.

**Expected Output:**
*(Adds `\nDay 1 complete!` to the end of `note.txt`.)*

---

## 4. Practice Exercise
Write a program that creates a file called `goals.txt`, writes your name and one learning goal into it, and then reads the file back and prints it.

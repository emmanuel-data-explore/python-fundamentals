# Topic 06: Functions

> **DEVFORGE** — *Building Skills. Forging Solutions.*

## 1. Simple Explanation
A **Function** is a named, reusable mini-program inside your program.
- You define it once using the keyword `def`.
- You can give it inputs (called **parameters**).
- It can give back an answer using `return`.

---

## 2. Real-World Example
Think of a **juicer machine**:
- You put in **fruit** (input / parameter).
- The machine blends it (the function's code).
- It gives you **juice** (`return` value).
You can use the same juicer anytime without rebuilding it!

---

## 3. Simple Python Programs

### Program 1: A Simple Greeting Function
```python
def say_hi():
    print("Welcome to DEVFORGE!")

say_hi()
say_hi()
```
**Line-by-Line Explanation:**
- Line 1: `def say_hi():` defines a new function named `say_hi`. (Nothing runs yet!)
- Line 2: The indented code inside `say_hi` prints a message.
- Line 4–5: `say_hi()` **calls** (runs) the function twice.

**Expected Output:**
```text
Welcome to DEVFORGE!
Welcome to DEVFORGE!
```

---

### Program 2: Function with an Input (Parameter)
```python
def greet_user(name):
    print("Hello,", name)

greet_user("Surya")
greet_user("Nila")
```
**Line-by-Line Explanation:**
- Line 1: `def greet_user(name):` creates a function that expects one input called `name`.
- Line 2: Prints `"Hello,"` followed by whatever `name` was passed in.
- Line 4: Calls the function with `"Surya"`.
- Line 5: Calls the function again with `"Nila"`.

**Expected Output:**
```text
Hello, Surya
Hello, Nila
```

---

### Program 3: Function That Returns an Answer
```python
def add_numbers(a, b):
    return a + b

answer = add_numbers(10, 5)
print("Sum is:", answer)
```
**Line-by-Line Explanation:**
- Line 1: Defines `add_numbers` taking two inputs: `a` and `b`.
- Line 2: `return a + b` sends the sum back to whoever called the function.
- Line 4: Calls `add_numbers(10, 5)` and saves the returned `15` into `answer`.
- Line 5: Prints `"Sum is: 15"`.

**Expected Output:**
```text
Sum is: 15
```

---

## 4. Practice Exercise
Write a function called `square(num)` that takes one number `num` and **returns** `num * num`. Call it with `6` and print the result.

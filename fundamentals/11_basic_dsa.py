"""
============================================================
DEVFORGE | Building Skills. Forging Solutions.
Topic 11 : Basic Data Structures and Algorithms
Run      : python fundamentals/11_basic_dsa.py
============================================================

- Data Structure : A smart way to organize data (Stack, Queue)
- Algorithm      : A step-by-step recipe to solve a problem (Search, Sort)
"""

# --- Example 1: Stack (LIFO: Last In, First Out - like a stack of plates) ---
stack = []                              # Start with an empty list
stack.append("Page 1")                  # Put Page 1 on top
stack.append("Page 2")                  # Put Page 2 on top
last_page = stack.pop()                 # .pop() removes the TOP item (Page 2)
print("Stack removed:", last_page)      # Prints: Stack removed: Page 2
print("Stack left   :", stack)          # Prints: ['Page 1']


# --- Example 2: Queue (FIFO: First In, First Out - like a ticket line) ---
queue = ["User A", "User B", "User C"]  # People waiting in line
first_user = queue.pop(0)               # .pop(0) serves the FIRST person
print("\nQueue served:", first_user)    # Prints: Queue served: User A
print("Queue left  :", queue)           # Prints: ['User B', 'User C']


# --- Example 3: Linear Search (Finding an item one by one) ---
numbers = [12, 45, 7, 23]               # List of numbers
target = 7                              # Number we want to find

for index in range(len(numbers)):       # Check each position: 0, 1, 2, 3
    if numbers[index] == target:        # Does this position match 7?
        print(f"\nFound {target} at index {index}")  # Found at index 2!


# --- Example 4: Sorting a List ---
scores = [50, 10, 40, 20]               # Unsorted numbers
scores.sort()                           # .sort() arranges smallest to largest
print("\nSorted scores:", scores)       # Prints: [10, 20, 40, 50]


"""
Sample Output:
--------------
Stack removed: Page 2
Stack left   : ['Page 1']

Queue served: User A
Queue left  : ['User B', 'User C']

Found 7 at index 2

Sorted scores: [10, 20, 40, 50]

Practice Task:
--------------
Create a list tasks = ["Email", "Code", "Sleep"].
Use .pop(0) to remove and print the first task (like a Queue),
then print the remaining tasks!
"""

"""
============================================================
DEVFORGE | Building Skills. Forging Solutions.
Topic 05 : Loops (for & while)
Run      : python fundamentals/05_loops.py
============================================================

Loops repeat code automatically so you don't write the same lines again.
- for loop   : repeats over a list or a range of numbers
- while loop : keeps repeating as long as a condition is True
"""

# --- Example 1: 'for' loop over a list ---
fruits = ["apple", "banana", "mango"]   # A list of 3 items

print("--- Fruit List ---")
for fruit in fruits:                    # Picks one item at a time into 'fruit'
    print("I like", fruit)              # Prints each fruit one by one


# --- Example 2: 'for' loop with range() ---
print("\n--- Counting 1 to 3 ---")
for number in range(1, 4):              # range(1, 4) gives 1, 2, 3 (stops before 4)
    print("Step:", number)              # Prints Step: 1, Step: 2, Step: 3


# --- Example 3: 'while' loop ---
print("\n--- While Loop ---")
count = 1                               # Start count at 1
while count <= 3:                       # Keep looping while count is 3 or less
    print("Count is", count)            # Print current count
    count = count + 1                   # Add 1 to count (so loop stops at 4!)


"""
Sample Output:
--------------
--- Fruit List ---
I like apple
I like banana
I like mango

--- Counting 1 to 3 ---
Step: 1
Step: 2
Step: 3

--- While Loop ---
Count is 1
Count is 2
Count is 3

Practice Task:
--------------
Use a 'for' loop with range(1, 6) to print numbers 1 to 5 multiplied by 2
(Expected: 2, 4, 6, 8, 10).
"""

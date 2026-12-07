"""
============================================================
DEVFORGE | Building Skills. Forging Solutions.
Topic 08 : File Handling
Run      : python fundamentals/08_file_handling.py
============================================================

File handling lets your program save text to a file and read it back later.
Modes in open(filename, mode):
- "w" -> Write  (creates a new file, or overwrites old text)
- "a" -> Append (adds new text to the end without erasing old text)
- "r" -> Read   (reads text from an existing file)
"""

# --- Example 1: Writing to a File ("w") ---
# 'with open(...) as f' opens the file and closes it safely when done
with open("demo_notes.txt", "w") as f:
    f.write("Hello DEVFORGE!\n")        # '\n' moves to the next line
    f.write("Learning Python is easy.\n")


# --- Example 2: Adding a Line to the End ("a") ---
with open("demo_notes.txt", "a") as f:  # "a" keeps old text and adds below
    f.write("Day 1 complete!\n")


# --- Example 3: Reading the File Back ("r") ---
print("--- Reading demo_notes.txt ---")
with open("demo_notes.txt", "r") as f:  # Open file in read mode
    content = f.read()                  # .read() gets all text into 'content'
    print(content)                      # Print the text on screen


"""
Sample Output:
--------------
--- Reading demo_notes.txt ---
Hello DEVFORGE!
Learning Python is easy.
Day 1 complete!

Practice Task:
--------------
Create a file named "goals.txt", write your name and one goal inside it,
then open it in "r" mode and print its contents!
"""

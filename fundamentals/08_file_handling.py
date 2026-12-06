"""
08 - File Handling
------------------
Read and write files on your computer using 'with open(...)'.
Run: python 08_file_handling.py
"""

from pathlib import Path

demo_file = Path(__file__).parent / "demo_notes.txt"

with open(demo_file, "w", encoding="utf-8") as f:
    f.write("Line 1: Python file handling is super easy!\n")
    f.write("Line 2: Always use 'with open' so files close safely.\n")

with open(demo_file, "a", encoding="utf-8") as f:
    f.write("Line 3: Appended a new note!\n")

print("--- File Contents ---")
with open(demo_file, "r", encoding="utf-8") as f:
    print(f.read())

demo_file.unlink()
print("Demo file cleaned up!")

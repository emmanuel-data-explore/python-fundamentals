"""
05 - Loops (for & while)
------------------------
Repeat tasks without writing the same code again.
Run: python 05_loops.py
"""

tasks = ["Learn Python", "Build API", "Deploy App"]
print("--- Daily Tasks ---")
for index, task in enumerate(tasks, start=1):
    print(f"{index}. {task}")

print("\n--- Countdown ---")
for num in range(3, 0, -1):
    print(num)
print("Go!")

print("\n--- Battery Charge ---")
battery = 60
while battery < 100:
    battery += 20
    print(f"Charging... {battery}%")

print("\n--- Skip 3, Stop at 5 ---")
for n in range(1, 10):
    if n == 3:
        continue
    if n == 5:
        break
    print(n)

squares = [x * x for x in range(1, 6)]
print("\nSquares 1..5:", squares)

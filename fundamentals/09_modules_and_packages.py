"""
09 - Modules and Packages
-------------------------
Reuse Python's built-in tools or your own separate .py files!
Run: python 09_modules_and_packages.py
"""

import math
import random
from datetime import datetime
import helper_tools

print("--- Built-in Modules ---")
print("Square root of 64:", math.sqrt(64))
print("Random lucky num :", random.randint(1, 100))
print("Current time     :", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

print("\n--- Custom Module ---")
print(helper_tools.say_hello("DEVFORGE"))
print("App Version:", helper_tools.APP_VERSION)

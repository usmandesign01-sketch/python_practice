"""
=============================================================================
README: Day 10 — Python Built-in Modules & Import Methods
=============================================================================
Author  : Usman Khan (Swat, Pakistan)
Date    : 26-Dec-2026 to 29-Dec-2026
Journey : 60-Day Python Learning Journey
GitHub  : usmandesign01-sketch

About This File:
This file covers essential Python built-in modules and import techniques in
chronological order:
1. datetime      : Fetching the current system date and time.
2. random        : Generating random integers and selecting random items from a list.
3. os            : Inspecting current working directory, listing files, and
                   safely creating, renaming, and deleting folders with exception handling.
4. Import Styles : Practicing standard import, aliasing (as), and selective
                   import (from ... import).

Key Concepts Covered:
1. import                : Loading built-in Python modules into a script.
2. datetime.now()        : Getting the exact current date and timestamp.
3. random.randint()      : Generating random numbers within a given range.
4. os.getcwd()/listdir() : Checking the active directory path and viewing its contents.
5. os.mkdir/rename/rmdir : Managing directories safely using try/except blocks.
6. import / as / from    : Three different ways to import modules and functions.
=============================================================================
"""

# =============================================================================
# 1. The datetime Module (Date & Time Operations)
# =============================================================================
# Example 1: Getting Current Date and Time
"""
import datetime

time = datetime.datetime.now()
print("\nCurrent time: ", time)
print()
"""

# =============================================================================
# 2. The random Module (Random Numbers & Choices)
# =============================================================================
# Example 2: Generating Random Numbers and Selecting Random Items
"""
import random

print("Random Generated Number: ", random.randint(1, 100))

servers = ["Server-1", "Server-2", "Server-3", "Server-4"]
print(random.choice(servers))
"""

# =============================================================================
# 3. The os Module (Directory Inspection & Folder Management)
# =============================================================================
# Example 3: Checking Current Working Directory and Listing Files
"""
import os

# 1. Check karein ke abhi Python kis folder mein kaam kar raha hai
current_folder = os.getcwd()
print("Current Folder:", current_folder)

# 2. Is folder ke andar maujood saari files ki list dekhein
files = os.listdir()
print("All Files:", files)
"""

# Example 4: Creating Folders Safely with try/except (FileExistsError)
"""
import os

try:
    os.mkdir("hi")
    os.mkdir("module")
    os.mkdir("os")
except FileExistsError:
    print("Folder pehle se maujood hai")
"""

# Example 5: Renaming and Removing a Folder Safely
"""
import os

try:
    # os.rename("hi", "How are you")
    os.rmdir("How are you")
    print("Folder successfully removed!")
except FileNotFoundError:
    print("Folder maujood nahi hai (pehle hi delete ho chuka hai).")
"""

# =============================================================================
# 4. Three Ways to Import Modules (import, as, from ... import)
# =============================================================================
# Example 6: Demonstrating All 3 Import Styles
"""
# Tareeqa 1: Poora Toolbox Mangwana (import module_name)
import datetime
print(datetime.datetime.now())

# Tareeqa 2: Toolbox Ko Chota Naam Dena (import module_name as short_name)
import datetime as dt
print("Time", dt.datetime.now())

# Tareeqa 3: Poora Toolbox Nahi, Sirf 1 Khaas Tool Mangwana (from module import tool)
from math import sqrt
print(sqrt(16))
"""

# Example 7: Exercise on All 3 Import Styles Using math Module (Active Code)
# import math
# import math as m
# from math import pi

# print(math.pow(9, 2))
# print(m.sqrt(81))
# print(pi)

import calculator
import calculator as calc
from calculator import add

print(calculator.add(4,4))
print(calc.sub(5,3))
print(add(3,7))
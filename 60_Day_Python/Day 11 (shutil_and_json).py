"""
=============================================================================
README: Day 11 — Python Built-in Modules (shutil, sys, subprocess, json)
=============================================================================
Author  : Usman Khan (Swat, Pakistan)
Date    : 30-Dec-2026
Journey : 60-Day Python Learning Journey
GitHub  : usmandesign01-sketch

About This File:
This file covers four core Python built-in modules for file management,
system inspection, terminal execution, and structured JSON data storage in
chronological order:
1. shutil     : Copying and moving files across directories.
2. sys        : Checking Python interpreter version and operating system platform.
3. subprocess : Running Windows/Linux terminal commands directly from Python.
4. json       : Saving Python dictionaries to .json files and loading them back.

Key Concepts Covered:
1. shutil.copy() / move() : Automating file backups and directory organization.
2. sys.version / platform : Inspecting system and Python runtime details.
3. subprocess.run()       : Executing shell/terminal commands inside Python scripts.
4. json.dump() / load()   : Persisting structured dictionary data in JSON format.
=============================================================================
"""

# =============================================================================
# 1. The shutil Module (File Backup & Directory Moving)
# =============================================================================
# Example 1: Creating a File and Making a Backup Copy with shutil.copy()
"""
import shutil

with open("a.txt", "w") as file:
    file.write("Hello, World!")

shutil.copy("a.txt", "a-backup.txt")
"""

# Example 2: Moving a File into a Directory Safely with shutil.move()
"""
import os
import shutil

try:
    os.mkdir("Backup_Box")
except FileExistsError:
    print("Folder 'Backup_Box' pehle se maujood hai.")

shutil.move("a-backup.txt", "Backup_Box/a-backup.txt")
"""

# =============================================================================
# 2. The sys Module (System & Python Runtime Information)
# =============================================================================
# Example 3: Checking Python Version and OS Platform
"""
import sys

print(sys.version)
print(sys.platform)
"""

# =============================================================================
# 3. The subprocess Module (Running Terminal Commands from Python)
# =============================================================================
# Example 4: Executing Shell Commands Using subprocess.run()
"""
import subprocess

subprocess.run("echo Hello from Terminal!", shell=True)
subprocess.run("python --version", shell=True)
subprocess.run("dir", shell=True)
"""

# =============================================================================
# 4. The json Module (Saving & Loading Structured Data)
# =============================================================================
# Example 5: Saving a Dictionary to JSON and Reading It Back (Active Code)
import json

profile = {"name": "Usman", "city": "Swat", "day": 11}

with open("profile.json", "w") as f:
    json.dump(profile, f)

with open("profile.json", "r") as f:
    result = json.load(f)
    print(result["city"])

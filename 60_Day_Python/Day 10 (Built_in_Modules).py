# Date: 26-Dec-2026
# Python Built-in Modules (import)

# ==================================================================
"""
import datetime

time = datetime.datetime.now()
print("\nCurrent time: ",time)
print()
"""

# ==================================================================
"""
import random
print("Random Generated Number: ",random.randint(1, 100))

servers = ["Server-1", "Server-2", "Server-3", "Server-4"]
print(random.choice(servers))
"""

# ==================================================================
"""
import os

# 1. Check karein ke abhi Python kis folder mein kaam kar raha hai
current_folder = os.getcwd()
print("Current Folder:", current_folder)

# 2. Is folder ke andar maujood saari files ki list dekhein
files = os.listdir()
print("All Files:", files)
"""

# ==================================================================

import os

try:
    os.mkdir("hi")
    os.mkdir("module")
    os.mkdir("os")
except FileExistsError:
    print("Folder pehle se maujood hai")


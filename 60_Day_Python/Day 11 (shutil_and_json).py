# # Example 1: Creating a File and Making a Backup Copy with shutil.copy()
# """
# import shutil

# with open("a.txt", "w") as file:
#     file.write("Hello, World!")

# shutil.copy("a.txt", "a-backup.txt")
# """

# # Example 2: Moving a File into a Directory Safely with shutil.move()
# import os
# import shutil

# try:
#     os.mkdir("Backup_Box")
# except FileExistsError:
#     print("Folder 'Backup_Box' pehle se maujood hai.")

# shutil.move("a-backup.txt", "Backup_Box/a-backup.txt")


# import sys

# print(sys.version)
# print(sys.platform)


# import subprocess

# subprocess.run("echo Hello from Terminal!", shell=True)
# subprocess.run("python --version", shell=True)
# subprocess.run("dir", shell=True)



import json

profile = {"name": "Usman", "city": "Swat", "day": 11}

with open("profile.json", "w") as f:
    json.dump(profile, f)

with open("profile.json", "r") as f:
    result = json.load(f)
    print(result["city"])

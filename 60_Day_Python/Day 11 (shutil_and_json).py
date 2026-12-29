import shutil
with open("a.txt", "w") as file:
    file.write("Hello, World!")

shutil.copy("a.txt", "a-backup.txt")


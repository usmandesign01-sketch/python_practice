# Part 1: File Handling — Concept 1: Creating & Writing to a File (with open(...))

with open("example.txt", "w") as file:
    file.write("Hello, World!")

with open("example.txt", "a") as file:
    file.write("\nWelcome to day 6 of Python programming.")

with open("example.txt", "r") as file:
    content = file.read()
    print(content)
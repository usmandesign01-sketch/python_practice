# =============================================================================
# 1. File Handling — Creating, Writing ("w"), Appending ("a") & Reading ("r")
# =============================================================================

# Part 1: File Handling — Concept 1: Creating & Writing to a File (with open(...))
'''
with open("example.txt", "w") as file:
    file.write("Hello, World!")

with open("example.txt", "a") as file:
    file.write("\nWelcome to day 6 of Python programming.")

with open("example.txt", "r") as file:
    content = file.read()
    print(content)
'''

# small test
'''
with open ("example.txt", "a") as file:
    file.write("\nI am learning File Handling in Python.")
with open ("example.txt", "r") as file:
    content = file.read()
    print(content)
'''

# =============================================================================
# 2. Exception Handling — Basic try & except (ValueError)
# =============================================================================

# Part B: Exception Handling (try, except, else, finally) — Bilkul Zero Se
'''
try:
    num = int(input("Enter a number: "))
    print(f"Your number {num}")
except ValueError:
    print("Invalid Input! Please enter a number")
'''

# =============================================================================
# 3. Multiple Exceptions — Handling Two Errors (ZeroDivisionError & KeyError)
# =============================================================================

# Step: Ek try Ke Saath Do Errors Handle Karna (ZeroDivisionError + ValueError)
'''
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a/b
    print(f"Result: {result}")
except ValueError:
    print("Invalid Input! Please enter a number")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
'''

# Server Inventory Lookup (KeyError + ValueError)
'''
servers = {
    101: "Web-Server",
    102: "Database-Server",
    103: "Backup-Server"
}
try:
    server_id = int(input("Enter server ID: "))
    print(f"Server Name: {servers[server_id]}")
except KeyError:
    print("Error: Server not found.")
except ValueError:
    print("Invalid Input! Please enter a valid server ID.")
'''

# =============================================================================
# 4. Complete Control Flow — else & finally Blocks
# =============================================================================

# Last Concept: else aur finally in Exception Handling
try:
    num = int(input("Enter a number: "))
    result = 100 / num
except ValueError:
    print("Sirf numbers enter karein!")
except ZeroDivisionError:
    print("Zero se divide nahi ho sakta!")
else:
    print(f"Success! Answer is: {result}")    # Sirf tab chalega jab koi error na ho
finally:
    print("Program execution completed.")      # Yeh har haal mein chalega!

# =============================================================================
# 5. Final Mini-Project — Safe Log Reader (File Handling + Exception Handling)
# =============================================================================

try:
    filename = input("Enter file name to read: ")
    with open(filename, "r") as file:
        content = file.read()
except FileNotFoundError:
    print("File nahi mili! Naam dobara check karein.")
else:
    print(content)
finally:
    print("program finished")

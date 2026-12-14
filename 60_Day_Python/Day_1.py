# =============================================================================
# Day 1 — Python Fundamentals, Operators & Conditional Logic
# =============================================================================

# -----------------------------------------------------------------------------
# Exercise 1: Personal Information
# -----------------------------------------------------------------------------
name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")

print("\n--- User Profile ---")
print(f"Name : {name}")
print(f"Age  : {age}")
print(f"City : {city}")

# -----------------------------------------------------------------------------
# Exercise 2: Basic Calculator
# -----------------------------------------------------------------------------
print("\n--- Basic Calculator ---")
num_1 = int(input("Enter 1st number: "))
num_2 = int(input("Enter 2nd number: "))

print(f"Addition       : {num_1 + num_2}")
print(f"Subtraction    : {num_1 - num_2}")
print(f"Multiplication : {num_1 * num_2}")

if num_2 != 0:
    print(f"Division       : {num_1 / num_2:.2f}")
else:
    print("Division       : Cannot divide by zero")

# -----------------------------------------------------------------------------
# Exercise 3: Even or Odd Checker
# -----------------------------------------------------------------------------
print("\n--- Even or Odd Checker ---")
num = int(input("Enter a number: "))

if num == 0:
    print("Result: You entered 0")
elif num % 2 == 0:
    print(f"Result: {num} is an Even number")
else:
    print(f"Result: {num} is an Odd number")

# -----------------------------------------------------------------------------
# Exercise 4: F.Sc Grade Calculator
# -----------------------------------------------------------------------------
print("\n--- F.Sc Grade Calculator ---")
marks = int(input("Enter your F.Sc marks (0 - 1200): "))

if marks < 0 or marks > 1200:
    print("Error: Invalid marks entered.")
else:
    percentage = (marks * 100) / 1200

    if percentage >= 96:
        grade = "A++"
    elif percentage >= 91:
        grade = "A+"
    elif percentage >= 86:
        grade = "A"
    elif percentage >= 81:
        grade = "B++"
    elif percentage >= 76:
        grade = "B+"
    elif percentage >= 71:
        grade = "B"
    elif percentage >= 66:
        grade = "C"
    else:
        grade = "Fail"

    print(f"Percentage : {percentage:.2f}%")
    print(f"Grade      : {grade}")

# -----------------------------------------------------------------------------
# Exercise 5: Age Eligibility Categorizer
# -----------------------------------------------------------------------------
print("\n--- Age Eligibility Checker ---")
user_age = int(input("Enter your age: "))

if user_age < 0:
    print("Error: Invalid age.")
elif user_age < 13:
    print("Category: Child")
elif user_age <= 19:
    print("Category: Teenager")
elif user_age <= 59:
    print("Category: Adult")
else:
    print("Category: Senior Citizen")

# Exercise 1 — Personal information (Easy)


# User se name, age aur city input lo. Teeno print karo.

'''
name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")

print("Name:", name)
print("Age:", age)
print("City:", city)

'''
# ********************************************************************************************************************


# Exercise 2 — Calculator
# Do numbers input lo aur unka addition, subtraction, multiplication aur division print karo.

'''
num_1 = int(input("Enter 1st Number: "))
num_2 = int(input("Enter 2nd Number: "))



print(f"Addition {num_1 + num_2}")
print(f"subtraction {num_1 - num_2}")
print(f"Multiplication {num_1 * num_2}")

if num_2 != 0:
    print(f"Division {num_1 / num_2}")
else:
    print("Division by zero in not possible")

'''

# ********************************************************************************************************************

# Exercise 3 — Even or odd
# User se number lo. Check karo ke number even hai ya odd. % operator use karo.

'''
num = int(input("Enter a number: "))

if num == 0:
    print("You enter 0")

elif num % 2 == 0:
    print("The number is Even")

else:
    print("The number is Odd")

'''

# ********************************************************************************************************************


# Exercise 4 — Grade calculator
# Marks input lo aur if-elif-else se grade calculate karo.
'''
marks = int(input("Enter your F.Sc marks: "))

if marks < 0 or marks > 1200:
    print("Invalid marks")

else:
    percentage = (marks * 100) / 1200

    if percentage >= 96:
        print("Grade: A++")
    elif percentage >= 91:
        print("Grade: A+")
    elif percentage >= 86:
        print("Grade: A")
    elif percentage >= 81:
        print("Grade: B++")
    elif percentage >= 76:
        print("Grade: B+")
    elif percentage >= 71:
        print("Grade: B")
    elif percentage >= 66:
        print("Grade: C")
    else:
        print("Fail")

    # print(f"Percentage: {percentage:.2f}%")

'''



# ********************************************************************************************************************

# Exercise 5 — Age eligibility
# Challenge

# Age input lo:
# - Below 13: Child
# - 13–19: Teenager
# - 20–59: Adult
# - 60 or above: Senior citizen



age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age")

elif age < 13:
    print("Child")

elif age <=19:
    print("Teenager")

elif age <= 59:
    print("Adult")

else:
    print("Senior Citizen")

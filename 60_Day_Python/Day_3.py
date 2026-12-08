# Grade Calculator
'''
marks = int(input("Enter marks out of 100: "))

if marks < 0 or  marks > 100:
    print("Invalid marks enter")
    print("please try again")
    print()

elif marks >= 90:
    print("Grade: A+")

elif marks >= 80:
    print("Grade: A")

elif marks >= 70:
    print("Grade: B")

elif marks >= 60:
    print("Grade: C")

else:
    print("Fail")
'''
# ************************************************************************

# ATM Withdrawal
'''
user = int(input("Enter Withdrawal Money: "))
total_balance = 10000


if user <= 0 :
    print("Invalid entry. plz enter corret amount")

elif user > total_balance:
    print("Insufficient balance")
    print(f"Your balance is {total_balance}")
else:
    print(f"Withdrawal successful: {total_balance - user}")

    print(f"remaining_balance: {total_balance - user}")

'''

# ************************************************************************

# Electricity Bill Calculator
'''
user_units = int(input("Enter the number of units consumed: "))

general_unit_rate = 19 # price for less than 200 units
expensive_unit_rate = 38 # price for more than 200 units

if user_units <= 0:
    print("Invalid entry. Please enter a valid number of units.")

elif user_units <= 200:
    bill = user_units * general_unit_rate
    print(f"Electricity bill: {bill}")

else:
    bill = 200 * general_unit_rate + (user_units - 200) * expensive_unit_rate
    print(f"Electricity bill: {bill}")

'''    

# Day 3 — Final Challenge: Shopping Discount Calculator 🛒

user = int(input("Enter"))
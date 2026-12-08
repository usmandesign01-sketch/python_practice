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
actual_amount = float(input("Enter your shopping amount: "))

if actual_amount <= 0:
    print("Invalid amount")
else:
    if actual_amount >= 10000:
        discount_percent = 20
    elif actual_amount >=5000:
        discount_percent = 10
    else:
        discount_percent = 0


discount = actual_amount * (discount_percent/100)
final_amount = actual_amount - discount

print("\n=== Bill Summary ===")
print(f"Actual Amount: {actual_amount:.2f}")
print(f"Discount ({discount_percent}%): {discount:.2f}")
print(f"Final Amount: {final_amount:.2f}")

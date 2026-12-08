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


# Code ko samajhne ke liye niche explanation di gayi hai:
'''
Farz karein aapke variables mein yeh numbers save hain:
• actual_amount = 5000
• discount_percent = 10
• discount = 500
• final_amount = 4500
Ab dekhein Python in 4 lines ko kaise chalayega:

1. Pehli Line:

python
print("\n=== Bill Summary ===")
Use code with caution.
• \n ka matlab hai "New Line" (Nayi line): Yeh screen par aik khali line chhor deta hai taake bill upar wali likhai se chipak na jaye.
• Baqi === Bill Summary === bilkul waisa hi screen par likha hua aa jayega.

2. Dusri, Teesri aur Chauthi Line:

python
print(f"Actual Amount: {actual_amount:.2f}")
print(f"Discount ({discount_percent}%): {discount:.2f}")
print(f"Final Amount: {final_amount:.2f}")
Use code with caution.
In teeno lines mein 3 main cheezein hain:

A) Shuru mein f kyun lagaya hai? (f"...")

• Isay f-string kehte hain.
• Jab aap quotes " " se pehle f lagate hain, toh Python ko pata chal jata hai ke is text ke andar hum koi variable ki value dikhana chahte hain.

B) Darmiyan mein { } (Curly Brackets) kya kar rahe hain?

• Brackets ke andar jo naam likha hota hai, Python uski asal value wahan rakh deta hai.
• Maslan {discount_percent}% ki jagah Python 10% likh dega.

C) Aakhir mein :.2f ka kya matlab hai?

Paison mein aksar decimal (ishariya) ke baad 2 hindse (digits) hote hain (jaise 4500.00).
• .2 ka matlab hai: ishariya (point) ke baad 2 digits dikhao.
• f ka matlab hai: float (ishariya wala number).
• Agar final_amount mein 4500 save hai, toh :.2f usay 4500.00 bana kar dikhayega.

=== Bill Summary ===
Actual Amount: 5000.00
Discount (10%): 500.00
Final Amount: 4500.00

'''
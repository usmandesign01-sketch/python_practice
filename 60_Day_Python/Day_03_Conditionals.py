# =============================================================================
# Day 3 — Conditional Statements, Logical Operators & Slab Calculations
# =============================================================================
"""
Key Concepts Covered:
1. Comparison Operators : >, <, >=, <=, ==, !=
2. Logical Operators    : and, or, not
3. Condition Ordering   : Python executes the FIRST matching condition and skips the rest.
4. Input Validation     : Always check for invalid/negative numbers before calculating.
5. Slab-Rate Logic      : Dividing total units into chunks with different rates.
"""

# -----------------------------------------------------------------------------
# Program 1: Grade Calculator (Input Validation + Condition Ordering)
# -----------------------------------------------------------------------------
'''
marks = int(input("Enter marks out of 100: "))

if marks < 0 or marks > 100:
    print("Invalid marks entered. Please try again.")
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

# -----------------------------------------------------------------------------
# Program 2: ATM Withdrawal System (Balance Check & Validation)
# -----------------------------------------------------------------------------
'''
withdraw_amount = int(input("Enter Withdrawal Money: "))
total_balance = 10000

if withdraw_amount <= 0:
    print("Invalid entry. Please enter a valid amount.")
elif withdraw_amount > total_balance:
    print("Insufficient balance.")
    print(f"Your current balance is: Rs. {total_balance}")
else:
    remaining_balance = total_balance - withdraw_amount
    print(f"Withdrawal successful: Rs. {withdraw_amount}")
    print(f"Remaining balance: Rs. {remaining_balance}")
'''

# -----------------------------------------------------------------------------
# Program 3: Electricity Bill Calculator (Slab-Rate Calculation)
# -----------------------------------------------------------------------------
# Note: First 200 units are charged at Rs. 19, and ONLY extra units (> 200) at Rs. 38.
'''
user_units = int(input("Enter the number of units consumed: "))

general_unit_rate = 19    # Rate for first 200 units
expensive_unit_rate = 38  # Rate for units above 200

if user_units <= 0:
    print("Invalid entry. Please enter a valid number of units.")
elif user_units <= 200:
    bill = user_units * general_unit_rate
    print(f"Electricity Bill: Rs. {bill}")
else:
    bill = (200 * general_unit_rate) + ((user_units - 200) * expensive_unit_rate)
    print(f"Electricity Bill: Rs. {bill}")
'''

# -----------------------------------------------------------------------------
# Program 4: Shopping Discount Calculator (Nested Conditionals & Formatting)
# -----------------------------------------------------------------------------
actual_amount = float(input("Enter your shopping amount: "))

if actual_amount <= 0:
    print("Invalid amount.")
else:
    # Nested if-elif-else runs ONLY when actual_amount is valid (> 0)
    if actual_amount >= 10000:
        discount_percent = 20
    elif actual_amount >= 5000:
        discount_percent = 10
    else:
        discount_percent = 0

    discount = actual_amount * (discount_percent / 100)
    final_amount = actual_amount - discount

    print("\n=== Bill Summary ===")
    print(f"Actual Amount  : Rs. {actual_amount:.2f}")
    print(f"Discount ({discount_percent}%) : Rs. {discount:.2f}")
    print(f"Final Amount   : Rs. {final_amount:.2f}")

# -----------------------------------------------------------------------------
# Notes: Understanding f-strings & :.2f Formatting
# -----------------------------------------------------------------------------
'''
1. \n (New Line): Adds a blank line before the heading for cleaner output.
2. f"..." (f-string): Allows inserting variables directly inside { } brackets.
3. :.2f (Float Formatting): Displays numbers with exactly 2 decimal places
   (e.g., 4500 becomes 4500.00).
'''

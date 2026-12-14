# =============================================================================
# Day 4 — Loops in Python (for, while, break, continue & Nested Loops)
# =============================================================================
"""
Key Concepts Covered:
1. for loop & range(start, stop, step) : Fixed number of iterations (stop is excluded).
2. while loop                          : Runs as long as a condition remains True.
3. break                               : Immediately exits the entire loop.
4. continue                            : Skips the current step and jumps to the next iteration.
5. Nested Loops                        : A loop inside another loop (inner completes per outer step).
"""

# -----------------------------------------------------------------------------
# 1. for Loop & range()
# -----------------------------------------------------------------------------
# for loop tab use hota hai jab humein pehle se pata ho ke kaam kitni baar repeat karna hai.

# Print numbers from 1 to 10
# for i in range(1, 11):
#     print(i, end=" ")

# Print numbers from 1 to 10 jumping by 2 (step = 2)
'''
for i in range(1, 11, 2):
    print(i)
'''

# -----------------------------------------------------------------------------
# 2. while Loop
# -----------------------------------------------------------------------------
# while loop tab use hota hai jab loop kisi condition ke True rehne tak chalta rahe.

# Simulate a single cricket over (6 legal deliveries)
'''
ball = 1

while ball <= 6:
    print(f"Ball {ball} bowled")
    ball += 1  # Move to the next ball in the over

print("Over completed!")
'''

# -----------------------------------------------------------------------------
# 3. Loop Control Statements (break & continue)
# -----------------------------------------------------------------------------
'''
# break (stops the loop completely)
for i in range(11):
    if i == 4:
        break
    print(i)
print("The break program ended!")

# continue (skips only the current iteration)
for i in range(11):
    if i == 4:
        continue
    print(i)
print("The continue program ended!")

# continue inside a while loop (update counter BEFORE continue to avoid infinite loop)
ball = 0
while ball < 6:
    ball += 1
    if ball == 4:
        continue
    print(ball)
print("The continue program ended!")
'''

# -----------------------------------------------------------------------------
# 4. Nested Loops (Loop Inside a Loop)
# -----------------------------------------------------------------------------
# Rule: Bahar wale loop ka 1 chakkar tab poora hota hai jab andar wala loop apne
# saare chakkar mukammal kar leta hai.

# Example 1: Cricket Overs & Balls
'''
for over in range(1, 3):        # Outer loop: 2 overs (1 aur 2)
    print(f"--- Over {over} ---")
    for ball in range(1, 7):    # Inner loop: har over mein 6 balls
        print(f"Ball {ball}")
'''

# Example 2: Multiplication Tables (2 to 5)
'''
for table in range(2, 6):
    print(f"\n--- Table {table} ---")
    for number in range(1, 11):
        print(f"{table} * {number} = {table * number}")
'''

# -----------------------------------------------------------------------------
# 5. Iterating Over Lists & Tuples (for ... else)
# -----------------------------------------------------------------------------
# Print elements of a list using for loop & while loop
'''
num = [1, 2, 3, 45, 67, 87, 54, 33, 81, 91, 100]

for x in num:
    print(x)
print("for_loop ended!")

index = 0
while index < len(num):
    print(num[index])
    index += 1
print("while_loop ended!")
'''

# Search for a roll number in a tuple using for...else
user = int(input("Enter a Roll Number: "))
num = (1, 2, 3, 45, 67, 87, 54, 33, 81, 91, 100)

for x in num:
    if user == x:
        print(f"Found {x} at index {num.index(x)}")
        break
else:
    print("Not found")

# -----------------------------------------------------------------------------
# 6. Final Practical Challenge: ATM PIN Security System (Max 3 Attempts)
# -----------------------------------------------------------------------------
'''
correct_pin = 1010
attempts = 3

while attempts > 0:
    pin = int(input("Enter 4-Digit PIN: "))
    if pin == correct_pin:
        print("\nAccess Granted! Welcome")
        break
    else:
        attempts -= 1
        print(f"\nWrong PIN! {attempts} attempts left.")
    if attempts == 0:
        print("Card Blocked!")
'''

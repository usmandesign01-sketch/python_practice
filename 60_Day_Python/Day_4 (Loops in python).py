# Day 4 — Exercise 1

# print numbers from 1 to 10 using a for loop
# for i in range(1,11):
#     print(i,end=" ")

'''
printing numbers from 1 to 10 jumping by 2
for i in range(1,11,2):
    print(i)
'''

# for loop tab use hota hai jab humein pehle se pata ho ke kaam kitni baar repeat karna hai (jaise 1 se 10 tak).

# ===================================================================================================

# Day 4 — Concept 2: while Loop
# while loop tab use hota hai jab humein ginti pehle se maloom na ho, balkay loop kisi condition ke True rehne tak chalta rahe.

# Simulate a single cricket over (6 legal deliveries)
'''
ball = 1

while ball <= 6:
    print(f"Bowl {ball} bowled")
    ball += 1  # Move to the next ball in the over

print("Over completed!")'''

# ===================================================================================================
'''
# Concept: break and continue
# break
for i in range(11):
    if i == 4:
        break
    print(i)
print("The break program ended!")

# continue
for i in range(11):
    if i == 4:
        continue
    print(i)
print("The continue program ended!")

# continue (while loop ke zarye)
ball = 0
while ball < 6:
    ball+= 1
    if ball == 4:
        continue
    print(ball)
print("The continue program ended!")'''

# ===================================================================================================

# Concept: Nested loop
# Example: 1
'''
for over in range(1, 3):        # Outer loop: 2 overs (1 aur 2)
    print(f"--- Over {over} ---")
    for ball in range(1, 7):    # Inner loop: har over mein 6 balls
        print(f"Ball {ball}")
'''
'''
Step-by-Step Execution (Computer isay kaise chalata hai):

1. Line 1 (for over in range(1, 3)):
	• range(1, 3) ka matlab hai sirf do numbers: 1 aur 2.
	• Sab se pehle over ki value 1 hoti hai.
2. Line 2 (print(...)):
	• Screen par likha aata hai: --- Over 1 ---
3. Line 3 (for ball in range(1, 7)):
	• Ab Python andar wale loop mein dakhil hota hai.
	• Jab tak yeh andar wala loop 1 se lekar 6 tak poora nahi ho jata, Python wapas bahar (Line 1 par) nahi jayega!
	• Toh Line 4 chalti hai aur print hota hai: Ball 1, Ball 2, Ball 3, Ball 4, Ball 5, Ball 6.
4. Wapas Line 1 Par Jana:
	• Jab Ball 6 khatam hoti hai, toh andar wala loop mukammal ho gaya.
	• Ab Python wapas Line 1 par jata hai aur over ki agli value uthata hai, jo ke 2 hai.
5. Line 2 & Line 3 Dobara:
	• Screen par likha aata hai: --- Over 2 ---
	• Phir andar wala loop dobara 1 se 6 tak chalta hai: Ball 1 se Ball 6 tak.
6. End:
	• range(1, 3) ke dono overs (1 aur 2) khatam ho gaye, is liye poora program ruk jata hai.
Asal Rule Yaad Rakhein:
Bahar wale loop ka 1 chakkar tab poora hota hai jab andar wala loop apne saare chakkar mukammal kar leta hai 
(jaise 1 over tab poora hota hai jab 6 balls mukammal hoti hain).'''

# Example: 2 (Multiplication Table)
'''
for table in range (2,6):
    print(f"\n---Table {table} ---")

    for number in range (1,11):
        print(f"{table} * {number} = {table * number}")
'''

# print the elements of the following list using a for_loop
'''
num = [1,2,3,45,67,87,54,33,81,91,100]
for x in num:
    print(x)
print("for_loop ended!")
# print the elements of the following list using a for_loop

var = 0
num = [1,2,3,45,67,87,54,33,81,91,100]
while var < len(num):
    print(f"{num[var]}")
    var += 1

print("while_loop ended!")'''

# index = 0
# num = [1,2,3,45,67,87,54,33,81,91,100]
# while index < len(num):
#     print(num[index])
#     index += 1

# search for a number x in this tuple:
user = int(input("Enter a Roll Number: "))
num = (1,2,3,45,67,87,54,33,81,91,100)
for x in num:
    if user == x:
        print(f"Found {x} at index {num.index(x)}")
        break
else:
    print("Not found")

# ===================================================================================================

# Day 4 — Final Practical Challenge (Putting It All Together)
'''
correct_pin = 1010
attempts = 3

while attempts > 0:
    pin = int(input("Enter 4-Digit PIN: "))
    if pin == correct_pin:
        print("\nAccess Granted! Welcome 😍")
        break
    else:
        attempts -= 1
        print(f"\nWrong PIN {attempts} attempts left")
    if attempts == 0:
        print("Card Block")
'''        
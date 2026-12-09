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
print("The continue program ended!")

# ========================================================================================================
# 1. Basic Functions (def & calling)
# ========================================================================================================

# Function: A function is a reusable block of code. You write once, use 100 times.
"""Function code ka ek chhota sa block hota hai jisko hum ek naam de dete hain.
Jab bhi humein woh kaam karwana ho, humein poora code dobara likhne ki zaroorat
nahi parti — hum bas us function ka naam le kar usay call kar lete hain."""

"""
def say_hello():
    print("Hello")
say_hello() # call it
say_hello()
"""

"""
def check_server():
    print("Checking server status...")
    print("Server is online and running!")
"""

# check_server()


# ========================================================================================================
# 2. Parameters & Arguments (Function ko Data Dena)
# ========================================================================================================

# Function with input (Parameter)


def hi(name):
    print("Hello")


hi("Usman")

# — Concept 2: Parameters & Arguments (Function ko Data Dena)
"""
def greet_student(name):          # 'name' ek Parameter hai
    print(f"Assalam-o-Alaikum {name}!")

greet_student("Usman")            # "Usman" ek Argument hai
greet_student("Ali")              # "Ali" doosra Argument hai
"""
"""
def check_server_status(server_name, status):
        print(f"Server: {server_name}")
        print(f"Current Status: {status}")

check_server_status("Auth-Server", "Online")
check_server_status("Payment-Server", "Maintenance")
check_server_status("Database-Server", "Offline")
"""

# easy task for calculating the sum of two numbers using function
# def calculate_sum(num1, num2):
#     print(num1 + num2)
# calculate_sum(10, 20)
"""
def table(number):
    for table in range (2,6):
        print(f"\n---Table {table} ---")

    for number in range (1,11):
print(f"{table} * {number} = {table * number}")
"""


# ========================================================================================================
# 3. return Statement (print vs return)
# ========================================================================================================

# def my_tax(bill):
#         tax = bill * 0.12
#         return tax
# calculate_tax = my_tax(1000)
# total = 1000 + calculate_tax
# print(f"Total bill including tax: {total}")

"""
def calculate_discount(price, discount_percent):
        discount = price * (discount_percent/100)
        final_price = price - discount
        return final_price

payable_amount = calculate_discount(1780, 20)
print(f"Final Payable Amount: Rs. {payable_amount}")
"""
"""
# Day 5 — Exercise 4 (Electricity Bill Function)

def calculate_electricity_bill(units):
    general_unit_rate = 19
    expensive_unit_rate = 38

    if units <= 0:
        return "Invalid entry. Please enter a valid number of units."
    elif units <= 200:
        bill = units * general_unit_rate
    else:
        bill = (200 * general_unit_rate) + ((units - 200) * expensive_unit_rate)

    return bill

# --- Function ke BAHAR (bina kisi space ke left side se shuru) ---
units_consumed = int(input("Enter the number of units consumed: "))
total_bill = calculate_electricity_bill(units_consumed)
print(f"Total Electricity Bill: {total_bill}")
"""

# def check_even_odd_number(number):
#         if number % 2 == 0:
#                 return "Even"
#         else:
#                 return "Odd"
#         return number
# user = int(input("Enter a number: "))
# result = check_even_odd_number(user)
# print(result)


# ========================================================================================================
# 4. Default Parameters
# ========================================================================================================

"""
def calculate_tax(amount, tax=0.10):
    tax = amount * tax
    return tax


print(f"Total bill including default tax: {1000 + calculate_tax(1000)}")
print(f"Total bill including tax: {1000 + calculate_tax(1000, 0.15)}")
"""


# ========================================================================================================
# 5. *args
# ========================================================================================================

# args and *kwargs:
#                   When you don't know how many inputs will come:

# def total(*numbers):
#     return sum(numbers)
# print("The sum of numbers: ",total(12,22,221,234,54,56,65,43,3,3,354))

# arg tub use hota hai jub hamein pata nahi hota ke user kitne input dalei gha
# arg value ko tuple mai save karta hai

# Daily life example(Super Store)


def total(*prices):
    total = 0
    for x in prices:
        total += x
    return total


print(f"Total_Bill: {total(4999,450,43,75555,443)}")

"""
def ping_servers(*servers):
    for server in servers:
        print(f"Pinging {server}... Status: OK")

ping_servers("Web-Server", "DB-Server")
ping_servers("Auth-Server", "Cache-Server", "Mail-Server", "Backup-Server")
"""


# ========================================================================================================
# 6. **kwargs (and *args + **kwargs together)
# ========================================================================================================

"""
def kwarg(**info):
    return info
print(kwarg(name = "Usman Khan", age = 19, language = "Python"))
"""

"""
def create_user_profile(**user_info):
    for key, value in user_info.items():
        print(f"{key} -> {value}")

create_user_profile(name="Usman", goal="DevOps")
create_user_profile(name="Ahmed", age=21, city="Lahore", skill="Python")
"""

"""
# arg and kwarg together

def my_info(name, *skill, **detail):
    print("Name:" , name)
    print("Skill:", skill)
    print("Details:", detail)

    
my_info("Usman", "Python", "DIT", "Typing speed 40+wpm", age = 20)"""


# ========================================================================================================
# 7. Recursion
# ========================================================================================================

'''
# Functions Chapter — Last Concept: Recursion

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)


print(factorial(5))
'''


# ========================================================================================================
# 8. Variable Scope (Local vs Global)
# ========================================================================================================

# Variable Scope (Local vs Global)

# city = "mingora" # out of def function
# def my_details():
#     name = "usman khan"
#     age = 19
#     print(f"Name: {name}, Age: {age}, City: {city}")
# my_details()
# my_details(age) #Error: age is not defined in this scope

country = "Pakistan" #global variable
def show_info():
    hobby = "coding"
    print(f"{country}, {hobby}")
show_info()


# ========================================================================================================
# 9. Returning Multiple Values
# ========================================================================================================

# Concept 2 -> returning multiple values

def get_min_max(numbers):
    return min(numbers), max(numbers)

lowest, highest = get_min_max([34,343,34,34,34,34,3,454643,34,1])
print(f"Highest number: {highest}")
print(f"Lowest number: {lowest}")


# ========================================================================================================
# 10. lambda Functions
# ========================================================================================================

"""
# lambda

# normal function

def square(x):
    return x*x
print(square(11))

# now with lambda
square = lambda x: x*x
print(square(11))
"""

# farmula : lambda input : output

# lambda likho, phir input ka naam, phir: phir kya return karna hai.

# test

# multiply = lambda x,y:x*y
# print(multiply(4,5))

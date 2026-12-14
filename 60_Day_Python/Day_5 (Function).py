# =============================================================================
# Day 5 — Python Functions, Arguments, Scope, Recursion & Lambda
# =============================================================================
"""
Key Concepts Covered:
1. Basic Functions       : Reusable blocks of code defined using 'def'.
2. Parameters & Arguments: Passing dynamic inputs into functions.
3. return Statement      : Sending values back to be stored/reused (vs print).
4. Default Parameters    : Setting fallback values for optional arguments.
5. *args                 : Accepting unlimited positional arguments as a tuple.
6. **kwargs              : Accepting unlimited keyword arguments as a dictionary.
7. Recursion             : A function calling itself with a strict Base Case.
8. Variable Scope        : Local variables (inside function) vs Global variables.
9. Multiple Return Values: Unpacking multiple values returned via commas.
10. lambda Functions     : One-line anonymous functions (lambda input: output).
"""

# -----------------------------------------------------------------------------
# 1. Basic Functions (def & calling)
# -----------------------------------------------------------------------------
"""
def say_hello():
    print("Hello")

say_hello()
say_hello()
"""

"""
def check_server():
    print("Checking server status...")
    print("Server is online and running!")

check_server()
"""

# -----------------------------------------------------------------------------
# 2. Parameters & Arguments (Function ko Data Dena)
# -----------------------------------------------------------------------------
def hi(name):
    print(f"Hello {name}")

hi("Usman")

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

"""
def calculate_sum(num1, num2):
    print(num1 + num2)

calculate_sum(10, 20)
"""

"""
def table(number):
    for t in range(2, 6):
        print(f"\n--- Table {t} ---")
        for num in range(1, 11):
            print(f"{t} * {num} = {t * num}")
"""

# -----------------------------------------------------------------------------
# 3. return Statement (print vs return)
# -----------------------------------------------------------------------------
"""
def my_tax(bill):
    tax = bill * 0.12
    return tax

calculate_tax = my_tax(1000)
total = 1000 + calculate_tax
print(f"Total bill including tax: {total}")
"""

"""
def calculate_discount(price, discount_percent):
    discount = price * (discount_percent / 100)
    final_price = price - discount
    return final_price

payable_amount = calculate_discount(1780, 20)
print(f"Final Payable Amount: Rs. {payable_amount}")
"""

"""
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

units_consumed = int(input("Enter the number of units consumed: "))
total_bill = calculate_electricity_bill(units_consumed)
print(f"Total Electricity Bill: {total_bill}")
"""

"""
def check_even_odd_number(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

user = int(input("Enter a number: "))
result = check_even_odd_number(user)
print(result)
"""

# -----------------------------------------------------------------------------
# 4. Default Parameters
# -----------------------------------------------------------------------------
"""
def calculate_tax(amount, tax=0.10):
    tax = amount * tax
    return tax

print(f"Total bill including default tax: {1000 + calculate_tax(1000)}")
print(f"Total bill including tax: {1000 + calculate_tax(1000, 0.15)}")
"""

# -----------------------------------------------------------------------------
# 5. *args (Variable Positional Arguments -> Tuple)
# -----------------------------------------------------------------------------
"""
def total(*numbers):
    return sum(numbers)

print("The sum of numbers:", total(12, 22, 221, 234, 54, 56, 65, 43, 3, 3, 354))
"""

# Daily life example (Super Store)
def total(*prices):
    bill_total = 0
    for x in prices:
        bill_total += x
    return bill_total

print(f"Total Bill: {total(4999, 450, 43, 75555, 443)}")

"""
def ping_servers(*servers):
    for server in servers:
        print(f"Pinging {server}... Status: OK")

ping_servers("Web-Server", "DB-Server")
ping_servers("Auth-Server", "Cache-Server", "Mail-Server", "Backup-Server")
"""

# -----------------------------------------------------------------------------
# 6. **kwargs (Variable Keyword Arguments -> Dictionary)
# -----------------------------------------------------------------------------
"""
def kwarg(**info):
    return info

print(kwarg(name="Usman Khan", age=19, language="Python"))
"""

"""
def create_user_profile(**user_info):
    for key, value in user_info.items():
        print(f"{key} -> {value}")

create_user_profile(name="Usman", goal="DevOps")
create_user_profile(name="Ahmed", age=21, city="Lahore", skill="Python")
"""

"""
# *args and **kwargs together
def my_info(name, *skill, **detail):
    print("Name:", name)
    print("Skill:", skill)
    print("Details:", detail)

my_info("Usman", "Python", "DIT", "Typing speed 40+wpm", age=20)
"""

# -----------------------------------------------------------------------------
# 7. Recursion (Base Case + Recursive Case)
# -----------------------------------------------------------------------------
"""
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

print(factorial(5))
"""

# -----------------------------------------------------------------------------
# 8. Variable Scope (Local vs Global)
# -----------------------------------------------------------------------------
"""
city = "Mingora"  # Global variable

def my_details():
    name = "Usman Khan"  # Local variable
    age = 19             # Local variable
    print(f"Name: {name}, Age: {age}, City: {city}")

my_details()
# print(age)  # NameError: age is not defined in this scope
"""

country = "Pakistan"  # Global variable

def show_info():
    hobby = "Coding"  # Local variable
    print(f"{country}, {hobby}")

show_info()

# -----------------------------------------------------------------------------
# 9. Returning Multiple Values
# -----------------------------------------------------------------------------
def get_min_max(numbers):
    return min(numbers), max(numbers)

lowest, highest = get_min_max([34, 343, 34, 34, 34, 34, 3, 454643, 34, 1])
print(f"Highest number: {highest}")
print(f"Lowest number: {lowest}")

# -----------------------------------------------------------------------------
# 10. lambda Functions (One-Line Anonymous Functions)
# -----------------------------------------------------------------------------
# Formula: lambda input : output
"""
# Normal function
def square(x):
    return x * x

print(square(11))

# Lambda function
square = lambda x: x * x
print(square(11))

multiply = lambda x, y: x * y
print(multiply(4, 5))
"""

# =============================================================================
# Day 2 — Python Data Structures (List, Tuple, Set, Dictionary)
# =============================================================================
"""
1. List       — multiple values store karna; ordered & mutable (changeable).
2. Tuple      — multiple values store karna; ordered & immutable (unchangeable).
3. Set        — unique values store karna; unordered & duplicates remove.
4. Dictionary — key-value pairs mein data store karna; mutable & indexed by key.
"""

# -----------------------------------------------------------------------------
# 1. Lists (Mutable & Ordered)
# -----------------------------------------------------------------------------
number = [1, 2, 3, 4]
brother = ["Sheheryar", "Osama Khan", "Hamza Khan", "Ahmad", "Usman"]

# for i in brother:
#     print(i)

# if "Usman" in brother:
#     print("Yes, This name is available")
# else:
#     print("Not found")

# number[0] = 9  # Mutable: I changed the value from 1 to 9
# print(number)
# print(type(number))

# Example 1: Shopping Cart (Single product check)
bill = []

while True:
    item = input("Add Items (type 'print' to finish): ")
    if item.lower() == "print":
        break

    if item in bill:
        print("Already in cart")
    else:
        bill.append(item)

print("Total Items:", len(bill))
print("Your Items are:", bill)

# Example 2: List Methods (append, remove, len)
"""
shop = ["tomato", "potato", "oil", "chicken", "bread"]
shop.append("masala")
shop.remove("oil")
print(shop[0])
print("Total Items:", len(shop))
print("Final List:", shop)
"""

# Example 3: Daily Task List
"""
task = []
task.append("Study python")
task.append("Clean D Drive")
task.append("Drink Chai")

task.remove("Clean D Drive")
for x in task:
    print(x)
"""

# -----------------------------------------------------------------------------
# 2. Tuples (Immutable & Ordered)
# -----------------------------------------------------------------------------
# A tuple is a collection which is ordered and unchangeable, written with ().
tup = ("apple", "banana", "cherry")
# tup[1] = "orange"  # TypeError: tuples are immutable
# print(tup)

"""
country = ("Pakistan", "India", "Bangladesh", "Afghanistan", "Dubai")
print("The first country is:", country[0])
print("The last country is:", country[4])
print("Total countries:", len(country))
"""

# days = ("Monday", "Tuesday", "Wednesday")
# print(days[1])

# -----------------------------------------------------------------------------
# 3. Sets (Unique Values & Unordered)
# -----------------------------------------------------------------------------
# Set is a collection of unique values written with {}. Duplicates are removed automatically.

# names = ["Usman", "Ali", "Usman", "Khan", "Ali"]
# print(set(names))

"""
num = {10, 20, 30, 20, 40, 10, 50}
num.add(60)      # Add new value
num.remove(30)   # Remove value
print("Final Set:", num)
print("Total Unique Values:", len(num))
"""

# -----------------------------------------------------------------------------
# 4. Dictionaries (Key-Value Pairs)
# -----------------------------------------------------------------------------
# A dictionary stores data in key: value pairs inside {}.

"""
students = {"name": "Usman", "age": 20, "city": "Karachi", "exam_passed": True}
students["language"] = "Python"
students["age"] = 21

for x, y in students.items():  # .items() gets both key and value
    print(f"{x} : {y}")
"""

laptop = {
    "brand": "Dell",
    "ram": "16GB",
    "processor": "Intel i7",
    "price": 80000
}

print("\n--- Laptop Specs ---")
print(laptop["brand"])
laptop["ram"] = "32GB"
laptop.pop("price")
print(laptop["ram"])
laptop["color"] = "Black"
print(laptop)

# Dictionary with Lists as Values
print("\n--- My Data ---")
my_data = {"Games": ["GTA IV"]}
my_data["Subjects"] = ["Python"]

for x, y in my_data.items():
    print(f"{x} : {y}")

'''
Day 2 — Python Data Structures
1. List — multiple values store karna; mutable.
2. Tuple — multiple values store karna; immutable.
3. Set — unique values store karna; duplicates remove.
4. Dictionary — key-value pairs mein data store karna.

'''

# list

number = [1,2,3,4]
brother = ["Sheheryar", "Osama Khan", "Hamza Khan", "Ahmad", "Usman"]
# for i in brother:
#     print(i)

# if "Usman" in brother:
#     print("Yes, This name is available")
# else:
#     print("Not found")
# number[0] = 9 # mutable I change the value from 1 to 9
# print(number)
# print(type(number))


# *******************************************************************************************************************

# Example 1: For shoping cart. This code is only work for single product only

bill = []

while True:
    item = input("Add Items: ")
    if item == "print" or item == "Print":
        break


    if item in bill:
        print("Already in cart")
    else:
        bill.append(item)

print("Total Items: ",len(bill))
print("Your Items are: ", bill)


# *******************************************************************************************************************

# Example 2: list

# Create a list containing five shopping items.
# Print the first item.
# Add one new item using append().
# Remove one item using remove().
# Print the final list.
# Print the total number of items using len().

'''
shop = ["tomato","potato","oil","chicken","bread"]
shop.append("masala")
shop.remove("oil")
print(shop[0])
print("Total Items: ",len(shop))
print("Final List: ",shop)
'''
# *****************************************************************************

# task = []

# task.append("Study python")
# task.append("Clean D Drive")
# task.append("Drink Chai")

# task.remove("Clean D Drive")
# for x in task:
#     print(x)


# ******************************************************************************

# Tuples

# what is a tuple? A tuple is a collection which is ordered and unchangeable. In Python tuples are written with round brackets.

tup = ("apple", "banana", "cherry")
# tup [1] = "orange" # This will give an error because tuples are immutable
# print(tup)

# Example 1 for tuple

# country = ("pakistan", "india", "bangladaish", "afghanistan", "dubai")
# print("The first country is", country[0])
# print("The last country is", country[4])
# print("Total countries:", len(country))

# *****************************************************************

# days = ("Monday", "Tuesday", "Wednesday")
# print(days[1])

# names = ["Usman", "Ali", "Usman", "Khan", "Ali"]
# print(set(names))

# students = { "name" : "usman", "age" : 20, "city" : "Karachi", "exam_passed" : True }
# students["language"] = "Python"
# students["age"] = 21

# for x,y in students.items(): # .items() > why we use items() method to get both key and value from dictionary
#     print(f"{x} : {y}")

# ***************************************************************************

# Sets
# Set is a collection of unique values. writing a set in python is done by using curly brackets {}. 
# Sets are unordered, so you cannot be sure in which order the items will appear. 

# num = {10, 20, 30, 20, 40, 10, 50}
# num.add(60) # add new value
# num.remove(30) # remove value
# print("Final Set:", num)
# print("Total Unique Values:", len(num))


# ***************************************************************************

# dictionary
# a dictionary is a collection which is unordered, changeable and indexed. 
# In Python dictionaries are written with curly brackets, and they have keys and values.

laptop = {
    "brand": "Dell",
    "ram": "16GB",
    "processor": "Intel i7",
    "price": 80000
}

print(laptop["brand"])
laptop["ram"] = "32GB"
laptop.pop("price")
print(laptop["ram"])
laptop["color"] = "Black"
print(laptop)

print(laptop["brand"])

# ****************************************

my_data = {"Games" : ["GTA iv"]}
my_data["Subjects"] = ["Python"]

for x, y in my_data.items():
    print(f"{x} : {y}")
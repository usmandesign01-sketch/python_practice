'''
Day 2 — Python Data Structures
Aaj hum Python ke 4 important data structures revise aur practice karenge:
1. List — multiple values store karna; mutable.
2. Tuple — multiple values store karna; immutable.
3. Set — unique values store karna; duplicates remove.
4. Dictionary — key-value pairs mein data store karna.

'''

# list

number = [1,2,3,4]
brother = ["Sheheryar", "Osama Khan", "Hamza Khan", "Saima", "Usman"]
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
'''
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
'''

# *******************************************************************************************************************

# Example 2: list

# Create a list containing five shopping items.
# Print the first item.
# Add one new item using append().
# Remove one item using remove().
# Print the final list.
# Print the total number of items using len().

shop = ["tomato","potato","oil","chicken","bread"]
shop.append("masala")
shop.remove("oil")
print(shop[0])
print("Total Items: ",len(shop))
print("Final List: ",shop)
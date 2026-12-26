"""
=============================================================================
README: Day 9 — OOP Practice Projects (Level 1: Easy 1 to 15)
=============================================================================
Author  : Usman Khan (Swat, Pakistan)
Journey : 60-Day Python Learning Journey (DevOps & Automation)
GitHub  : usmandesign01-sketch
=============================================================================
"""

# =============================================================================
# Project 01: Digital Tasbeeh Counter
# =============================================================================
# class Tasbeeh:
#     def __init__(self):
#         self.count = 0

#     def click(self):
#         self.count += 1
#         print(f"Count: {self.count}")

#     def reset(self):
#         self.count = 0
#         print("Tasbeeh reset to 0")

# t1 = Tasbeeh()
# t1.click()
# t1.click()
# t1.reset()


# =============================================================================
# Project 02: Mobile Battery Manager
# =============================================================================
'''
class MobileBattery:
    def __init__(self):
        self.battery = 50

    def use_phone(self, percent):
        if percent >= self.battery:
            self.battery = 0
            print("Battery dead (0%)! Please charge.")
        else:
            self.battery -= percent
            print(f"Battery remaining: {self.battery}%")

    def charge(self, percent):
        self.battery += percent
        if self.battery > 100:
            self.battery = 100
        print(f"Battery charged to: {self.battery}%")


# --- Class ke BAHAR ---
m1 = MobileBattery()
m1.use_phone(30)
m1.charge(90)
m1.use_phone(120)
'''

# banking system
'''
class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        print(f"Name: {self.name}\nCurrent Amount: {balance}")

    def credit(self, amount):
        self.balance += amount
        print(f"{amount} Credited. New balance {self.balance}")

    def debit(self, amount):
        self.balance -= amount
        print(f"{amount} debited. New balance {self.balance}")

acc1 = Account("usman", 15000)
acc1.credit(5000)
acc1.debit(100)'''

'''
# how to make class and object
class Customer: # Class
    def __init__(self, name, total_bill):
        self.name = name
        self.total_bill = total_bill
        self.paid = 0

    def add_payment(self, paid):
        self.paid += paid

    def remaining_bill(self):
        return self.total_bill - self.paid


    def show(self):
        print(f"Name: {self.name}\nTotal Bill: {self.total_bill}\nPaid: {self.paid}\nRemaining Bill: {self.remaining_bill()}")

c1 = Customer("Usman Khan", 15000) # Object
c1.add_payment(3000)
c1.add_payment(3000)
c1.remaining_bill()
c1.show()
'''


# Inheritence

# class Window:
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width

#     def area(self):
#         return self.length * self.width

# class SlidingWindow(Window):
#     def show(self):
#         print("Hi")


# w1 = SlidingWindow(3,2)

# print(w1.area())
# (w1.show())


class Customer:
    def __init__(self, name, total_bill):
        self.name = name
        self.total_bill = total_bill

class VIP(Customer):
    def __init__(self, name, total_bill):
        super().__init__(name, total_bill)

    def discount(self):
        return self.total_bill * 10 / 100

    def final_bill(self):
        return self.total_bill - self.discount

c1 = VIP("usman", 1200)
print(c1.discount())
print(c1.final_bill())
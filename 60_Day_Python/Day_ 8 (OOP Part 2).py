# Example 1: BankAccount Class (OOP Logic with withdraw & deposit)
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid entry")
        elif amount > self.balance:
            print(f"Insufficient balance. {self.owner}'s balance is {self.balance}")
        else:
            self.balance -= amount
            print(f"Withdraw successful! {self.owner}'s new balance is {self.balance}")

    def deposit(self, amount):
        if amount<= 0:
            print("Invalid deposit amount")
        else:
            self.balance += amount
            print(f"Deposit successful! {self.owner}'s balance is {self.balance}")

# --- Class ke BAHAR ---
# acc1 = BankAccount("Usman", 11000)
# acc2 = BankAccount("Ali", 5000)

# acc1.withdraw(3000)
# acc2.withdraw(7000)

# acc1.deposit(0)


# ===================
# inheritence
# ===================




# class Phone:
#     def __init__(self):
#         print("calling from phone...")

# class SmartPhone(Phone):
#     pass
# s1 = SmartPhone()

'''
class Server:
    def __init__(self):
        print("Server is starting...")

class Webserver(Server):
    def host_website(self):
        print("Hosting website on port 80...")

server_1 = Webserver()
server_1.host_website()
'''

'''
class Brother:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def ShowBrother(self):
        print(f"Brother: {self.name} | age: {self.age}")

class Sister(Brother):
    def my_sister(self):
        print(f"My sister {self.name} have age {self.age}")

b1 = Brother("Sheheryar Khan", 30)
b2 = Brother("Hamza Khan", 28)
b3 = Brother("Osama Khan", 25)
b4 = Brother("Usman Khan", 20)
s1 = Sister("XYZ", "XX")

b1.ShowBrother()
b2.ShowBrother()
b3.ShowBrother()
b4.ShowBrother()
s1.my_sister()

'''


# ============================================================================================
# example: inheritance
# ============================================================================================

# class Car:
#     def start(self):
#         print("Car started")
# class Electric_Car(Car):
#     pass
# my_tesla = Electric_Car()
# my_tesla.start()

# class Animal:
#     def eat(self):
#         print("Eating Food....")

# class Dog(Animal):
#     pass

# d1 = Dog()
# d1.eat()


# class Animal:
#     def eat(self):
#         print("Eating Food....")

# class Dog(Animal):
#     def bark(self):
#         print("Barking...")

# d1 = Dog()
# d1.eat()
# d1.bark()


class Animal:
    def __init__(self, name, food):
        self.name = name
        self.food = food

    def eat(self):
        print(f"{self.name} is eating {self.food}....")

class Dog(Animal):
    def bark(self):
        print(f"{self.name} is barking...")

d1 = Dog("Sheru", "Beef")
d1.eat()
d1.bark()


# ============================================================================================
# super().__init__()
# ============================================================================================

class Animal:
    def __init__(self, name, food):
        self.name = name
        self.food = food

class Dog(Animal):
    def __init__(self, name, food, breed):
        super().__init__(name, food)   # Parent ko uska data bhej diya
        self.breed = breed             # Apna extra data khud save kiya

    def show_dog(self):
        print(f"{self.name} ({self.breed}) eats {self.food}")

d1 = Dog("Sheru", "Beef", "German Shepherd")
d1.show_dog()



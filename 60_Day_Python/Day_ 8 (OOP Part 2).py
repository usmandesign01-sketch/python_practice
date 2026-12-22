"""
=============================================================================
README: Day 8 — Object-Oriented Programming (Part 2: Inheritance, Polymorphism & Encapsulation)
=============================================================================
Author  : Usman Khan (Swat, Pakistan)
Journey : 60-Day Python Learning Journey (DevOps & Automation)
GitHub  : usmandesign01-sketch

About This File:
This file covers intermediate Object-Oriented Programming (OOP) concepts in
Python in chronological learning order:
1. Stateful OOP Logic (BankAccount with deposit and withdraw rules)
2. Basic Single Inheritance (Parent -> Child using pass)
3. Extending Child Classes with custom methods
4. Inheriting Parent __init__ attributes and using super().__init__()
5. Polymorphism (Same method name behaving differently across classes)
6. Encapsulation (Protecting sensitive attributes using private variables __)

Key Concepts Covered:
1. Stateful Methods : Updating object attributes (self.balance) with if/elif/else.
2. Inheritance      : Reusing attributes and methods from a Parent class in a Child class.
3. Method Extension : Adding new methods specific to the Child class.
4. super().__init__ : Calling the Parent constructor inside a Child constructor to add extra attributes.
5. Polymorphism     : Using the same method name (e.g., chalao(), khelo()) with different implementations.
6. Encapsulation    : Hiding internal data (e.g., self.__password) and accessing it safely via methods.
=============================================================================
"""

# =============================================================================
# 1. Stateful OOP Logic (Methods with Decision-Making)
# =============================================================================
# Example 1: BankAccount Class (OOP Logic with withdraw & deposit)
"""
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
        if amount <= 0:
            print("Invalid deposit amount")
        else:
            self.balance += amount
            print(f"Deposit successful! {self.owner}'s balance is {self.balance}")

# --- Class ke BAHAR ---
acc1 = BankAccount("Usman", 11000)
acc2 = BankAccount("Ali", 5000)

acc1.withdraw(3000)
acc2.withdraw(7000)

acc1.deposit(0)
"""

# =============================================================================
# 2. Basic Inheritance (Parent -> Child Using pass)
# =============================================================================
# Example 2: Phone & SmartPhone (Basic Inheritance)
"""
class Phone:
    def __init__(self):
        print("calling from phone...")

class SmartPhone(Phone):
    pass

s1 = SmartPhone()
"""

# Example 3: Car & Electric_Car (Basic Inheritance)
"""
class Car:
    def start(self):
        print("Car started")

class Electric_Car(Car):
    pass

my_tesla = Electric_Car()
my_tesla.start()
"""

# Example 4: Animal & Dog (Basic Inheritance)
"""
class Animal:
    def eat(self):
        print("Eating Food....")

class Dog(Animal):
    pass

d1 = Dog()
d1.eat()
"""

# =============================================================================
# 3. Extending Child Classes with New Methods
# =============================================================================
# Example 5: Server & Webserver (Child Method)
"""
class Server:
    def __init__(self):
        print("Server is starting...")

class Webserver(Server):
    def host_website(self):
        print("Hosting website on port 80...")

server_1 = Webserver()
server_1.host_website()
"""

# Example 6: Animal & Dog (Inherited eat() + Child bark())
"""
class Animal:
    def eat(self):
        print("Eating Food....")

class Dog(Animal):
    def bark(self):
        print("Barking...")

d1 = Dog()
d1.eat()
d1.bark()
"""

# Example 7: Teacher & MathTeacher (Inherited parhana() + Child math_parhana())
"""
class Teacher:
    def __init__(self, name):
        self.name = name

    def parhana(self):
        print("Teacher parha raha hai")

class MathTeacher(Teacher):
    def math_parhana(self):
        print("Maths parha raha hun")

teacher_1 = MathTeacher("Sir Ahmed")
teacher_1.parhana()
teacher_1.math_parhana()
"""

# =============================================================================
# 4. Inheriting Parent __init__ Attributes & super().__init__()
# =============================================================================
# Example 8: Brother & Sister (Inheriting Parent __init__)
"""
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
"""

# Example 9: Animal & Dog (Inheriting Parent __init__ Attributes)
"""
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
"""

# Example 10: Animal & Dog with super().__init__()
"""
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
"""

# Example 11: Teacher & MathTeacher with super().__init__()
"""
class Teacher:
    def __init__(self, name):
        self.name = name
        print(f"Name: {self.name}")

class MathTeacher(Teacher):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject
        print(f"Subject: {self.subject}")

teacher_1 = MathTeacher("Ahmed Ali", "Maths")
"""

# Example 12: Car & Sport_car with super().__init__()
"""
class Car:
    def __init__(self, color):
        self.color = color
        print(f"Car Color: {self.color}")

class Sport_car(Car):
    def __init__(self, color, speed):
        super().__init__(color)
        self.speed = speed
        print(f"Speed: {self.speed}")

car_1 = Sport_car("Red", 250)
"""

# =============================================================================
# 5. Encapsulation (Hiding Sensitive Data with Private Attributes __)
# =============================================================================
# Example 13: Student Class with Private __password
"""
print("--- Encapsulation ---")

class Student:
    def __init__(self, naam, password):
        self.naam = naam
        self.__password = password

    def password_dikhao(self):
        print("Tumhara password hai:", self.__password)

s1 = Student("Usman", "1234")
s1.password_dikhao()
"""

# =============================================================================
# 6. Polymorphism (Same Method Name, Different Behaviors)
# =============================================================================
# Example 14: MathTeacher & EnglishTeacher (parhao() Method)
"""
print("--- Polymorphism ---")

class MathTeacher:
    def parhao(self):
        print("Main Maths parhata hoon")

class EnglishTeacher:
    def parhao(self):
        print("Main English parhata hoon")

t2 = MathTeacher()
t3 = EnglishTeacher()
t2.parhao()
t3.parhao()
"""

# Example 15: Gari, Car, Bike & Cycle (chalao() Method)
"""
# day 8 - dosra code
# by usman khan
# polymorphism ka dosra example

# ek naam chalao() lekin sab ka kaam alag

class Gari:
    def chalao(self):
        print("gari chal rahi hai")

class Car(Gari):
    def chalao(self):
        print("car aram se chal rahi hai")

class Bike(Gari):
    def chalao(self):
        print("bike tez chal rahi hai")

class Cycle(Gari):
    def chalao(self):
        print("cycle ahista chal rahi hai")

# ab teeno ko chalate hai
c1 = Car()
c2 = Bike()
c3 = Cycle()

c1.chalao()
c2.chalao()
c3.chalao()

# dekha naam ek hai chalao lekin kaam alag alag
# yehi polymorphism hai
"""

# Example 16: GharWala, Abbu, Ammi & Me (chai_banao() Method)
"""
# day 8 - teesra code
# by usman khan
# chai wali misaal

# ek hi baat chai banao lekin sab ka tareeqa alag

class GharWala:
    def chai_banao(self):
        print("chai ban gayi")

class Abbu(GharWala):
    def chai_banao(self):
        print("abbu bahar se chai le aye")

class Ammi(GharWala):
    def chai_banao(self):
        print("ammi ne ghar me chai bana di")

class Me(GharWala):
    def chai_banao(self):
        print("me ne doodh garam kar ke chai banai")

# ab sab se chai mangte hai
x = Abbu()
y = Ammi()
z = Me()

x.chai_banao()
y.chai_banao()
z.chai_banao()

# naam ek hai chai_banao kaam alag alag
# ye polymorphism hai
"""

# Example 17: Player, Babar, Shaheen & Rizwan (khelo() Method - Active Code)
# day 8 - akhri code
# by usman khan
# cricket wali misaal

# ek naam khelo lekin sab alag khelte hai

class Player:
    def khelo(self):
        print("player khel raha hai")

class Babar(Player):
    def khelo(self):
        print("babar batting kar raha hai")

class Shaheen(Player):
    def khelo(self):
        print("shaheen bowling kar raha hai")

class Rizwan(Player):
    def khelo(self):
        print("rizwan keeping kar raha hai")

# ab sab ko bulate hai
p1 = Babar()
p2 = Shaheen()
p3 = Rizwan()

p1.khelo()
p2.khelo()
p3.khelo()

# ek naam khelo kaam teen alag
# bas yehi polymorphism hai
# aaj ka kaam khatam

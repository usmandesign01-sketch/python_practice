"""
=============================================================================
README: Day 8 & 9 — Object-Oriented Programming (Part 1)
=============================================================================
Author  : Usman Khan (Swat, Pakistan)
Journey : 60-Day Python Learning Journey (DevOps & Automation)
GitHub  : usmandesign01-sketch

About This File:
This file covers the fundamentals of Object-Oriented Programming (OOP) in
Python from scratch in chronological learning order:
1. Basic classes with fixed attributes
2. Empty classes with manual attribute assignment (dot notation)
3. Dynamic object initialization using __init__ and self
4. Custom class methods (using return and print) to work with object data

Key Concepts Covered:
1. Class    : A blueprint or template for creating objects (written with Capital letter).
2. Object   : An actual instance created from a class blueprint.
3. __init__ : A special constructor method that runs automatically when an object is created.
4. self     : Refers to the current object being created or accessed.
5. Methods  : Functions defined inside a class that operate on object attributes.
=============================================================================
"""


# =============================================================================
# 1. Basic Class & Object (Fixed Attributes)
# =============================================================================
# Example 1: Car Class (Fixed Attributes)
"""
class Car:
    color = "White"
    model = 1998


my_car = Car()
print("Model:", my_car.model, "|", "Color:", my_car.color)
"""


# Example 2: House Map Class (Fixed Attributes)
"""
class House_Map:
    basement = "Yes"
    room = 10
    kitchen = 2
    bathroom = 3


usman_house = House_Map()
osama_house = House_Map()

print(f"\nUsman House\nBasement: {usman_house.basement} | room: {usman_house.room} | kitchen: {usman_house.kitchen} | bathroom: {usman_house.bathroom}")
print(f"\nOsama House\nBasement: {osama_house.basement} | room: {osama_house.room} | kitchen: {osama_house.kitchen} | bathroom: {osama_house.bathroom}")
"""


# Example 3: Basic Student Class (Fixed Attributes)
"""
class BasicStudent:
    name = "Usman"
    course = "Python"


s_basic = BasicStudent()
print("Name:", s_basic.name, "|", "Course:", s_basic.course)
"""


# =============================================================================
# 2. Empty Class & Manual Attribute Assignment (Dot Notation)
# =============================================================================
# Example 4: Car Class with Manual Attributes
"""
class Car:
    pass


car_1 = Car()
car_2 = Car()

car_1.brand = "mehran"
car_1.color = "White"

car_2.brand = "alto"
car_2.color = "Black"

print(f"\n---Car Detail---\nBrand: {car_1.brand},\nColor: {car_1.color}\nBrand: {car_2.brand}\nColor: {car_2.color}")
"""


# =============================================================================
# 3. The __init__ Constructor & self (Giving Each Object Its Own Data)
# =============================================================================
# Example 5: Student Class with __init__
"""
class Student:
    def __init__(self, name, course):
        self.name = name
        self.course = course


# --- Objects created OUTSIDE the class (no indentation) ---
s1 = Student("Usman", "Python")
s2 = Student("Ali", "C++")

print("\n--- Student Records ---")
print(f"Student 1: {s1.name} | Course: {s1.course}")
print(f"Student 2: {s2.name} | Course: {s2.course}")
"""


# =============================================================================
# 4. Class Methods (Functions Inside a Class Using self)
# =============================================================================
# Example 6: Mobile Class with Custom Method
"""
class Mobile:
    def __init__(self, company):
        self.company = company

    def on_karo(self):
        print(f"{self.company} ka mobile ON ho gaya")


# Object 1
mera_mobile = Mobile("Apple")
mera_mobile.on_karo()

# Object 2
dusra_mobile = Mobile("Samsung")
dusra_mobile.on_karo()
"""


# Example 7: Cricket Match Form with show_detail() Method
"""
class Cricket_form:
    def __init__(self, serial_num, name, ruppes, Mobile_num):
        self.serial_num = serial_num
        self.name = name
        self.ruppes = ruppes
        self.Mobile_num = Mobile_num

    # Yeh wahi aapki 4 print lines hain, bas 'person_1' ki jagah 'self' likha hai:
    def show_detail(self):
        print("Serial_Num:", self.serial_num)
        print("Name:", self.name)
        print("Rs:", self.ruppes)
        print("Mobile_Num:", self.Mobile_num)


# --- Class ke BAHAR ---
person_1 = Cricket_form("01", "Usman Khan", 400, "03429434607")
person_2 = Cricket_form("02", "Ali", 500, "033456055050")

person_1.show_detail()   # Yeh khud-ba-khud person_1 ki 4 lines print kar dega!
person_2.show_detail()   # Yeh khud-ba-khud person_2 ki 4 lines print kar dega!
"""


# Example 8: Car Class with Method Using return
"""
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def full_name(self):
        return f"{self.brand} {self.model}"


my_car = Car("Toyota", "Tata")

print(my_car.brand)
print(my_car.model)

my_new_car = Car("Corolo", "Safari")
print(my_new_car.brand)
print(my_new_car.model)

print(my_car.full_name())
"""


# Example 9: Car Class with show_detail() Method 
'''
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def show_detail(self):
        print(f"Car: {self.brand} | Color: {self.color}")


car_1 = Car("Tesla", "White")
car_2 = Car("Tata", "Gray")

car_1.show_detail()
car_2.show_detail()
'''


# Example 10: Laptop Class with laptop_detail() Method (Active Code)
class Laptop:
    def __init__(self, brand, ram):
        self.brand = brand
        self.ram = ram

    def laptop_detail(self):
        print(f"Brand: {self.brand} | Ram: {self.ram}")

user_1 = Laptop("ThinkPad", "64GB")
user_1.laptop_detail()
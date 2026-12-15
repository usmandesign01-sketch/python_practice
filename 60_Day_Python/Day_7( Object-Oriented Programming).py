# ==================
# Object-Oriented Programming (Part 1: class aur object)
# ==================

# What is class? A class is a blue print for actual work
# ojbect : The use of that actuall blueprint of class

class Car():
    color = "white"
    model = 1998
my_car = Car()
print("Model:",my_car.model, "|" ,"color:",my_car.color)

class student():
    name = "Usman"
    course = "Python"
s1 = student()
print("Name:", s1.name, "|" ,"Course:", s1.course)

class Student:
    def __init__(self, name, course):
        self.name = name
        self.course = course

# --- Class ke BAHAR (bina kisi space ke) ---
s1 = Student("Usman", "Python")
s2 = Student("Ali", "C++")

print(s1.name, s1.course)
print(s2.name, s2.course)

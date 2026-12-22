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
class Tasbeeh:
    def __init__(self):
        self.count = 0

    def click(self):
        self.count += 1
        print(f"Count: {self.count}")

    def reset(self):
        self.count = 0
        print("Tasbeeh reset to 0")

t1 = Tasbeeh()
t1.click()
t1.click()
t1.reset()

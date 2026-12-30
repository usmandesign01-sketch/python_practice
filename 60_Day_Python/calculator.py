"""
=============================================================================
README: Custom Module — calculator.py
=============================================================================
Author  : Usman Khan (Swat, Pakistan)
Date    : 30-Dec-2026
Journey : 60-Day Python Learning Journey
GitHub  : usmandesign01-sketch

About This File:
This is a custom Python module containing basic arithmetic functions (add, sub)
that can be imported and reused inside other Python scripts. It also includes
an `if __name__ == "__main__":` guard so direct test runs do not execute when
the module is imported elsewhere.
=============================================================================
"""

# =============================================================================
# 1. Reusable Arithmetic Functions
# =============================================================================
def add(a, b):
    return a + b


def sub(a, b):
    return a - b


# =============================================================================
# 2. Import Usage Reference Notes (Used in Main Script)
# =============================================================================
# Example: Importing calculator in 3 different ways
"""
import calculator
import calculator as calc
from calculator import add

print(calculator.add(4, 4))
print(calc.sub(5, 3))
print(add(3, 7))
"""


# =============================================================================
# 3. Direct Execution Guard (__name__ == "__main__")
# =============================================================================
if __name__ == "__main__":
    print("Testing calculator directly:", add(10, 20))

"""Q44: Import one specific function from math."""
from math import sqrt

number = float(input("Enter a non-negative number: "))
if number >= 0:
    print("Square root:", sqrt(number))
else:
    print("Please enter a non-negative number.")

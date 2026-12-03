"""Q45: Demonstrate from math import *."""
from math import *

number = float(input("Enter a non-negative number: "))
if number >= 0:
    print("Square root:", sqrt(number))
    print("Area of a unit circle:", pi)
else:
    print("Please enter a non-negative number.")

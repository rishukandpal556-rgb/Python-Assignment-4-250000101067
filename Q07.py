"""Q07: Calculate a factorial with the math module."""
import math
number = int(input("Enter a non-negative integer: "))
if number >= 0:
    print(f"{number}! = {math.factorial(number)}")
else:
    print("Factorial is defined here for non-negative integers only.")

"""Q10: Demonstrate ceil(), floor(), and sqrt()."""
import math
number = float(input("Enter a number for ceil() and floor(): "))
root_value = float(input("Enter a non-negative number for sqrt(): "))
print("Ceiling:", math.ceil(number))
print("Floor:", math.floor(number))
if root_value >= 0:
    print("Square root:", math.sqrt(root_value))
else:
    print("Square root requires a non-negative number.")

"""Q13: Calculate a circle's area using a function."""
import math

def circle_area(radius):
    return math.pi * radius ** 2

radius = float(input("Enter the circle radius: "))
if radius >= 0:
    print("Area:", circle_area(radius))
else:
    print("Radius cannot be negative.")

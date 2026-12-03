"""Q50: Import functions from both modules of a user-defined package."""
from simple_package.arithmetic import add
from simple_package.geometry import rectangle_area

first = float(input("Enter the first number to add: "))
second = float(input("Enter the second number to add: "))
length = float(input("Enter rectangle length: "))
width = float(input("Enter rectangle width: "))
print("Sum from arithmetic module:", add(first, second))
print("Rectangle area from geometry module:", rectangle_area(length, width))

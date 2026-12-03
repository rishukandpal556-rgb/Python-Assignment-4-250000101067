"""Q48: Evaluate a mathematical expression with math."""
import math

x = float(input("Enter x: "))
y = float(input("Enter y: "))
# Evaluate sqrt(x^2 + y^2), the length of a right-triangle hypotenuse.
result = math.sqrt(math.pow(x, 2) + math.pow(y, 2))
print("sqrt(x^2 + y^2) =", result)

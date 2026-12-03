"""Q42: Import arithmetic operations from a user-defined module."""
import arithmetic_module as arithmetic

first = float(input("Enter the first number: "))
second = float(input("Enter the second number: "))
print("Addition:", arithmetic.add(first, second))
print("Subtraction:", arithmetic.subtract(first, second))
print("Multiplication:", arithmetic.multiply(first, second))
try:
    print("Division:", arithmetic.divide(first, second))
except ZeroDivisionError as error:
    print(error)
